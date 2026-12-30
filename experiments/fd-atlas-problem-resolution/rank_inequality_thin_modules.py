"""Exact combinatorial screens for thin star-quiver rank-inequality pairs.

The representation-theoretic reductions are proved in the linked research note.
This script enumerates finite multisets and integer allocations; it does not
implement quotient algebras, module operations, or Hom-space linear algebra.
"""
from collections import Counter
from pathlib import Path
import argparse
import re
import json
import platform
import sys
import z3

SOURCE = Path('references/items/arxiv/0910.0284v3/source/ingleton15.tex')

def mask(s):
    return sum(1 << (ord(x)-ord('A')) for x in set(s))

def parse_side(s):
    out = Counter()
    terms = re.findall(r'(\d*)I\(([A-E]+);([A-E]+)(?:\|([A-E]+))?\)', s)
    assert len(terms) == s.count('I('), s
    for coeff, a, b, c in terms:
        coeff = int(coeff or 1)
        a, b, c = mask(a), mask(b), mask(c)
        for part, sign in [(a|c,1),(b|c,1),(a|b|c,-1),(c,-1)]:
            out[part] += coeff * sign
    return out

def inequalities():
    yield 'ingleton', 4, {3:1,5:1,9:1,6:1,10:1,1:-1,2:-1,12:-1,7:-1,11:-1}
    source = SOURCE.read_text()
    blocks = re.split(r'% Inequality # (\d+):', source)
    for idx in range(1, 49, 2):
        number = int(blocks[idx])
        block = blocks[idx+1].split(r'\end{align}')[0]
        block = re.sub(r'\\Pair\{([A-E]+)\}\{([A-E]+)\}', r'\1\2', block)
        lhs, rhs = block.split(r'\le')
        coeffs = parse_side(rhs)
        coeffs.subtract(parse_side(lhs))
        coeffs = {s:c for s,c in coeffs.items() if c}
        assert sum(coeffs.values()) == 0
        assert all(sum(c for s,c in coeffs.items() if s & (1<<i)) == 0 for i in range(5))
        yield f'dfz-{number:02}', 5, coeffs

def columns(n, coeffs):
    full = (1<<n)-1
    positive = [full^s for s,c in sorted(coeffs.items()) for _ in range(max(c,0))]
    negative = [full^s for s,c in sorted(coeffs.items()) for _ in range(max(-c,0))]
    assert len(positive)==len(negative)
    return positive,negative

def capacities(n, cols):
    result = [set() for _ in range(len(cols)+1)]
    result[0].add((0,)*n)
    for index,col in enumerate(cols):
        bits = tuple(int(bool(col&(1<<i))) for i in range(n))
        for k in range(index+1,0,-1):
            result[k].update(tuple(a+b for a,b in zip(v,bits)) for v in result[k-1])
    return result

def submasks(s):
    t = s
    while True:
        yield t
        if not t:
            break
        t = (t-1) & s

def subhom_screen(n, left, right, certificates):
    solver = z3.Solver()
    variables = {}
    available = Counter(right)
    for s, multiplicity in available.items():
        terms = []
        for t in submasks(s):
            v = z3.Int(f'y_{s}_{t}')
            variables[s,t] = v
            solver.add(v >= 0)
            terms.append(v)
        solver.add(z3.Sum(terms) <= multiplicity)
    hom = {t:z3.Sum([v for (s,u),v in variables.items() if t&u == t])
           for t in range(1<<n)}
    seen = set()
    failed = None
    for selection in range(1<<len(left)):
        cols = tuple(sorted(s for j,s in enumerate(left) if selection & (1<<j)))
        if cols in seen:
            continue
        seen.add(cols)
        counts = [sum(t&s == t for s in cols) for t in range(1<<n)]
        solver.push()
        for t,count in enumerate(counts):
            if t == 0 or t.bit_count() == 1:
                solver.add(hom[t] == count)
            elif count:
                solver.add(hom[t] >= count)
        result = solver.check()
        if result not in (z3.sat,z3.unsat):
            raise RuntimeError(f'Unresolved integer allocation: {result}')
        if result == z3.sat:
            model = solver.model()
            allocation = [(s,t,model.eval(v).as_long()) for (s,t),v in variables.items()]
            # Check every returned allocation using ordinary exact integer arithmetic.
            assert all(c >= 0 for _,_,c in allocation)
            assert all(sum(c for s,_,c in allocation if s == key) <= cap
                       for key,cap in available.items())
            observed = [sum(c for _,u,c in allocation if t&u == t)
                        for t in range(1<<n)]
            assert all(observed[t] == counts[t] if t == 0 or t.bit_count() == 1
                       else observed[t] >= counts[t] for t in range(1<<n))
            certificates.append(dict(selected_columns=cols,
                                     allocation=[x for x in allocation if x[2]]))
        solver.pop()
        if result == z3.unsat:
            failed = dict(selection=selection,columns=cols,counts=counts)
            break
    return dict(checked=len(seen),failed=failed)

def screen(output):
    output.mkdir(parents=True, exist_ok=True)
    rows = []
    with (output/'submodule-screen.jsonl').open('w') as subfile, \
         (output/'subhom-screen.jsonl').open('w') as homfile, \
         (output/'subhom-allocations.jsonl').open('w') as certfile:
        for name,n,co in inequalities():
            left,right = columns(n,co)
            lc,rc = capacities(n,left),capacities(n,right)
            misses = []
            for k,values in enumerate(lc):
                for v in sorted(values):
                    if not any(all(a<=b for a,b in zip(v,w)) for w in rc[k]):
                        misses.append([k,list(v)])
            row = dict(name=name,n=n,coefficients=co,left=left,right=right,
                       root_dimension=len(left),
                       dimension_vector=[len(left)]+[sum(bool(s&(1<<i)) for s in left) for i in range(n)],
                       left_capacity_vectors=sum(map(len,lc)),
                       right_capacity_vectors=sum(map(len,rc)),holes=misses)
            subfile.write(json.dumps(row)+'\n')
            certificates = []
            homrow = dict(name=name,**subhom_screen(n,left,right,certificates))
            homfile.write(json.dumps(homrow)+'\n')
            for certificate in certificates:
                certfile.write(json.dumps(dict(name=name,**certificate))+'\n')
            rows.append(dict(**row,subhom=homrow))
            print(json.dumps(dict(holes=len(misses),**homrow)),flush=True)
    summary = dict(status='complete',argv=sys.argv,python=platform.python_version(),
                   z3=z3.get_version_string(),source=str(SOURCE),pairs=len(rows),
                   submodule_capacities_tested=sum(r['left_capacity_vectors'] for r in rows),
                   summand_selections_tested=sum(r['subhom']['checked'] for r in rows),
                   submodule_holes=sum(len(r['holes']) for r in rows),
                   subhom_failures=sum(r['subhom']['failed'] is not None for r in rows),
                   max_module_dimension=max(sum(r['dimension_vector']) for r in rows),
                   scope='Ingleton and DFZ inequalities 1–24; coordinate capacity containment; '
                         'thin-source Hom necessary tests for full-summand submodules only; '
                         'all SAT allocations checked with exact integer arithmetic')
    (output/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')

if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args = parser.parse_args()
    screen(args.output)
