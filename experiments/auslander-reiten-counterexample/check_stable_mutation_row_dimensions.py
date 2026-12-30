"""Certify exact simple-row dimensions and bounds for fourteen core mutations."""
import argparse
from fractions import Fraction
from itertools import combinations
import hashlib
import importlib.metadata
import platform
from datetime import datetime
import json
from pathlib import Path
import re
import time
import qpa
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.module_linear_algebra_qpa import module_span_rank

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output', type=Path, default=Path('data/auslander-reiten-counterexample/stable-mutation-row-dimensions.json'))
args = parser.parse_args()
start = time.monotonic()
k = qpa.Field.rational()
data = json.loads(Path('data/auslander-reiten-counterexample/stable-transport-bounds.json').read_text())
rec = data['core']
path = qpa.PathAlgebra(k,qpa.Quiver(rec['vertices'],[tuple(a) for a in rec['arrows']]))
relations = []
for expression in rec['relations']:
    value = path.zero()
    for coefficient,word in re.findall(r'\((-?\d+)\)\*([A-Za-z0-9_*^]+)',expression):
        term = None
        for factor in word.split('*'):
            name,_,exponent = factor.partition('^')
            for _ in range(int(exponent or '1')):
                a = path.generator(name)
                term = a if term is None else term*a
        value += term.scale_left(k.element(int(coefficient)))
    relations.append(value)
e = path.quotient(relations)
ps = e.indecomposable_projectives()
ss = e.simple_modules()
cartan = [p.dimension_vector for p in ps]
def load(row):
    dims = row['dimension_vector']; actions = []
    for (s,t,name),entries in zip(rec['arrows'],row['arrow_actions'],strict=True):
        nr,nc = dims[rec['vertices'].index(s)],dims[rec['vertices'].index(t)]
        mat = [[k.element(0) for _ in range(nc)] for _ in range(nr)]
        for i,j,v in entries:
            f = Fraction(v); mat[i][j] = k.element(f.numerator,f.denominator)
        actions.append((name,mat))
    return qpa.QuiverAlgebra.from_quotient_algebra(e).right_module_over_path_algebra_with_dimensions(dims,actions)
