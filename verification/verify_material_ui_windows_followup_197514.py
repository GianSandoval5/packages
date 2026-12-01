#!/usr/bin/env python3
"""Collect remaining Windows checks without waiving their failures."""
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
BASE = '6944234080980b32f2c12afb98b693d3a55a01e7'
FUNCTIONAL = '66f894bb118d7202cecfe240ae0e3efe1646c6c5'
OUT = ROOT / 'verification-results'
OUT.mkdir(exist_ok=True)
results = {'base': BASE, 'functional_head': FUNCTIONAL, 'scope': 'remaining-checks-and-license-baseline', 'commands': []}

def run(name, args, cwd=ROOT, timeout=600):
    command = ['cmd.exe', '/d', '/c', *args] if sys.platform == 'win32' and args[0] in ('flutter', 'dart') else args
    p = subprocess.run(command, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace', timeout=timeout)
    (OUT / (name + '.log')).write_text(p.stdout, encoding='utf-8')
    results['commands'].append({'name': name, 'args': args, 'exit': p.returncode})
    (OUT / 'results.json').write_text(json.dumps(results, indent=2), encoding='utf-8')
    print(name, 'exit', p.returncode, flush=True)
    if p.returncode: print(p.stdout[-6500:], flush=True)
    return p

assert run('version', ['flutter', '--version', '--machine']).returncode == 0
assert run('pub-get', ['flutter', 'pub', 'get'], ROOT / 'packages/material_ui').returncode == 0
assert run('tool-setup', ['dart', 'pub', 'get'], ROOT / 'script/tool').returncode == 0
tool = ['dart', 'run', 'script/tool/bin/flutter_plugin_tools.dart']
patched = run('license-patched', tool + ['license-check', '--packages', 'material_ui', '--base-sha', BASE])
publish = run('publish-check', tool + ['publish-check', '--packages', 'material_ui', '--base-sha', BASE])
clean = run('source-clean', ['git', 'diff', '--exit-code', '--', 'packages', 'script'])
identity = run('functional-source-identity', ['git', 'diff', '--exit-code', FUNCTIONAL, 'HEAD', '--', 'packages', 'script'])
baseline_dir = ROOT.parent / 'packages-license-baseline'
assert run('baseline-worktree', ['git', 'worktree', 'add', '--detach', str(baseline_dir), BASE]).returncode == 0
assert run('baseline-tool-setup', ['dart', 'pub', 'get'], baseline_dir / 'script/tool').returncode == 0
baseline = run('license-baseline', tool + ['license-check', '--packages', 'material_ui', '--base-sha', BASE], baseline_dir)

def failures(output):
    marker = 'No recognized license was found for the following third-party files:'
    if marker not in output: return []
    tail = output.split(marker, 1)[1].split('Please check that', 1)[0]
    return sorted(line.strip() for line in tail.splitlines() if line.strip())

results['license_failure_paths_identical'] = failures(patched.stdout) == failures(baseline.stdout) and bool(failures(baseline.stdout))
results['license_failure_paths'] = failures(baseline.stdout)
results['complete_collection'] = True
(OUT / 'results.json').write_text(json.dumps(results, indent=2), encoding='utf-8')
print('license-baseline-comparison', json.dumps({'same_failed_paths': results['license_failure_paths_identical'], 'count': len(results['license_failure_paths'])}), flush=True)
# Both checks retain their actual failing status; comparison does not exempt either.
sys.exit(0 if all(p.returncode == 0 for p in [patched, publish, clean, identity, baseline]) else 1)
