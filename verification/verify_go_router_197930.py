#!/usr/bin/env python3
"""Verify bounded GoRouterState lookup and preserve baseline evidence."""
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / 'packages/go_router'
BASE = '1c37984f588afbebd027b58fe7d45094b97779c8'
SOURCE = PACKAGE / 'lib/src/state.dart'
BUILDER = PACKAGE / 'lib/src/builder.dart'
OUT = ROOT / 'verification-results'
OUT.mkdir(exist_ok=True)
HANG = 'first state lookup during shell exit reports missing state'
CONTROL = 'first state lookup during root exit reports missing state'
results = {'base': BASE, 'comparison_pr': 'flutter/packages#13565', 'comparison_head': '1f5e0ce7e8f57f982a2008d7434a92925b527084', 'commands': []}

def run(name, args, cwd=ROOT, timeout=900):
    p = subprocess.run(args, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=timeout)
    (OUT / (name + '.log')).write_text(p.stdout)
    results['commands'].append({'name': name, 'args': args, 'exit': p.returncode})
    (OUT / 'results.json').write_text(json.dumps(results, indent=2))
    print(name, 'exit', p.returncode, flush=True)
    if p.returncode and name not in ('baseline-hang', 'comparison-hang'): print(p.stdout[-12000:], flush=True)
    return p

def events(name):
    data = []
    for line in (OUT / (name + '.log')).read_text().splitlines():
        try: data.append(json.loads(line))
        except ValueError: pass
    return data

def assert_hang(name, p):
    assert p.returncode == 124, (name, p.returncode)
    starts = [x['test']['name'] for x in events(name) if x.get('type') == 'testStart']
    assert any(x.endswith(HANG) for x in starts), (name, starts)
    results[name] = {'external_timeout': True, 'seconds': 45, 'test_started': HANG}
    print(name, 'expected external timeout after regression test started', flush=True)

assert run('version', ['flutter', '--version', '--machine']).returncode == 0
assert run('pub-get', ['flutter', 'pub', 'get'], PACKAGE).returncode == 0
assert run('tool-setup', ['dart', 'pub', 'get'], ROOT / 'script/tool').returncode == 0
patched_source = SOURCE.read_bytes()
original_builder = BUILDER.read_bytes()
try:
    SOURCE.write_bytes(subprocess.check_output(['git', 'show', f'{BASE}:packages/go_router/lib/src/state.dart'], cwd=ROOT))
    assert run('baseline-control', ['flutter', 'test', '--no-pub', '--reporter', 'json', 'test/go_router_state_test.dart', '--plain-name', CONTROL], PACKAGE).returncode == 0
    p = run('baseline-hang', ['timeout', '--kill-after=5s', '45s', 'flutter', 'test', '--no-pub', '--reporter', 'json', 'test/go_router_state_test.dart', '--plain-name', HANG], PACKAGE)
    assert_hang('baseline-hang', p)
    assert run('comparison-apply', ['git', 'apply', 'verification/pr13565-builder.patch']).returncode == 0
    p = run('comparison-hang', ['timeout', '--kill-after=5s', '45s', 'flutter', 'test', '--no-pub', '--reporter', 'json', 'test/go_router_state_test.dart', '--plain-name', HANG], PACKAGE)
    assert_hang('comparison-hang', p)
finally:
    SOURCE.write_bytes(patched_source)
    BUILDER.write_bytes(original_builder)
assert run('patched-suite', ['flutter', 'test', '--no-pub', '--reporter', 'json'], PACKAGE).returncode == 0
data = events('patched-suite')
done = [x for x in data if x.get('type') == 'testDone' and not x.get('hidden', False)]
results['patched_counts'] = {'passed': sum(x['result'] == 'success' and not x.get('skipped', False) for x in done), 'failed': sum(x['result'] != 'success' for x in done), 'skipped': sum(bool(x.get('skipped', False)) for x in done)}
print('patched-counts', json.dumps(results['patched_counts']), flush=True)
tool = ['dart', 'run', 'script/tool/bin/flutter_plugin_tools.dart']
checks = [
('format', tool + ['format', '--packages', 'go_router', '--base-sha', BASE, '--no-clang-format', '--no-java', '--no-kotlin']),
('analyze', tool + ['analyze', '--packages', 'go_router', '--base-sha', BASE]),
('validate', tool + ['validate', '--packages', 'go_router', '--check-for-missing-changes', '--base-sha', BASE]),
('license-check', tool + ['license-check', '--packages', 'go_router', '--base-sha', BASE]),
('publish-check', tool + ['publish-check', '--packages', 'go_router', '--base-sha', BASE]),
('source-clean', ['git', 'diff', '--exit-code', '--', 'packages', 'script'])]
failed = []
for name, args in checks:
    if run(name, args).returncode: failed.append(name)
(OUT / 'final-format.patch').write_bytes(subprocess.check_output(['git', 'diff', '--', 'packages', 'script'], cwd=ROOT))
results['failed_checks'] = failed
results['complete'] = not failed
(OUT / 'results.json').write_text(json.dumps(results, indent=2))
assert not failed, failed
