"""Bounded ordinary-API retry over Q. Output is flushed stage-by-stage."""
import hashlib
import importlib.metadata
import json
import resource
import signal
import time
from fractions import Fraction
from pathlib import Path

import qpa

resource.setrlimit(resource.RLIMIT_AS, (16 * 1024**3, 16 * 1024**3))
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
start = time.monotonic()
def emit(event, **values):
    print(json.dumps(dict(event=event, elapsed=round(time.monotonic()-start, 3),
                         peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                         **values)), flush=True)
def step(name, operation):
    emit('start', stage=name)
    signal.alarm(180)
    result = operation()
    signal.alarm(0)
    emit('done', stage=name)
    return result

root = Path('data/auslander-reiten-counterexample')
paths = [root/'arc-explicit-presentation.json', root/'arc-explicit-witness.json']
raw = [p.read_bytes() for p in paths]
pub, witness = map(json.loads, raw)
emit('inputs', version=importlib.metadata.version('qpa-rust'), field='Q',
     sources=[dict(path=str(p), sha256=hashlib.sha256(b).hexdigest()) for p,b in zip(paths,raw)],
     stage_timeout_seconds=180, address_space_limit_gib=16)
f = qpa.Field.rational()
p = qpa.PathAlgebra(f, qpa.Quiver(pub['vertices'], [(t,s,a+'_op') for s,t,a in pub['arrows']]))
relations = []
for terms in pub['internal_relations'] + pub['connecting_relations']:
    r = p.zero()
    for names,c in terms:
        a = p.one()
        for name in reversed(names):
            a = a*p.generator(name+'_op')
        c = Fraction(c)
        r += a.scale_left(f.element(c.numerator,c.denominator))
    relations.append(r)
assert len(relations) == 106
algebra = step('ordinary quotient with Groebner basis', lambda: p.quotient(relations))
dim = step('algebra dimension', algebra.dimension)
assert int(dim) == 7708
emit('algebra', dimension=int(dim))
actions = []
for a in witness['arrow_matrices']:
    if not a['entries']:
        continue
    rows, cols = a['shape']
    matrix = [[Fraction(0)]*rows for _ in range(cols)]
    for i,j,c in a['entries']:
        matrix[j-1][i-1] = Fraction(c)
    actions.append((a['name']+'_op', matrix))
Z = step('checked witness construction', lambda: algebra.module_from_matrices(witness['dimension_vector'], actions))
assert Z.dimension == 110
emit('witness', dimension=Z.dimension, dimension_vector=Z.dimension_vector)
value = step('Hom(Z,Z)', lambda: Z.hom_dimension_to(Z))
emit('Hom', target='Z', dimension=value)
value = step('Ext1(Z,Z)', lambda: Z.ext1_dimension(Z))
emit('Ext', degree=1, target='Z', dimension=value)
projectives = step('indecomposable projectives', algebra.indecomposable_projectives)
emit('projectives', dimension_vectors=[x.dimension_vector for x in projectives])
assert sum(x.dimension for x in projectives) == 7708
values = step('Ext1(Z,projectives)', lambda: Z.ext1_dimensions(projectives))
emit('Ext', degree=1, target='regular', summand_dimensions=values, dimension=sum(values))
syzygy = step('first syzygy of Z', Z.first_syzygy)
emit('syzygy', degree=1, dimension=syzygy.dimension, dimension_vector=syzygy.dimension_vector)
value = step('Ext2(Z,Z)', lambda: syzygy.ext1_dimension(Z))
emit('Ext', degree=2, target='Z', dimension=value)
values = step('Ext2(Z,projectives)', lambda: syzygy.ext1_dimensions(projectives))
emit('Ext', degree=2, target='regular', summand_dimensions=values, dimension=sum(values))
emit('completed')
