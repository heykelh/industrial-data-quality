import subprocess
import sys

PY = sys.executable

def run(script_path: str):
    print(f'Running {script_path} with {PY} ...')
    r = subprocess.run([PY, script_path], check=False)
    if r.returncode != 0:
        raise SystemExit(r.returncode)

run('src/generate_data.py')
run('src/clean.py')
run('src/dq_checks.py')
run('src/build_marts.py')

print('? Pipeline complete.')
