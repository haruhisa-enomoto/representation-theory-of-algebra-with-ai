"""Compute defect-support flats and certify their unique middle-term candidates.

Prediction uses only theta/tau matrices and, for finite fields, their size.
Preserved QPA tables are used afterward for comparison. Over an infinite
field all flats occur; over finite fields their occurrence is counted.
"""
import argparse
import hashlib
import json
import sys
from collections import defaultdict
from datetime import datetime
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.finite_ar_reconstruction import FiniteARGraph, _ladder_sum


def predict(theta, tau_matrix, completions=False, checkpoint=None, candidate_flats=False):
    right, tau = tuple(map(tuple, theta)), tuple(map(tuple, tau_matrix))
    n = len(right)
    vertices = frozenset(range(n))
    graph = FiniteARGraph(right, tuple(zip(*right)), tau, tuple(zip(*tau)))
    projectives = frozenset(j for j in vertices if not any(row[j] for row in tau))
    unit = lambda j: tuple(int(i == j) for i in range(n))

    @lru_cache(128)
    def quotient(killed):
        q = graph.quotient(killed)
        alive = tuple(i for i in vertices if i not in killed)
        def restrict(matrix):
            return tuple(tuple(matrix[i][j] for j in alive) for i in alive)
        return (alive, restrict(q.theta_right), restrict(q.tau_right),
                restrict(q.theta_left), restrict(q.tau_left))

    @lru_cache(4096)
    def column(killed, target):
        if target in killed:
            return (0,)*n
        alive, right, tr, _, _ = quotient(killed)
        value = _ladder_sum(right, tr, tuple(int(i == target) for i in alive))
        expanded = [0]*n
        for i, a in zip(alive, value):
            expanded[i] = a
        return tuple(expanded)

    @lru_cache(4096)
    def row(killed, source):
        if source in killed:
            return (0,)*n
        alive, _, _, left, tl = quotient(killed)
        value = _ladder_sum(left, tl, tuple(int(i == source) for i in alive))
        expanded = [0]*n
        for i, a in zip(alive, value):
            expanded[i] = a
        return tuple(expanded)

    columns = [column(frozenset(), j) for j in vertices]
    hom = tuple(zip(*columns))
    mesh = tuple(tuple(int(i == j)-right[i][j]+tau[i][j] for j in vertices)
                 for i in vertices)
    assert all(sum(hom[i][t]*mesh[t][j] for t in vertices) == int(i == j)
               for i in vertices for j in vertices)
    inverse_tau = [next((j for j in vertices if tau[u][j]), None) for u in vertices]
    ext = tuple(tuple(0 if inverse_tau[u] is None else
                      column(projectives, v)[inverse_tau[u]] for u in vertices)
                for v in vertices)

    if completions:
        injectives = frozenset(i for i in vertices if not any(tau[i]))
        opposite = FiniteARGraph(graph.theta_left, graph.theta_right,
                                 graph.tau_left, graph.tau_right)
        envelopes = opposite.approximations(injectives)
        covers = graph.approximations(projectives)

    def flat_triple(left, middle, right_end):
        defect = tuple(sum(hom[t][j]*(left[j]+right_end[j]-middle[j])
                           for j in vertices) for t in vertices)
        if min(defect) < 0:
            return False
        z = frozenset(t for t in vertices if not defect[t])
        c = tuple(sum(left[i]*tau[i][j] for i in vertices) for j in vertices)
        def dim(killed):
            return sum(c[i]*right_end[j]*column(killed | projectives, j)[i]
                       for i in vertices if c[i] for j in vertices if right_end[j])
        d = dim(z)
        return all(dim(z | {t}) < d for t in vertices-z)

    def completions_pass(u, v, middle):
        return (flat_triple(middle,
                           tuple(unit(v)[j]+envelopes[u].source[j] for j in vertices),
                           envelopes[u].kernel)
                and flat_triple(covers[v].kernel,
                                tuple(unit(u)[j]+covers[v].source[j] for j in vertices),
                                middle))

    def candidates(u, v):
        bound = tuple(columns[u][t]+columns[v][t] for t in vertices)
        eligible = tuple(j for j in vertices if all(columns[j][t] <= bound[t]
                                                    for t in vertices))
        def visit(position, residual, multiplicities):
            if position == len(eligible):
                if all(residual[p] == 0 for p in projectives):
                    yield tuple(multiplicities), residual
                return
            j = eligible[position]
            limit = min(residual[t]//columns[j][t] for t in vertices if columns[j][t])
            for a in range(limit+1):
                multiplicities[j] = a
                yield from visit(position+1,
                                 tuple(residual[t]-a*columns[j][t] for t in vertices),
                                 multiplicities)
            multiplicities[j] = 0
        for m, delta in visit(0, bound, [0]*n):
            if any(delta[t] > min(hom[t][v], ext[t][u]) for t in vertices):
                continue
            dual = tuple(hom[u][t]+hom[v][t]-sum(m[j]*hom[j][t] for j in vertices)
                         for t in vertices)
            if any(not 0 <= dual[t] <= min(hom[u][t], ext[v][t]) for t in vertices):
                continue
            if any(delta) and (delta[v] == 0 or dual[u] == 0):
                continue
            zeros = frozenset(t for t in vertices if not delta[t])
            dual_zeros = frozenset(t for t in vertices if not dual[t])
            upper, dual_upper = column(zeros, v), row(dual_zeros, u)
            if any(delta[t] > upper[t] or dual[t] > dual_upper[t] for t in vertices):
                continue
            yield m, delta, zeros

    records = []
    signature = dict(theta=theta, tau=tau_matrix, completions=completions,
                     candidate_flats=candidate_flats)
    if checkpoint is not None and checkpoint.exists():
        saved = json.loads(checkpoint.read_text())
        assert saved['signature'] == signature, 'checkpoint has different input or options'
        records = saved['pairs']
        assert len(records) % n == 0
        assert all((r['u'], r['v']) == divmod(i, n) for i, r in enumerate(records))
        print('resuming after', len(records), 'ordered pairs', flush=True)
    for u in vertices:
        if u*n < len(records):
            continue
        for v in vertices:
            c = inverse_tau[u]
            @lru_cache(None)
            def dimension(z):
                return 0 if c is None or c in z or v in z else column(projectives | z, v)[c]
            @lru_cache(None)
            def closure(z):
                d = dimension(z)
                if d == 0:
                    return vertices
                return z | frozenset(t for t in vertices-z if dimension(z | {t}) == d)
            groups = defaultdict(list)
            rejected = []
            completion_rejected = []
            for m, delta, zeros in candidates(u, v):
                if closure(zeros) != zeros:
                    rejected.append(m)
                    continue
                groups[zeros].append((m, delta))
            if candidate_flats:
                # Every realized flat has a candidate. For an infinite split
                # realization these are all flats. Even over a finite field,
                # omitted flats have count zero, so the count recurrence below
                # remains valid on this poset containing all realized flats.
                flats = sorted(groups, key=lambda z: (len(z), sorted(z)))
            else:
                # NextClosure independently enumerates every abstract flat.
                flats = []
                z = closure(frozenset())
                while True:
                    flats.append(z)
                    following = None
                    for t in reversed(range(n)):
                        if t in z:
                            continue
                        prefix = frozenset(range(t))
                        trial = closure((z & prefix) | {t})
                        if trial & prefix == z & prefix:
                            following = trial
                            break
                    if following is None:
                        break
                    z = following
            assert flats[-1] == vertices and len(set(flats)) == len(flats)
            # Inclusion-exclusion on the flat lattice, represented as integer
            # coefficient arrays. This counts extension classes, not orbits.
            polynomials = {}
            for z in sorted(flats, key=len, reverse=True):
                coefficients = [0]*(dimension(z)+1)
                coefficients[-1] = 1
                for y, poly in polynomials.items():
                    if z < y:
                        for degree, coefficient in enumerate(poly):
                            coefficients[degree] -= coefficient
                polynomials[z] = coefficients
            ambiguous_before = sum(len(choices) > 1 for choices in groups.values())
            if completions:
                for z, choices in groups.items():
                    if len(choices) == 1:
                        continue
                    retained = []
                    for m, delta in choices:
                        if completions_pass(u, v, m):
                            retained.append((m, delta))
                        else:
                            completion_rejected.append(m)
                    assert retained, (u, v, 'completion removed all candidates')
                    groups[z] = retained
            # Every flat is realized over an infinite field, so it must have
            # a candidate in any complete necessary candidate universe.
            assert set(groups) == set(flats), (u, v, 'flat without candidate')
            certified, ambiguous, thin = [], [], []
            for z in flats:
                choices = groups[z]
                if len(choices) == 1:
                    certified.append(choices[0][0])
                else:
                    ambiguous.append(dict(zeros=sorted(z), middles=[m for m, _ in choices]))
                if z != vertices:
                    a, b = column(z, v), row(z, c)
                    if all(min(a[t], b[t]) <= 1 for t in vertices-z):
                        targets = [m for m, delta in choices if max(delta) == 1]
                        assert len(targets) == 1
                        thin.extend(targets)
            records.append(dict(u=u, v=v, flats=[sorted(z) for z in flats],
                                counting_polynomials=[polynomials[z] for z in flats],
                                candidates_by_flat=[[m for m, _ in groups[z]] for z in flats],
                                certified=sorted(certified), ambiguous=ambiguous,
                                thin_certified=sorted(thin), rejected=sorted(rejected),
                                ambiguous_before_completions=ambiguous_before,
                                completion_rejected=sorted(completion_rejected)))
        if completions:
            print('completed source', u, 'of', n, flush=True)
        if checkpoint is not None:
            checkpoint.parent.mkdir(parents=True, exist_ok=True)
            temporary = checkpoint.with_suffix('.tmp')
            temporary.write_text(json.dumps(dict(signature=signature, pairs=records))+'\n')
            temporary.replace(checkpoint)
    return dict(hom=hom, ext=ext, pairs=records)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--completions', action='store_true')
    parser.add_argument('--prediction-only', action='store_true',
                        help='Do not require a full actual-extension oracle table.')
    parser.add_argument('--checkpoint', type=Path,
                        help='Resume completed source rows for one marked graph.')
    parser.add_argument('--candidate-flats', action='store_true',
                        help='Enumerate flat zero sets from the complete candidate universe.')
    args = parser.parse_args()
    raw = args.input.read_bytes()
    source = json.loads(raw)
    assert source['complete']
    output = dict(date=datetime.now().astimezone().isoformat(), agent='/root',
                  input=str(args.input), input_sha256=hashlib.sha256(raw).hexdigest(),
                  scope='AR prediction over infinite split fields and specified finite split fields',
                  complete=False, cases=[])
    # Identical marked graphs must give identical predictions; compute once.
    predictions = {}
    for case in source['cases']:
        key = json.dumps([case['theta'], case['tau']])
        if key not in predictions:
            predictions[key] = predict(case['theta'], case['tau'], args.completions,
                                       args.checkpoint, args.candidate_flats)
        prediction = predictions[key]
        assert prediction['hom'] == tuple(map(tuple, case['hom']))
        if 'ext' in case:
            assert prediction['ext'] == tuple(map(tuple, case['ext']))
        if args.prediction_only:
            totals = dict(pairs=len(prediction['pairs']),
                          flats=sum(len(r['flats']) for r in prediction['pairs']),
                          ambiguous_before=sum(r['ambiguous_before_completions']
                                               for r in prediction['pairs']),
                          ambiguous_after=sum(len(r['ambiguous']) for r in prediction['pairs']),
                          completion_rejected=sum(len(r['completion_rejected'])
                                                  for r in prediction['pairs']))
            finite_counts = []
            for r in prediction['pairs']:
                counts = [sum(a*case['field']**i for i, a in enumerate(poly))
                          for poly in r['counting_polynomials']]
                assert min(counts) >= 0
                assert sum(counts) == case['field']**prediction['ext'][r['v']][r['u']]
                finite_counts.append(dict(u=r['u'], v=r['v'], counts=counts))
            totals['extension_classes'] = sum(sum(r['counts']) for r in finite_counts)
            totals['finite_realized_flats'] = sum(sum(c > 0 for c in r['counts'])
                                                  for r in finite_counts)
            for oracle in case.get('pair_oracles', []):
                r = prediction['pairs'][oracle['u']*len(prediction['hom'])+oracle['v']]
                counts = finite_counts[oracle['u']*len(prediction['hom'])+oracle['v']]['counts']
                assert not r['ambiguous']
                predicted = {tuple(ms[0]): c for ms, c in
                             zip(r['candidates_by_flat'], counts) if c}
                actual = {tuple(item['m']): item['count'] for item in oracle['counts']}
                assert predicted == actual, ('pair oracle mismatch', oracle['u'], oracle['v'])
            output['cases'].append(dict(field=case['field'], nonstandard=case['nonstandard'],
                                         totals=totals, prediction=prediction,
                                         finite_counts=finite_counts))
            print(case['field'], case['nonstandard'], totals, flush=True)
            continue
        actual = {(r['u'], r['v']): set(map(tuple, r['m'])) for r in case['middles']}
        totals = dict(flats=0, certified=0, ambiguous=0, thin_nonsplit=0,
                      rejected=0, observed_not_certified=0, certified_not_observed=0,
                      finite_certified=0, finite_mismatches=0, extension_classes=0,
                      absent_flats=0)
        finite_counts = []
        for r in prediction['pairs']:
            seen = actual[r['u'], r['v']]
            proved = set(map(tuple, r['certified']))
            assert not (seen & set(map(tuple, r['rejected'])))
            totals['flats'] += len(r['flats'])
            totals['certified'] += len(proved)
            totals['ambiguous'] += len(r['ambiguous'])
            totals['thin_nonsplit'] += len(r['thin_certified'])
            totals['rejected'] += len(r['rejected'])
            totals['observed_not_certified'] += len(seen-proved)
            totals['certified_not_observed'] += len(proved-seen)
            counts = [sum(a*case['field']**i for i, a in enumerate(poly))
                      for poly in r['counting_polynomials']]
            assert all(c >= 0 for c in counts)
            assert sum(counts) == case['field']**prediction['ext'][r['v']][r['u']]
            finite_proved = {tuple(choices[0]) for count, choices in
                             zip(counts, r['candidates_by_flat']) if count and len(choices) == 1}
            totals['extension_classes'] += sum(counts)
            totals['finite_certified'] += len(finite_proved)
            totals['finite_mismatches'] += len(finite_proved ^ seen)
            totals['absent_flats'] += counts.count(0)
            finite_counts.append(dict(u=r['u'], v=r['v'], counts=counts))
        assert totals['finite_mismatches'] == 0
        output['cases'].append(dict(field=case['field'], nonstandard=case['nonstandard'],
                                    totals=totals, prediction=prediction,
                                    finite_counts=finite_counts))
        print(case['field'], case['nonstandard'], totals, flush=True)
    output['complete'] = True
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(output, indent=2)+'\n')


if __name__ == '__main__':
    main()
