"""Verify the D(3) saturated-defect obstruction without searching pairs."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.finite_ar_reconstruction import FiniteARGraph, _ladder_sum


def verify(case):
    theta, tau = tuple(map(tuple, case['theta'])), tuple(map(tuple, case['tau']))
    graph = FiniteARGraph(theta, tuple(zip(*theta)), tau, tuple(zip(*tau)))
    n, hom = len(theta), case['hom']
    unit = lambda j: tuple(int(i == j) for i in range(n))
    columns = [_ladder_sum(theta, tau, unit(j)) for j in range(n)]
    assert tuple(zip(*columns)) == tuple(map(tuple, hom))
    projectives = frozenset(j for j in range(n) if not any(tau[i][j] for i in range(n)))
    injectives = frozenset(i for i in range(n) if not any(tau[i]))
    opposite = FiniteARGraph(graph.theta_left, graph.theta_right, graph.tau_left, graph.tau_right)
    envelope = opposite.approximations(injectives)[12]
    assert envelope.source == tuple(2*x for x in unit(0))
    assert envelope.kernel == unit(18)
    original_zeros = []
    for w in (42, 15):
        middle = tuple(unit(0)[i]+unit(w)[i] for i in range(n))
        original_defect = tuple(hom[t][12]+hom[t][17]-sum(hom[t][i]*middle[i]
                                for i in range(n)) for t in range(n))
        original_zeros.append({t for t in range(n) if not original_defect[t]})
        assert original_defect[17] == (2 if w == 42 else 3)
        completed_defect = tuple(sum(hom[t][i]*(middle[i]+envelope.kernel[i]
                                  -unit(17)[i]-envelope.source[i]) for i in range(n))
                                for t in range(n))
        zeros = frozenset(t for t in range(n) if not completed_defect[t])
        inverse_translate = tuple(sum(middle[i]*tau[i][j] for i in range(n)) for j in range(n))
        def dimension(killed):
            killed = killed | projectives
            quotient = graph.quotient(killed)
            column = ((0,)*n if 18 in killed else
                      _ladder_sum(quotient.theta_right, quotient.tau_right, unit(18)))
            return sum(inverse_translate[i]*column[i] for i in range(n))
        assert dimension(zeros) == 2
        violations = [t for t in range(n) if t not in zeros
                      and dimension(zeros | {t}) == 2]
        assert violations == ([4, 13, 29, 38, 42] if w == 42 else [])
        if w == 42:
            assert completed_defect[4] == 1
        oracle = case['pair_oracles'][0]
        assert (oracle['u'], oracle['v']) == (12, 17)
        counts = {tuple(item['m']): item['count'] for item in oracle['counts']}
        assert counts.get(middle, 0) == (0 if w == 42 else 96)
        assert sum(counts.values()) == 256
    assert original_zeros[0] == original_zeros[1]
    print('verified obstruction and pair oracle; nonstandard =', case['nonstandard'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=Path(
        'data/extension-closed-subcategories/d3-completion-input.json'))
    args = parser.parse_args()
    source = json.loads(args.input.read_text())
    assert source['complete']
    for case in source['cases']:
        verify(case)


if __name__ == '__main__':
    main()
