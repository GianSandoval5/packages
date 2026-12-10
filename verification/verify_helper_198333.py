#!/usr/bin/env python3
import json
import subprocess
from pathlib import Path

ROOT = Path.cwd()
PKG = ROOT / 'packages/material_ui'
OUT = ROOT / 'verification-results'
OUT.mkdir(exist_ok=True)
BASE = 'a6c7ab9880367021cfad40d592f221ebe4eaccb4'
SOURCE = PKG / 'lib/src/input_decorator.dart'
TEST = PKG / 'test/input_decorator_helper_style_test.dart'
CHANGE = PKG / 'pending_changelogs/helper_widget_style.yaml'
results = {'base': BASE, 'commands': []}

def run(name, args, cwd=ROOT, timeout=1800):
    p = subprocess.run(args, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=timeout)
    (OUT / (name + '.log')).write_text(p.stdout)
    results['commands'].append({'name': name, 'args': args, 'exit': p.returncode})
    (OUT / 'results.json').write_text(json.dumps(results, indent=2))
    print(name, 'exit', p.returncode, flush=True)
    if p.returncode: print(p.stdout[-12000:], flush=True)
    return p

def events(name):
    rows = []
    for line in (OUT / (name + '.log')).read_text().splitlines():
        try: rows.append(json.loads(line))
        except ValueError: pass
    return rows

def counts(name):
    rows = events(name)
    names = {x['test']['id']: x['test']['name'] for x in rows if x.get('type') == 'testStart'}
    done = [x for x in rows if x.get('type') == 'testDone' and not x.get('hidden', False)]
    return {'passed': sum(x['result'] == 'success' and not x.get('skipped', False) for x in done), 'failed': sum(x['result'] != 'success' for x in done), 'skipped': sum(bool(x.get('skipped', False)) for x in done), 'failures': [names.get(x['testID']) for x in done if x['result'] != 'success']}

tool = ['dart', 'run', 'script/tool/bin/flutter_plugin_tools.dart']
assert run('version', ['flutter', '--version', '--machine']).returncode == 0
assert run('tool-setup', ['dart', 'pub', 'get'], ROOT / 'script/tool').returncode == 0
assert run('pub-get', ['flutter', 'pub', 'get'], PKG).returncode == 0
assert run('format', tool + ['format', '--packages', 'material_ui', '--base-sha', BASE, '--no-clang-format', '--no-java', '--no-kotlin']).returncode == 0
for p in [SOURCE, TEST, CHANGE]: (OUT / (p.name + '.txt')).write_bytes(p.read_bytes())
patched = SOURCE.read_bytes()
try:
    SOURCE.write_bytes(subprocess.check_output(['git', 'show', BASE + ':packages/material_ui/lib/src/input_decorator.dart']))
    p = run('baseline-regressions', ['flutter', 'test', '--no-pub', '--reporter', 'json', 'test/input_decorator_helper_style_test.dart'], PKG)
    summary = counts('baseline-regressions')
    results['baseline_counts'] = summary
    assert p.returncode != 0 and summary['passed'] == 2 and summary['failed'] == 6 and summary['skipped'] == 0, summary
finally:
    SOURCE.write_bytes(patched)
failed = []
for name, args, cwd in [
    ('patched-regressions', ['flutter', 'test', '--no-pub', '--reporter', 'json', 'test/input_decorator_helper_style_test.dart'], PKG),
    ('related-suite', ['flutter', 'test', '--no-pub', '--concurrency', '2', '--reporter', 'json', 'test/input_decorator_test.dart', 'test/text_field_test.dart'], PKG),
    ('analyze', tool + ['analyze', '--packages', 'material_ui', '--base-sha', BASE], ROOT),
    ('validate', tool + ['validate', '--packages', 'material_ui', '--check-for-missing-changes', '--base-sha', BASE], ROOT),
    ('license-check', tool + ['license-check', '--packages', 'material_ui', '--base-sha', BASE], ROOT),
    ('publish-check', tool + ['publish-check', '--packages', 'material_ui', '--base-sha', BASE], ROOT),
    ('format-check', ['dart', 'format', '--output=none', '--set-exit-if-changed', str(SOURCE), str(TEST)], ROOT),
    ('diff-check', ['git', 'diff', '--check'], ROOT),
]:
    if run(name, args, cwd).returncode: failed.append(name)
    if name in ['patched-regressions', 'related-suite']: results[name + '_counts'] = counts(name)
results['failed_checks'] = failed
results['complete'] = not failed
(OUT / 'results.json').write_text(json.dumps(results, indent=2))
(OUT / 'formatted.patch').write_bytes(subprocess.check_output(['git', 'diff', '--', 'packages', 'script']))
assert not failed, failed
