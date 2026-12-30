"""Verify the coefficient-degree-zero ordering for fourteen linear complexes."""
import importlib.metadata
import json
import platform
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.graded_square_zero_qpa import (
    kronecker_complex_specs,
    linear_chain_map_profiles,
    thin_complex_specs,
)


def main():
    specs = thin_complex_specs()+kronecker_complex_specs(2)
    profiles = linear_chain_map_profiles(2, specs)
    potential = [0, -3, -3, -3, 0, -1, -2, -2, 0, -1, 1, -2, 0, -1]
    for i in range(14):
        assert profiles[i][i] == [0, 1, 0]
        for j in range(14):
            for p in (-1, 0, 1):
                if (i != j or p != 0) and profiles[i][j][p+1]:
                    assert 5*p > potential[j]-potential[i], (i, j, p)
    output = {
        'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
        'command': 'uv run python experiments/boundedness-counterexample/middle-arrow-graded-ordering.py',
        'engine': 'qpa-rust', 'engine_version': importlib.metadata.version('qpa-rust'),
        'python_version': platform.python_version(), 'field': 'GF(2)', 'module_side': 'right',
        'scope': 'All coefficient-degree-zero chain maps in shifts -1,0,1 for fourteen specified complexes',
        'conventions': 'Path degree grading; projective generators in cohomological degree n placed in internal degree -n',
        'pool': specs, 'profiles': profiles, 'profile_degrees': [-1, 0, 1],
        'potential_numerators': potential, 'potential_denominator': 5,
        'certificate_checks_passed': True,
    }
    path = Path('data/boundedness-counterexample/middle-arrow-tensor-pool/graded-ordering.json')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps({'output': str(path), 'verified': True, 'potential_numerators': potential}), flush=True)


if __name__ == '__main__':
    main()
