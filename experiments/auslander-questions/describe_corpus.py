"""Attach bibliographic distinctions checked during the source inventory."""
import json
from pathlib import Path

path = Path('threads/auslander-questions/CORPUS.json')
corpus = json.loads(path.read_text())
groups = {
 'bridger':['Mark Bridger'], 'buchsbaum':['David A. Buchsbaum'],
 'buchweitz':['Ragnar-Olaf Buchweitz'], 'carlson':['Jon F. Carlson'],
 'ding-solberg':['Songqing Ding','Øyvind Solberg'], 'goldman':['Oscar Goldman'],
 'green':['Edward L. Green'], 'green-reiten':['Edward L. Green','Idun Reiten'],
 'kleiner':['Mark Kleiner'], 'lluis':['Emilio Lluis'],
 'platzeck':['María Inés Platzeck'], 'platzeck-reiten':['María Inés Platzeck','Idun Reiten'],
 'platzeck-todorov':['María Inés Platzeck','Gordana Todorov'], 'reiten':['Idun Reiten'],
 'reiten-smalo':['Idun Reiten','Sverre O. Smalø'], 'rim':['Dock S. Rim'],
 'roggenkamp':['Klaus W. Roggenkamp'], 'smalo':['Sverre O. Smalø'],
 'solberg':['Øyvind Solberg'], 'm':[],
}
works = {}
for row in corpus['files']:
    source = Path(row['source']); folder = source.parent.name
    key = folder.removeprefix('auslander-').removeprefix('auslander_')
    authors = ['Maurice Auslander']+groups[key]
    if row['id']=='AUS-F024': authors=['María Inés Platzeck','Maurice Auslander']
    if row['id']=='AUS-F021': authors=['María Inés Platzeck','Maurice Auslander']
    if row['id']=='AUS-F076': authors=['Maurice Auslander','Idun Reiten']
    if row['id']=='AUS-F078': authors=['Robin Hartshorne']
    row['authors'] = authors
    row['authorship'] = 'related-misfile' if row['id']=='AUS-F078' else ('editors-only-contents' if row['kind']=='contents-only' else 'Maurice Auslander authored or coauthored')
    title = source.stem.removesuffix('-retyped').replace('-',' ')
    row['title'] = title[0].upper()+title[1:]
    work_key = source.stem.lower().removesuffix('-retyped')
    row['same_work_as'] = works.get(work_key)
    works.setdefault(work_key,row['id'])
    row['question_audit'] = 'cue-screened; contextual dispositions in READING-AUDIT.md'
    if row['id']=='AUS-F058': row['question_audit']='terminal question list owned and source-checked in the ARS thread; whole book not rescanned'
    if row['id']=='AUS-F048': row['question_audit']='covered through the retyped copy AUS-F047; no full OCR of duplicate scan'
    if row['id']=='AUS-F078': row['question_audit']='excluded from author question census: Hartshorne, Coherent Functors (1998), PDF p.1'
    if row['kind']=='contents-only':row['question_audit']='not a paper or full book; contents page only'
    meta_path=Path(row['local']).parent.parent/'item.json'
    meta=json.loads(meta_path.read_text());bio=meta['bibliographic_identity'];prov=meta.setdefault('metadata_provenance',{})
    bio['authors']=authors;prov['authors']='manual: author directory and byline inventory; misfiles distinguished in CORPUS.json'
    bio['title']=row['title'];prov['title']='manual: source title/filename identity inventory; full bibliographic citation checked separately for load-bearing sources'
    if row['id']=='AUS-F078':bio['year']=1998;prov['year']='manual: Hartshorne first-page journal header'
    meta_path.write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
corpus['coverage_note']='All 98 PDF files in the 21 Maurice-related Benson author folders imported. Nine duplicate-work copies, two contents-only files and one Hartshorne misfile are distinguished. This is an archive inventory, not a complete bibliography of Maurice Auslander or a proof of exhaustive question extraction.'
path.write_text(json.dumps(corpus,ensure_ascii=False,indent=2)+'\n')
print('files',len(corpus['files']),'duplicate copies',sum(bool(r['same_work_as']) for r in corpus['files']))
