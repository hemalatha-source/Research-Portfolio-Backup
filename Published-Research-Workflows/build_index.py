import json
from pathlib import Path
BASE=Path(__file__).resolve().parent

def main():
    rows=json.loads((BASE/'publications.json').read_text(encoding='utf-8'))
    ids=[r['pmid'] for r in rows]
    if len(ids)!=len(set(ids)) or not all(x.isdigit() for x in ids): raise ValueError('Invalid or duplicate PMID')
    lines=['# Publication index','', '| Year | Publication | Role | Status |','|---|---|---|---|']
    for r in rows:
        lines.append(f"| {r['year']} | [{r['title']}](https://pubmed.ncbi.nlm.nih.gov/{r['pmid']}/) | {r['role']} | {r['status']} |")
    (BASE/'PUBLICATIONS.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
if __name__=='__main__': main()
