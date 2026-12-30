"""Direct native-QPA finite-field reduction and bounded self-Ext probe."""
import argparse
import hashlib
import importlib.metadata
import json
import resource
import signal
import time
from fractions import Fraction
from pathlib import Path

import qpa

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--prime', type=int, required=True)
parser.add_argument('--degrees', type=int, default=3)
parser.add_argument('--regular', action='store_true')
parser.add_argument('--representatives', action='store_true')
parser.add_argument('--stage-timeout', type=int, default=180,
                    help='Alarm in seconds for each native operation (default: 180)')
parser.add_argument('--memory-gib', type=int, default=16,
                    help='Worker address-space limit in GiB (default: 16)')
args = parser.parse_args()
if min(args.degrees, args.stage_timeout, args.memory_gib) < 1:
    parser.error('degrees, stage-timeout, and memory-gib must be positive')
resource.setrlimit(resource.RLIMIT_AS, (args.memory_gib*1024**3, args.memory_gib*1024**3))
resource.setrlimit(resource.RLIMIT_CORE, (0,0))
start = time.monotonic()
def emit(event, **values):
    print(json.dumps(dict(event=event, elapsed=round(time.monotonic()-start,3),
                         peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                         **values)), flush=True)
def step(name, operation):
    emit('start', stage=name)
    signal.alarm(args.stage_timeout)
    answer=operation()
    signal.alarm(0)
    emit('done', stage=name)
    return answer

root=Path('data/auslander-reiten-counterexample')
paths=[root/'arc-explicit-presentation.json',root/'arc-explicit-witness.json']
raw=[p.read_bytes() for p in paths]
pub,witness=map(json.loads,raw)
coefficients=[Fraction(c) for terms in pub['internal_relations']+pub['connecting_relations'] for names,c in terms]
coefficients += [Fraction(c) for a in witness['arrow_matrices'] for i,j,c in a['entries']]
assert all(c.denominator % args.prime for c in coefficients), 'A denominator vanishes modulo the selected prime'
f=qpa.Field.prime(args.prime)
emit('inputs', version=importlib.metadata.version('qpa-rust'), prime=args.prime,
     max_degree=args.degrees, stage_timeout_seconds=args.stage_timeout, address_space_limit_gib=args.memory_gib,
     denominators=sorted({c.denominator for c in coefficients}),
     sources=[dict(path=str(p),sha256=hashlib.sha256(b).hexdigest()) for p,b in zip(paths,raw)])
def scalar(c):
    c=Fraction(c)
    return f.element(c.numerator,c.denominator)
p=qpa.PathAlgebra(f,qpa.Quiver(pub['vertices'],[(t,s,a+'_op') for s,t,a in pub['arrows']]))
relations=[]
for terms in pub['internal_relations']+pub['connecting_relations']:
    r=p.zero()
    for names,c in terms:
        a=p.one()
        for name in reversed(names): a=a*p.generator(name+'_op')
        r+=a.scale_left(scalar(c))
    relations.append(r)
assert len(relations)==106
algebra=step('ordinary quotient with Groebner basis',lambda:p.quotient(relations))
dim=step('algebra dimension',algebra.dimension)
emit('algebra',dimension=None if dim is None else int(dim))
if dim is None:
    emit('stopped',reason='reduced algebra is infinite-dimensional')
    raise SystemExit(0)
actions=[]
for a in witness['arrow_matrices']:
    if not a['entries']: continue
    rows,cols=a['shape']
    matrix=[[f.element(0)]*rows for _ in range(cols)]
    for i,j,c in a['entries']: matrix[j-1][i-1]=scalar(c)
    actions.append((a['name']+'_op',matrix))
Z=step('checked witness construction',lambda:algebra.module_from_matrices(witness['dimension_vector'],actions))
assert Z.dimension==110
emit('witness',dimension=Z.dimension,dimension_vector=Z.dimension_vector)
value=step('Hom(Z,Z)',lambda:Z.hom_dimension_to(Z))
emit('Hom',target='Z',dimension=value)
source=Z
for degree in range(1,args.degrees+1):
    value=step(f'Ext{degree}(Z,Z)',lambda:source.ext1_dimension(Z))
    emit('Ext',degree=degree,target='Z',dimension=value)
    if value:
        if args.representatives:
            ext=step(f'Ext{degree} representatives',lambda:source.ext1(Z))
            assert ext.dimension==value and len(ext.basis)==value
            emit('representatives',degree=degree,dimension=ext.dimension,basis_count=len(ext.basis))
        emit('stopped',reason='nonzero positive self-Ext excludes this reduced witness')
        break
    if degree<args.degrees:
        source=step(f'syzygy {degree}',source.first_syzygy)
        emit('syzygy',degree=degree,dimension=source.dimension,dimension_vector=source.dimension_vector)
else:
    if args.regular:
        projectives=step('indecomposable projectives',algebra.indecomposable_projectives)
        emit('projectives',dimension_vectors=[x.dimension_vector for x in projectives])
        assert sum(x.dimension for x in projectives)==int(dim)
        values=step('Ext1(Z,projectives)',lambda:Z.ext1_dimensions(projectives))
        emit('Ext',degree=1,target='regular',dimension=sum(values),summand_dimensions=values)
    emit('completed',scope='requested finite self-Ext window')
