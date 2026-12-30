"""Checkpoint forward-citation discovery for the question-bearing sources."""
import json
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.reference_utils import slugify

titles = [
    'Representation dimension of Artin algebras',
    'Applications of contravariantly finite subcategories',
    'Homologically finite subcategories',
    'Modules determined by their composition factors',
    'On a generalized version of the Nakayama conjecture',
    'k-Gorenstein algebras and syzygy modules',
    'Almost split sequences in subcategories',
    'Uniserial functors',
    'On the representation type of triangular matrix rings',
    'Preprojective modules over Artin algebras',
    'Modules over unramified regular local rings',
    'Maximal orders',
    'The Brauer group of a commutative ring',
    'Grothendieck groups of algebras and orders',
    'Functors and morphisms determined by objects',
    'Coxeter functors without diagrams',
    'Representation theory of Artin algebras I',
    'Representation theory of Artin algebras IV',
    'Representation theory of Artin algebras VI',
    'A functorial approach to representation theory',
    'On the purity of the branch locus',
]
out = Path('data/auslander-questions/citations')
out.mkdir(parents=True, exist_ok=True)
summary = []
for title in titles:
    dest = out/(slugify(title)+'.json')
    saved = json.loads(dest.read_text()) if dest.exists() else {}
    if not saved.get('complete'):
        result = subprocess.run(['uv','run','python','tools/reference_citations.py',title,'--json'],text=True,capture_output=True)
        if not result.stdout.strip():
            saved = {'complete':False,'query':title,'operational_error':result.stderr}
        else:
            saved = json.loads(result.stdout)
        dest.write_text(json.dumps(saved,ensure_ascii=False,indent=2)+'\n')
    summary.append({'title':title,'complete':saved.get('complete'), 'count':saved.get('citation_count'), 'path':str(dest)})
    print(summary[-1],flush=True)
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