gs = [load(row) for row in data['coefficient_modules']]
rows = [qpa.MatrixModule.direct_sum([gs[i],ss[i],ss[i]]) for i in range(3)]
env = gs[3].injective_envelope()
projection = env.cokernel_projection()
hom = ss[3].hom_basis_to(projection.range)
assert len(hom) == 1
pull = projection.pull_back_with(hom[0])
assert pull is not None and pull[0].source == pull[1].source
assert pull[0].source.dimension == 131
rows.append(qpa.MatrixModule.direct_sum([pull[0].source,ss[3]]))
assert [m.dimension for m in rows] == [10,62,62,132]
print('F rows',[m.dimension_vector for m in rows],'seconds',time.monotonic()-start,flush=True)
def generate_auxiliary_y3():
    record=json.loads(Path('data/auslander-reiten-counterexample/tensor-first-core.json').read_text())

    def make(dual):
        arrows=record['arrows'] if dual else record['arrows'][:-1]
        p=qpa.PathAlgebra(k,qpa.Quiver(record['vertices'],[tuple(a) for a in arrows]))
        relations=[]
        for expression in record['relations'] if dual else record['relations'][:21]:
            terms=re.findall(r'\((-?\d+)\)\*([A-Za-z0-9_*^]+)',expression)
            assert '+'.join(f'({c})*{w}' for c,w in terms)==expression
            value=p.zero()
            for coefficient,word in terms:
                term=None
                for factor in word.split('*'):
                    name,_,exponent=factor.partition('^')
                    for _ in range(int(exponent or '1')):
                        term=p.generator(name) if term is None else term*p.generator(name)
                value+=term.scale_left(k.element(int(coefficient)))
            relations.append(value)
        return p.quotient(relations)

    b,e=make(False),make(True)
    bp=b.indecomposable_projectives()

    def from_images(images,target):
        maps=[v.hom_from_projective() for v in images]
        domain=qpa.MatrixModule.direct_sum([m.source for m in maps])
        answer=domain.zero_map_to(target)
        for projection,m in zip(domain.direct_sum_projections(),maps,strict=True):
            answer+=projection.compose(m)
        return answer

    def quotient_by_loops(projective,loops):
        gen=projective.minimal_generating_set()[0]
        return from_images([gen.act_by_quotient_element(a) for a in loops],projective)

    choices=('M','s')
    loops=[]
    for factor,choice in enumerate(choices,1):
        a=b.generator(f't{factor}_f')
        if choice=='M': a=a*b.generator(f'u{factor}_f')
        loops.append(a)
    n=quotient_by_loops(bp[3],loops).cokernel()
    assert n.dimension_vector == [0,1,0,1]
    mu_parts=[]
    zero=b.zero_module()
    summands=[(1,[['x1_f'],['t2_e']])]
    for vertex,loop_names in summands:
        if not n.dimension_vector[vertex]: continue
        assert n.dimension_vector[vertex]==1
        values=[]
        for names in loop_names:
            a=b.generator(names[0])
            for name in names[1:]: a=a*b.generator(name)
            values.append(a)
        relation=quotient_by_loops(bp[vertex],values)
        image=next(v for v in n.basis_elements() if v.support_vertices==[vertex+1])
        evaluation=image.hom_from_projective()
        assert relation.compose(evaluation).is_zero
        mu=relation.morphism_on_cokernel(zero.zero_map_to(n),relation.source.zero_map_to(zero),evaluation)
        assert mu is not None
        print('relative summand',vertex,mu.source.dimension_vector,'rank',mu.image_module().dimension,flush=True)
        mu_parts.append(mu)
    q=qpa.MatrixModule.direct_sum([m.source for m in mu_parts])
    mu=q.zero_map_to(n)
    for projection,m in zip(q.direct_sum_projections(),mu_parts,strict=True): mu+=projection.compose(m)
    comparison=mu.comparison_lifting_to_projective_resolution()

    def cone_differential(degree):
        dn=comparison.range.differential(degree)
        dq=comparison.source.differential(degree-1)
        f=comparison.morphism(degree-1)
        source=qpa.MatrixModule.direct_sum([dn.source,dq.source])
        target=qpa.MatrixModule.direct_sum([dn.range,dq.range])
        projs=source.direct_sum_projections()
        incl=target.direct_sum_inclusions()
        result=projs[0].compose(dn).compose(incl[0])
        result+=projs[1].compose(f).compose(incl[0])
        result+=projs[1].compose(dq.negate()).compose(incl[1])
        return result

    def induce(d):
        sc=d.source.projective_cover()
        tc=d.range.projective_cover()
        assert sc.is_isomorphism and tc.is_isomorphism
        d=sc.compose(d).compose(tc.inverse())
        ep=e.indecomposable_projectives()
        source=qpa.MatrixModule.direct_sum([ep[i-1] for i in d.source.projective_description()])
        target=qpa.MatrixModule.direct_sum([ep[i-1] for i in d.range.projective_description()])
        matrix=d.projective_matrix()
        generators=[p.minimal_generating_set()[0] for p in target.direct_sum_summands()]
        inclusions=target.direct_sum_inclusions()
        answer=source.zero_map_to(target)
        for column,projection in enumerate(source.direct_sum_projections()):
            value=target.zero_element()
            for row,inclusion in enumerate(inclusions):
                poly=e.zero()
                for path,coefficient in matrix[row][column].terms:
                    word=None
                    for g in path.walk_or_vertex(): word=e.generator(g.name) if word is None else word*e.generator(g.name)
                    poly+=word.scale_left(coefficient)
                if not poly.is_zero: value+=inclusion.image(generators[row].act_by_quotient_element(poly))
            if not value.is_zero: answer+=projection.compose(value.hom_from_projective())
        return answer

    for degree in range(1,8):
        comparison.morphism(degree-1)
        print('comparison',degree-1,'elapsed',time.monotonic()-start,flush=True)
    d=cone_differential(7)
    print('cone d7',d.source.dimension,d.range.dimension,'elapsed',time.monotonic()-start,flush=True)
    de=induce(d)
    current=de.cokernel()
    print('initial induced',current.dimension_vector,'elapsed',time.monotonic()-start,flush=True)
    rows=[current.dimension_vector]
    for step in range(3):
        inclusion=current.injective_envelope()
        current=inclusion.cokernel()
        rows.append(current.dimension_vector)
        print('cosyzygy',step+1,current.dimension_vector,'elapsed',time.monotonic()-start,flush=True)


    return current, rows

