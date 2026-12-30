#!/usr/bin/env python3
"""Print compact tables from results/results_*.json (output of audit_powered_traces.py)."""
import glob
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PN = [(2, 1), (2, 2), (2, 4), (3, 1), (3, 3), (5, 1), (5, 5)]


def main():
    id1, id2, fails, san = {}, {}, [], {}
    files = sorted(glob.glob(os.path.join(HERE, 'results', 'results_*.json')))
    for fn in files:
        d = json.load(open(fn))
        for r in d['identity1']:
            id1[(r['alg'], r['M'], r['X'], r['p'], r['n'])] = r
        for r in d['identity2']:
            key = (r['alg'], r['M'], r['p'], r['n'])
            if key not in id2 or r['status'] == 'ran':
                id2[key] = r
        fails += d['failures']
        for k, v in d['sanity'].items():
            t = san.setdefault(k, [0, 0])
            t[0] += v['checks']
            t[1] += v['violations']
    print('files:', ', '.join(os.path.basename(f) for f in files))
    hdr = ' '.join('%-9s' % ('(%d,%d)' % pn) for pn in PN)

    print('\nIDENTITY 1, f factoring through a projective bimodule.  cell = trials/failures ; "skip" = skipped for size ; "." = not applicable')
    print('%-3s %-13s %-2s %s' % ('alg', 'M', 'X', hdr))
    keys = sorted({k[:3] for k in id1}, key=lambda k: (k[0], k[1], k[2]))
    tot = [0, 0]
    for k in keys:
        cells = []
        for pn in PN:
            r = id1.get(k + pn)
            if r is None:
                cells.append('.')
            elif r['status'] != 'ran':
                cells.append('skip')
            else:
                cells.append('%d/%d' % (r['trials'], r['failures']))
                tot[0] += r['trials']
                tot[1] += r['failures']
        print('%-3s %-13s %-2s %s' % (k[0], k[1], k[2], ' '.join('%-9s' % c for c in cells)))
    print('total trials %d, total failures %d' % tuple(tot))

    print('\nIDENTITY 1: is the test non-vacuous?  cell = number of distinct values of t_n(T(f)) seen / '
          'disagreements when T(f) is paired with tau_n(f\') of a different f\'')
    print('%-3s %-13s %-2s %s' % ('alg', 'M', 'X', hdr))
    for k in keys:
        cells = []
        for pn in PN:
            r = id1.get(k + pn)
            if r is None or r['status'] != 'ran':
                cells.append('.')
            else:
                cells.append('%dv %d/%d' % (len(r['distinct_values_tT']), r['shuffled_pair_disagreements'],
                                            r['shuffled_pairs']))
        print('%-3s %-13s %-2s %s' % (k[0], k[1], k[2], ' '.join('%-9s' % c for c in cells)))

    print('\nNEGATIVE CONTROL for Identity 1 (f NOT required to factor through a projective).')
    print('  id  = f = canonical iso M(x)A -> A(x)M (X = A only): "ok" congruence holds, "F" fails')
    print('  rnd = random bimodule maps MX -> XM: number of congruence failures / trials ("-" = Hom system too large or zero)')
    print('%-3s %-13s %-2s %s' % ('alg', 'M', 'X', ' '.join('%-11s' % ('(%d,%d)' % pn) for pn in PN)))
    for k in keys:
        cells = []
        for pn in PN:
            r = id1.get(k + pn)
            if r is None or r['status'] != 'ran':
                cells.append('.')
                continue
            neg = r['negative_control']
            s = ''
            if 'identity' in neg:
                s += 'id:' + ('ok' if neg['identity']['congruence_holds'] else 'F') + ' '
            nr = neg.get('random_bimodule_maps')
            s += ('%d/%d' % (nr['congruence_fails'], nr['trials'])) if isinstance(nr, dict) else '-'
            cells.append(s)
        print('%-3s %-13s %-2s %s' % (k[0], k[1], k[2], ' '.join('%-11s' % c for c in cells)))

    for hyp, title in ((True, 'IDENTITY 2, M = A + P (hypothesis satisfied).'),
                       (False, 'IDENTITY 2 formula evaluated OUTSIDE its hypothesis (informative only).')):
        print('\n' + title + '  cell = lhs|rhs  with lhs = t_n(L), rhs = dim[M] + t_n(rho_n) - t_n(rho_{n+1}) mod p^(r+1);'
              ' "!" marks lhs != rhs')
        print('%-3s %-13s %s' % ('alg', 'M', hdr))
        keys2 = sorted({k[:2] for k, r in id2.items() if r['hypothesis_M=A+P'] == hyp})
        nrun = nfail = nskip = 0
        for k in keys2:
            cells = []
            for pn in PN:
                r = id2.get(k + pn)
                if r is None:
                    cells.append('.')
                elif r['status'] != 'ran':
                    cells.append('skip')
                    nskip += 1
                else:
                    nrun += 1
                    nfail += 0 if r['holds'] else 1
                    cells.append('%d|%d%s' % (r['tL'], r['rhs'], '' if r['holds'] else '!'))
            print('%-3s %-13s %s' % (k[0], k[1], ' '.join('%-9s' % c for c in cells)))
        print('cases run %d, lhs != rhs in %d, skipped %d' % (nrun, nfail, nskip))

    print('\nSANITY CHECKS (all runs)')
    for k, v in sorted(san.items()):
        print('  %-100s checks=%-6d violations=%d' % (k, v[0], v[1]))
    print('\nFAILURE RECORDS under the stated hypotheses: %d' % len(fails))
    for f in fails:
        print('  ', {k: v for k, v in f.items() if k != 'f'})


if __name__ == '__main__':
    main()
