"""Run a bundled operation or your own Blender Python file in a fresh process."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
TOOLS = {p.stem: p for p in (ROOT / 'vendor').glob('[a-z]*.py')}
TOOLS.update({k: ROOT / (k + '.py') for k in ('section', 'pair')})

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--blend', type=Path, help='existing scene, otherwise empty')
    cli.add_argument('--require-pass', action='store_true')
    cli.add_argument('tool', choices=sorted(TOOLS) + ['python'])
    cli.add_argument('args', nargs=argparse.REMAINDER)
    a = cli.parse_args()
    executable = os.environ.get('BLENDER') or shutil.which('blender') or '/Applications/Blender.app/Contents/MacOS/Blender'
    cmd = [executable, '-b', '--factory-startup', '--disable-autoexec', '--python-exit-code', '1']
    if a.blend:
        if not a.blend.is_file():
            cli.error('missing scene')
        cmd.append(str(a.blend.resolve()))
    else:
        cmd.extend(['--python-expr', 'import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)'])
    if a.tool == 'python':
        if not a.args or not Path(a.args[0]).is_file():
            cli.error('python needs a trusted local script')
        script = Path(a.args.pop(0)).resolve()
    else:
        script = TOOLS[a.tool]
    if a.args[:1] == ['--']:
        a.args.pop(0)
    for i, flag in enumerate(a.args):
        if flag.split('=')[0] == '--save':
            target = flag.split('=', 1)[1] if '=' in flag else a.args[i+1]
            if target.startswith('//') or Path(target).exists():
                cli.error('use a new filesystem path for --save')
    cmd.extend(['--python-expr', f'import sys; sys.dont_write_bytecode=True; sys.path.insert(0,{str(ROOT)!r})',
                '--python', str(script), '--', *a.args])
    result = subprocess.run(cmd, stdout=subprocess.PIPE, text=True, errors='replace')
    lines = result.stdout.splitlines()
    records = [json.loads(x[8:]) for x in lines if x.startswith('@@JSON@@')]
    if result.returncode or 'Traceback (most recent call last)' in result.stdout or (not records and a.tool != 'python'):
        print(result.stdout, file=sys.stderr)
        return 1
    if a.tool == 'python':
        print(result.stdout)
    else:
        print(json.dumps(records[-1], ensure_ascii=False))
    if any(r.get('ok') is False for r in records):
        return 1
    if a.require_pass and (not records or records[-1].get('pass') is not True):
        return 2
    return 0

if __name__ == '__main__':
    sys.exit(main())