aux3, aux_chain = generate_auxiliary_y3()
assert aux3.dimension_vector == [56,34,40,24]
# The two equivalent presentations have distinct QPA algebra handles.
# Rebuild the row over the handle used by the mutation calculations.
aux3 = load({'dimension_vector':aux3.dimension_vector,'arrow_actions':[
    [[i,j,str(v)] for i,row in enumerate(mat) for j,v in enumerate(row) if not v.is_zero]
    for mat in aux3.arrow_matrices]})
old = json.loads(Path('data/auslander-reiten-counterexample/tachikawa-bimodule-minimality.json').read_text())['rows'][2]
aux2 = load({'dimension_vector':old['dimension_vector'], 'arrow_actions':[
    [[i,j,str(v)] for i,row in enumerate(mat) for j,v in enumerate(row) if Fraction(v)]
    for mat in old['arrow_matrices']]})
assert aux2.dimension_vector == [48,32,34,24]
all_results = []
for subset in [z for size in range(1,4) for z in combinations(range(4),size)]:
    complement = [i for i in range(4) if i not in subset]
    other = qpa.MatrixModule.direct_sum([ps[i] for i in complement])
    change = [[0]*4 for _ in range(4)]
    approximations = {}
    for i in complement:change[i][i] = -1
    for i in subset:
        reject = ps[i].reject_of(other)
        proj = reject.cokernel_projection(); env = proj.range.injective_envelope()
        standard = env.range.projective_cover(); assert standard.is_isomorphism
        f = proj.compose(env).compose(standard.inverse())
        approximations[i] = f
        change[i][i] = 1
        for j in f.range.projective_description():change[j-1][i] -= 1
        assert all(f.kernel().dimension_vector[j] == 0 for j in complement)
        print('approximation',i,f.range.projective_description(),'seconds',time.monotonic()-start,flush=True)
    def mul(a,b):return [[sum(x*y for x,y in zip(row,col,strict=True)) for col in zip(*b)] for row in a]
    changed = mul(mul(list(map(list,zip(*change))),cartan),change)
    pdims = list(map(sum,changed))
    quotients = {}; images = {}
    for j in complement:
        rad = ps[j].radical_inclusion()
        gens = [rad.image(v) for v in rad.source.basis_elements()
                if any(v.support_vertices == [l+1] for l in complement)]
        inc = ps[j].subrepresentation_inclusion(gens)
        images[j] = inc.source; quotients[j] = inc.cokernel()
        q = quotients[j]
        for i,f in approximations.items():
            gen = f.source.minimal_generating_set()[0]
            hs = f.range.hom_basis_to(q)
            rank = module_span_rank(q, [f.compose(h).image(gen) for h in hs])
            assert rank == len(hs) == q.dimension_vector[i]
        assert [q.dimension_vector[l] for l in complement] == [int(l==j) for l in complement]
        print('Q',j,q.dimension_vector,'M',inc.source.dimension_vector,'seconds',time.monotonic()-start,flush=True)
    print('core',sum(pdims),'Cartan',changed,flush=True)
    out = {'subset':list(subset),'cartan':changed,'core_dimension':sum(pdims),'rows':[]}
    for i,y in enumerate(rows):
        chi = [sum(change[l][j]*y.dimension_vector[l] for l in range(4)) for j in range(4)]
        h = {j:len(quotients[j].hom_basis_to(y)) for j in complement}
        vector = [chi[l]+sum(h[j]*changed[j][l] for j in complement) for l in range(4)]
        out['rows'].append({'i':i,'representative':vector,'h':h,'dimension':sum(vector)})
        print('row',i,'representative',vector,'dimension',sum(vector),'seconds',time.monotonic()-start,flush=True)
    exact = 200+sum(pdims)+sum(ps[i].dimension*r['dimension'] for i,r in enumerate(out['rows']))
    partial = 2*sum(pdims)+sum(pdims[i]*out['rows'][i]['dimension'] for i in subset)
    out['one_sided_exact_dimension'] = exact
    out['simultaneous_unchanged_rows_bound'] = partial
    def stable_vector(y):
        chi = [sum(change[l][j]*y.dimension_vector[l] for l in range(4)) for j in range(4)]
        hs = {j:len(quotients[j].hom_basis_to(y)) for j in complement}
        return [chi[l]+sum(hs[j]*changed[j][l] for j in complement) for l in range(4)], hs
    if subset == (1,):
        vec,hs = stable_vector(gs[2].projective_cover().kernel())
        assert vec == [32,30,22,14]
        # Phi(S'_2)=Omega S_2, and soc(G_2) has no S_2.
        row_minimum = sum(vec)+2
        partial += pdims[2]*row_minimum
        out['extra_row'] = {'i':2,'kernel_vector':vec,'hom':hs,'F_row_minimum':row_minimum}
    elif subset == (0,1):
        vec,hs = stable_vector(aux3)
        assert vec == [48,42,32,16]
        row_minimum = sum(vec)+2-2*pdims[3]
        partial += pdims[3]*row_minimum
        out['extra_row'] = {'i':3,'kernel_vector':vec,'hom':hs,'F_row_minimum':row_minimum}
    elif subset == (1,3):
        vec,hs = stable_vector(aux2)
        assert vec == [16,16,14,14]
        # At most two copies of P'_2 can split off; keep a nonnegative row.
        candidates = [sum(vec)+2-n*pdims[2] for n in range(3) if sum(vec)+2-n*pdims[2]>=0]
        row_minimum = min(candidates)
        partial += pdims[2]*row_minimum
        out['extra_row'] = {'i':2,'kernel_vector':vec,'hom':hs,'F_row_minimum':row_minimum}
    out['simultaneous_bound_before_symmetry'] = partial
    all_results.append(out)
    print('one-sided exact',exact,'simultaneous partial',partial,flush=True)
