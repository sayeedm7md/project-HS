"""Re-run unchanged archives in a private copy, including V2's CSV output."""
from pathlib import Path
import os,sys,shutil,tempfile,subprocess,json
H=Path(__file__).resolve().parent
for k in ('OPENBLAS_NUM_THREADS','NUMBA_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
os.environ['PYTHONDONTWRITEBYTECODE']='1'
def run():
    d=H/'reference'
    d.mkdir(exist_ok=True)
    for folder in ('legacy','lr1','lr1a1'):shutil.copytree(H.parent/folder,d/folder,dirs_exist_ok=True)
    for f in ['regression.py','test_rules.py','study.py','structure.py','vanes.py']:shutil.copy2(H.parent/f,d/f)
    for f in ('regression.py','test_rules.py'):
        subprocess.run([sys.executable,'-B',f],cwd=d,check=True)
    results=json.loads((d/'regression.json').read_text())
    assert results['V2']['count']==27
    assert results['sha256']==json.loads((H.parent/'regression.json').read_text())['sha256']
    shutil.copy2(d/'regression.json',H/'regression_A2.json')
    shutil.copy2(d/'legacy/verification/trim_regression.csv',H/'trim_A2.csv')

if __name__=="__main__":run()
