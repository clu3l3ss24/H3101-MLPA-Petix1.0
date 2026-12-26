import nbformat as nb
from nbclient import NotebookClient
from pathlib import Path
n=nb.v4.new_notebook()
for block in Path('cells.txt').read_text(encoding='utf-8-sig').split('@@'):
    s=block.strip()
    n.cells.append((nb.v4.new_markdown_cell if s.startswith('#') else nb.v4.new_code_cell)(s))
NotebookClient(n,timeout=120,kernel_name='python3').execute()
nb.write(n,'FinMark.ipynb')
for c in n.cells:
    for o in c.get('outputs',[]):
        if 'text' in o: print(o.text)