by_subset = {tuple(r['subset']):r for r in all_results}
for a,b in [((1,),(2,)),((0,1),(0,2)),((1,3),(2,3))]:
    by_subset[b]['symmetry_source'] = list(a)
    by_subset[b]['simultaneous_bound_before_symmetry'] = by_subset[a]['simultaneous_bound_before_symmetry']
for r in all_results:
    assert r['simultaneous_bound_before_symmetry'] > 7708
inputs = ['stable-transport-bounds.json','tensor-first-core.json','tachikawa-bimodule-minimality.json']
def dump(m):
    return {'dimension_vector':m.dimension_vector,'arrow_actions':[
        [[i,j,str(v)] for i,row in enumerate(mat) for j,v in enumerate(row) if not v.is_zero]
        for mat in m.arrow_matrices]}
output = {
    'date':datetime.now().astimezone().isoformat(), 'agent':'/root',
    'engine':'Python QPA', 'qpa_version':importlib.metadata.version('qpa-rust'),
    'python_version':platform.python_version(), 'field':'Q',
    'conventions':'Right modules; traversal-order paths; cohomological mutation degrees 0,1.',
    'inputs':{n:hashlib.sha256((Path('data/auslander-reiten-counterexample')/n).read_bytes()).hexdigest() for n in inputs},
    'auxiliary_y3':dump(aux3),'auxiliary_y3_cosyzygies':aux_chain,
    'mutations':all_results, 'elapsed_seconds':time.monotonic()-start}
args.output.write_text(json.dumps(output,indent=2)+'\n')
print('PASS: all fourteen specified unquotiented simultaneous transports exceed 7708',flush=True)
