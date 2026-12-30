"""Exact endpoint-language verification for the monomial upper bounds at a vanishing leaf backtrack."""
import itertools
import json
from pathlib import Path

seed_dir = Path(__file__).resolve().parent
seeds = json.loads((seed_dir / 'loopless_cover_seeds.json').read_text())['finite']


def factors(word):
    return {word[i:j] for i in range(len(word)) for j in range(i + 1, len(word) + 1)}


def upper_seeds():
    for index in (0, 5):
        for image in itertools.permutations('012'):
            perm = ''.join(image)
            rename = str.maketrans('012', perm)
            for orient in (1, -1):
                gen = [w.translate(rename)[::orient] for w in seeds[index]]
                yield (index, perm, orient), set('012').union(*(factors(w) for w in gen))


def from_zero_words(forbidden, uppers):
    level = list('012')
    words = list(level)
    while level:
        level = [w + v for w in level for v in ('12' if w[-1] == '0' else '0')
                 if not any(p in w + v for p in forbidden)]
        words.extend(level)
    certificates = []
    for vertex in '012':
        maximal_candidates = (w for w in words if w[0] == vertex and w[-1] != vertex)
        language = set('012').union(*(factors(w) for w in maximal_candidates))
        key = next(key for key, upper in uppers if language <= upper)
        certificates.append((len(language), *key))
    return max(map(len, words)), certificates


def verify():
    uppers = list(upper_seeds())
    result = {}
    for mixed in ('01020', '02010', '10201', '20102'):
        for pure in ('02020', '20202'):
            zeros = {'101', mixed, pure}
            if (mixed, pure) == ('10201', '20202'):
                zeros.add('1020201')  # Individual central cut at the once-visited leaf.
            size, top = from_zero_words(zeros, uppers)
            reverse_size, soc = from_zero_words({w[::-1] for w in zeros}, uppers)
            assert size == reverse_size
            result[mixed + '/' + pure] = {'max_vertices': size, 'top': top, 'soc': soc}
    # In the binomial case UV is proportional to V² in the radical grading.
    # Its additional monomial degeneration has V²=VUV=0.
    zeros = {'101', '02020', '0201020'}
    size, top = from_zero_words(zeros, uppers)
    reverse_size, soc = from_zero_words({w[::-1] for w in zeros}, uppers)
    assert size == reverse_size
    result['binomial'] = {'max_vertices': size, 'top': top, 'soc': soc}
    assert len(result) == 9
    return result


if __name__ == '__main__':
    print(json.dumps(verify(), separators=(',', ':')))
