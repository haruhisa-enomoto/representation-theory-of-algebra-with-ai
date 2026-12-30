"""AR-only realization criteria, checked against preserved QPA D2 tables.

No standardness assumption or separating-weight solver. The rigid-endpoint
criterion has algebraically closed field scope. Approximation reconstruction
and the necessary defect bounds also apply over the finite test fields.
"""
import argparse
import hashlib
import json
import sys
from datetime import datetime
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.finite_ar_reconstruction import FiniteARGraph, _ladder_sum


def analyze(case):
    right, tau = tuple(map(tuple, case['theta'])), tuple(map(tuple, case['tau']))
    n = len(right)
    graph = FiniteARGraph(right, tuple(zip(*right)), tau, tuple(zip(*tau)))
    opposite = FiniteARGraph(graph.theta_left, right, graph.tau_left, tau)
    projectives = frozenset(j for j in range(n) if not any(row[j] for row in tau))
    injectives = frozenset(i for i in range(n) if not any(tau[i]))
    unit = lambda x: tuple(int(i == x) for i in range(n))
    columns = tuple(_ladder_sum(right, tau, unit(j)) for j in range(n))
    hom = tuple(zip(*columns))
    mesh = tuple(tuple(int(i == j)-right[i][j]+tau[i][j] for j in range(n)) for i in range(n))
    assert all(sum(hom[i][k]*mesh[k][j] for k in range(n)) == int(i == j)
               for i in range(n) for j in range(n))
    assert hom == tuple(map(tuple, case['hom']))
    costable = graph.quotient(injectives)
    costable_columns = tuple((0,)*n if j in injectives else _ladder_sum(
        costable.theta_right, costable.tau_right, unit(j)) for j in range(n))
    ext = tuple(tuple(sum(tau[t][v]*costable_columns[t][u] for t in range(n))
                      for u in range(n)) for v in range(n))
    assert ext == tuple(map(tuple, case['ext']))
    rigid = frozenset(i for i in range(n) if ext[i][i] == 0)

    def candidates(bound):
        def visit(j, residual, prefix):
            if j == n:
                if all(residual[p] == 0 for p in projectives):
                    yield tuple(prefix), residual
                return
            limit = min(residual[i]//columns[j][i] for i in range(n) if columns[j][i])
            for multiplicity in range(limit+1):
                following = tuple(residual[i]-multiplicity*columns[j][i] for i in range(n))
                yield from visit(j+1, following, prefix+[multiplicity])
        yield from visit(0, tuple(bound), [])

    @lru_cache(None)
    def hammock(support, endpoint, dual):
        if endpoint not in support:
            return (0,)*n
        quotient = graph.quotient(frozenset(set(range(n))-set(support)))
        return _ladder_sum(quotient.theta_left if dual else quotient.theta_right,
                           quotient.tau_left if dual else quotient.tau_right, unit(endpoint))

    @lru_cache(None)
    def approximations(support, dual):
        kept = frozenset(set(range(n))-set(support))
        return (opposite if dual else graph).approximations(kept)

    actual = {(r['u'], r['v']): set(map(tuple, r['m'])) for r in case['middles']}
    records = []
    totals = dict(actual=sum(map(len, actual.values())), rigid_pairs=0, rigid_outputs=0,
                  approximation_nonsplit=0, remaining_actual_nonsplit=0,
                  necessary_outputs=0, necessary_extras=0)
    for u in range(n):
        for v in range(n):
            split = tuple(int(i == u)+int(i == v) for i in range(n))
            bound = tuple(columns[u][t]+columns[v][t] for t in range(n))
            necessary, reconstructed, rigid_pred = set(), {split}, set()
            for m, delta in candidates(bound):
                if u in rigid and v in rigid and delta[u] == 0:
                    rigid_pred.add(m)
                if any(delta[t] > min(hom[t][v], ext[t][u]) for t in range(n)):
                    continue
                dual = tuple(hom[u][t]+hom[v][t]-sum(m[j]*hom[j][t] for j in range(n))
                             for t in range(n))
                if any(not 0 <= dual[t] <= min(hom[u][t], ext[v][t]) for t in range(n)):
                    continue
                if any(delta) and (delta[v] == 0 or dual[u] == 0):
                    continue
                support = tuple(t for t in range(n) if delta[t])
                dual_support = tuple(t for t in range(n) if dual[t])
                upper = hammock(support, v, False)
                dual_upper = hammock(dual_support, u, True)
                if any(delta[t] > upper[t] or dual[t] > dual_upper[t] for t in range(n)):
                    continue
                necessary.add(m)
                if not any(delta):
                    continue
                if all(not m[t] or not delta[t] for t in range(n)):
                    approximation = approximations(support, False)[v]
                    if approximation.source == m and approximation.kernel == unit(u):
                        reconstructed.add(m)
                if all(not m[t] or not dual[t] for t in range(n)):
                    approximation = approximations(dual_support, True)[u]
                    if approximation.source == m and approximation.kernel == unit(v):
                        reconstructed.add(m)
            observed = actual[u, v]
            assert observed <= necessary, ('necessary bound failed', u, v)
            assert reconstructed <= observed, ('approximation reconstruction failed', u, v)
            if u in rigid and v in rigid:
                # Agreement over these finite fields is a finite observation,
                # not a finite-field version of the geometric theorem.
                assert rigid_pred == observed, ('rigid comparison failed', u, v)
                totals['rigid_pairs'] += 1
                totals['rigid_outputs'] += len(rigid_pred)
            totals['approximation_nonsplit'] += len(reconstructed)-1
            totals['remaining_actual_nonsplit'] += len(observed-reconstructed)
            totals['necessary_outputs'] += len(necessary)
            totals['necessary_extras'] += len(necessary-observed)
            records.append(dict(u=u, v=v, necessary=sorted(necessary),
                                approximation=sorted(reconstructed),
                                extra_candidates=sorted(necessary-observed),
                                observed_remaining=sorted(observed-reconstructed)))
    return dict(field=case['field'], nonstandard=case['nonstandard'], rigid=sorted(rigid),
                hom=hom, ext=ext, totals=totals, pairs=records)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    raw = args.input.read_bytes()
    source = json.loads(raw)
    assert source['complete']
    result = dict(date=datetime.now().astimezone().isoformat(), input=str(args.input),
                  input_sha256=hashlib.sha256(raw).hexdigest(), complete=False, cases=[])
    for case in source['cases']:
        result['cases'].append(analyze(case))
        print(case['field'], case['nonstandard'], result['cases'][-1]['totals'], flush=True)
    for a, b in zip(source['cases'][::2], source['cases'][1::2]):
        assert a['field'] == b['field']
        for key in ('dimensions', 'theta', 'tau', 'hom', 'ext', 'middles'):
            assert a[key] == b[key], ('standard/nonstandard difference', a['field'], key)
    result['complete'] = True
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2)+'\n')


if __name__ == '__main__':
    main()
