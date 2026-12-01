#!/usr/bin/env python3
"""Verify destination geometry against the original source and the patch."""
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / 'packages/material_ui'
OUT = ROOT / 'verification-results'
BASE = '6944234080980b32f2c12afb98b693d3a55a01e7'
SOURCE = PACKAGE / 'lib/src/navigation_rail.dart'
OUT.mkdir(exist_ok=True)
results = {'base': BASE, 'platform': sys.platform, 'functional_head': '66f894bb118d7202cecfe240ae0e3efe1646c6c5', 'commands': []}

def run(name, args, cwd=ROOT, timeout=600):
    command = ['cmd.exe', '/d', '/c', *args] if sys.platform == 'win32' and args[0] in ('flutter', 'dart') else args
    p = subprocess.run(command, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace', timeout=timeout)
    (OUT / (name + '.log')).write_text(p.stdout, encoding='utf-8')
    results['commands'].append({'name': name, 'args': args, 'exit': p.returncode})
    (OUT / 'results.json').write_text(json.dumps(results, indent=2), encoding='utf-8')
    print(name, 'exit', p.returncode, flush=True)
    if p.returncode and name != 'baseline': print(p.stdout[-18000:], flush=True)
    return p

def check_test_events(name, expected_failures):
    events = []
    for line in (OUT / (name + '.log')).read_text(encoding='utf-8').splitlines():
        try: events.append(json.loads(line))
        except ValueError: pass
    tests = {x['test']['id']: x['test']['name'] for x in events if x.get('type') == 'testStart'}
    failed = {tests[x['testID']] for x in events if x.get('type') == 'testDone' and x['result'] != 'success' and not x.get('hidden', False)}
    assert failed == expected_failures, (name, failed)
    assert any(x.get('type') == 'done' for x in events), name
    results[name + '_failures'] = sorted(failed)
    completed = [x for x in events if x.get('type') == 'testDone' and not x.get('hidden', False)]
    results[name + '_counts'] = {'passed': sum(x['result'] == 'success' and not x.get('skipped', False) for x in completed), 'failed': len(failed), 'skipped': sum(bool(x.get('skipped', False)) for x in completed)}
    print(name, json.dumps(results[name + '_counts']), flush=True)

assert run('version', ['flutter', '--version', '--machine']).returncode == 0
assert run('pub-get', ['flutter', 'pub', 'get'], PACKAGE).returncode == 0
assert run('tool-setup', ['dart', 'pub', 'get'], ROOT / 'script/tool').returncode == 0
patched = SOURCE.read_bytes()
try:
    SOURCE.write_bytes(subprocess.check_output(['git', 'show', f'{BASE}:packages/material_ui/lib/src/navigation_rail.dart'], cwd=ROOT))
    base = run('baseline', ['flutter', 'test', '--no-pub', '--reporter', 'json', 'test/navigation_rail_test.dart', '--plain-name', 'NavigationRail distributes destinations'], PACKAGE)
    assert base.returncode == 1, base.returncode
    expected = {f'NavigationRail distributes destinations for MainAxisAlignment.{x}' for x in ['spaceBetween', 'spaceAround', 'spaceEvenly']}
    check_test_events('baseline', expected)
finally:
    SOURCE.write_bytes(patched)
assert run('patched-suites', ['flutter', 'test', '--no-pub', '--reporter', 'json', 'test/navigation_rail_test.dart', 'test/navigation_rail_theme_test.dart'], PACKAGE).returncode == 0
check_test_events('patched-suites', set())
tool = ['dart', 'run', 'script/tool/bin/flutter_plugin_tools.dart']
assert run('format', tool + ['format', '--packages', 'material_ui', '--base-sha', BASE, '--no-clang-format', '--no-java', '--no-kotlin']).returncode == 0
assert run('analyze', tool + ['analyze', '--packages', 'material_ui', '--base-sha', BASE]).returncode == 0
validation = run('validate', tool + ['validate', '--packages', 'material_ui', '--check-for-missing-changes', '--base-sha', BASE])
pending = PACKAGE / 'pending_changelogs/fix_navigation_rail_main_axis_alignment.yaml'
diagnostic = {'pending_file_exists': pending.is_file(), 'pending_native_path': str(pending), 'slash_split_tail': str(pending).split('/')[-1], 'native_basename': pending.name}
(OUT / 'windows-path-diagnostic.json').write_text(json.dumps(diagnostic, indent=2), encoding='utf-8')
print('path-diagnostic', json.dumps(diagnostic), flush=True)
assert run('license-check', tool + ['license-check', '--packages', 'material_ui', '--base-sha', BASE]).returncode == 0
assert run('publish-check', tool + ['publish-check', '--packages', 'material_ui', '--base-sha', BASE]).returncode == 0
assert run('source-clean', ['git', 'diff', '--exit-code', '--', 'packages', 'script']).returncode == 0
assert validation.returncode == 0, 'Project validation failed; independent checks above were still executed.'
results['complete'] = True
(OUT / 'results.json').write_text(json.dumps(results, indent=2), encoding='utf-8')
