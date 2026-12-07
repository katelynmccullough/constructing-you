"""Rebuild the research outputs from the original data and saved pilot labels."""
from pathlib import Path
import subprocess, sys
root = Path(__file__).resolve().parent
for name in ['screen_corpus.py','make_figures.py']:
    subprocess.run([sys.executable, str(root/'src'/name)], cwd=root, check=True)
print('Done. Open outputs/figures and outputs/tables.')
