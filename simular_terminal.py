import subprocess
import os

env = os.environ.copy()
env['PYTHONIOENCODING'] = 'utf-8'

p = subprocess.Popen(
    ['.venv\\Scripts\\python.exe', 'main.py'],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    env=env,
    cwd='c:\\Users\\WINPRO11\\Desktop\\URL\\2-2026\\Progra Web\\Agente\\Viernes_Agent'
)

out, err = p.communicate(input=b'Hola\nsalir\n')
print("STDOUT:")
print(out.decode('utf-8', errors='replace'))
print("STDERR:")
print(err.decode('utf-8', errors='replace'))
