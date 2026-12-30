"""Check every quotient-minimal endpoint language against a finite collection of upper and lower algebras."""
from itertools import permutations
import json
from pathlib import Path
import subprocess
import sys

def check_loopless_cover(envelopes, finite, infinite):
    def embeddings(words):
        return {tuple(sorted(w.translate(str.maketrans('012',''.join(p)))[::sign] for w in words))
                for p in permutations('012') for sign in (1,-1)}

    lower = sorted({words for maximal, _ in infinite for words in embeddings(maximal)})
    upper = [frozenset('012') | {w[i:j] for w in maximal for i in range(len(w)) for j in range(i+1,len(w)+1)}
             for words in finite for maximal in embeddings(words)]
    results = []
    for raw in envelopes:
        envelope = set(raw)
        generators = sorted(w for w in envelope if w[0] == '0' and w[-1] != '0')
        masks = {w: sum(1 << i for i, s in enumerate(generators) if w in s) for w in envelope}
        obstruction_masks = sorted({tuple(sorted(masks[w] for w in words)) for words in lower
                                    if all(w in envelope for w in words)})
        finite_masks = sorted({sum(1 << i for i,w in enumerate(generators) if w in language)
                               for language in upper},key=int.bit_count,reverse=True)
        examined = set()
        finite_leaves = 0

        def visit(state):
            nonlocal finite_leaves
            if state in examined:
                return
            examined.add(state)
            if any(not state & ~mask for mask in finite_masks):
                finite_leaves += 1
                return
            branches = [tuple(state & ~b for b in bad) for bad in obstruction_masks if all(state & b for b in bad)]
            if not branches:
                remaining = [w for i,w in enumerate(generators) if state & (1 << i)]
                raise ValueError(f'No finite upper or infinite lower certificate for {remaining}')
            best = min(branches,key=lambda branch:max(child.bit_count() for child in branch))
            for child in best:
                visit(child)

        visit((1 << len(generators)) - 1)
        results.append((len(envelope),len(examined),finite_leaves))
    return results


if __name__ == '__main__':
    generator = Path(__file__).with_name('enumerate_cocenter_one.py')
    report = json.loads(subprocess.check_output([sys.executable, str(generator), 'loopless-reduction'], text=True))
    with Path(__file__).with_name('loopless_cover_seeds.json').open() as stream:
        seeds = json.load(stream)
    finite = seeds['finite']
    infinite = seeds['infinite']
    if len(finite) != 53 or len(infinite) != 11:
        raise ValueError('Unexpected number of bounding languages')
    checks = check_loopless_cover(report['envelopes'], finite, infinite)
    if sorted(checks) != [(24,1,1),(24,1,1),(462,149,78),(462,149,78),(497,176,99)]:
        raise ValueError(f'Unexpected cover calculations: {checks}')
    print(json.dumps({'finite': finite, 'infinite': infinite, 'cover': checks}))
