"""Exact minimum length of an exchange-balanced multiplicative path filtration."""
from collections import Counter, defaultdict
from functools import cache
import json


def presentation():
    runs = [
        ("30",2), ("31",2), ("21",2), ("02",1), ("10",2), ("21",2), ("02",1),
        ("13",2), ("31",1), ("01",2), ("03",2), ("30",2), ("20",4), ("23",4),
        ("31",1), ("03",2), ("32",1), ("12",2), ("13",2), ("03",1), ("13",1),
    ]
    arrow = [tuple(map(int, edge)) for edge, count in runs for _ in range(count)]
    expansion = {7:(38,0), 8:(38,1), 15:(37,2), 16:(37,3)}
    all_words = {(i, ()):i for i in range(4)}
    for a, (source, target) in enumerate(arrow):
        for (i, word), j in tuple(all_words.items()):
            if j == source:
                all_words[i, word + expansion.get(a, (a,))] = target
    block = defaultdict(set)
    for (i, word), j in all_words.items():
        if word:
            block[i,j].add(word)
    assert len(all_words) == 2503
    return arrow, block


SCORES = {
    (6,9,12,19):6, (6,9,12,29):6, (6,9,12,32):5, (6,9,33):6, (6,9,35):5,
    (6,21):4, (6,25):5, (11,25):3, (17,19):4, (17,32):3, (25,29):3,
}


def main():
    arrow, block = presentation()
    words = set.union(*block.values())
    exchange = (1,0,2,3)
    packet = list(range(len(arrow)))
    for a in range(1, len(arrow)):
        if arrow[a] == arrow[a-1]:
            packet[a] = packet[a-1]

    @cache
    def depth(w):
        if not w:
            return 0
        values = [1 + depth(w[1:])]
        for prefix, score in SCORES.items():
            if w[:len(prefix)] == prefix:
                values.append(score + depth(w[len(prefix):]))
        return max(values)

    f = {word:depth(tuple(packet[a] for a in word)) for word in words}
    assert all(f[w] >= len(w) for w in words)
    cuts = 0
    for w in words:
        for k in range(1, len(w)):
            assert f[w] >= f[w[:k]] + f[w[k:]]
            cuts += 1
    hist = {ij:Counter(f[w] for w in group) for ij, group in block.items()}
    for (i, j), v in hist.items():
        assert v == hist[exchange[i], exchange[j]]
    layers = [[[hist[i,j][r] for j in range(4)] for i in range(4)]
              for r in range(1, 1+max(f.values()))]
    assert len(layers) == 9

    deep = sum(len(w)>=4 for w in block[1,1])
    assert deep == 16 and len(block[0,0]) == 20
    captured = {(11,c) for c in (21,22,23,24)} | {(a,b) for a in (17,18) for b in (19,20)}
    length_nine = defaultdict(set)
    for a in (2,3,4,5):
        for b in (0,1):
            for c in (30,31):
                left, right = (a,38,b), (c,32)
                assert left in words and right in words
                assert {x for x in block[0,0] if left+x+right in words} == captured
                subset = {left+x+right for x in captured}
                key = (arrow[a][0],2)
                assert subset.isdisjoint(length_nine[key])
                length_nine[key].update(subset)
    assert {k:len(v) for k,v in length_nine.items()} == {(2,2):64,(3,2):64}
    longest = max(map(len, words))
    witness = (0, 6, 9, 12, 19, 31, 32)
    assert longest == len(witness) and witness in words
    assert {w for w in block[1, 0] if len(w) == 2 and arrow[w[0]][1] == 2} == set()
    assert {j for _,j in arrow} == {i for i,_ in arrow} == set(range(4))
    total = [sum(map(sum, m)) for m in layers]
    assert total == [35,112,196,404,336,536,368,416,96]
    print(json.dumps({"minimum":len(layers), "longest_old_word":longest, "socle_depth_witness":witness, "split_checks":cuts, "scores":len(SCORES),
                      "layer_dimensions":total, "peirce_layers":layers,
                      "forced_ninth_lower_bounds":{"2,2":32,"3,2":32}}))


if __name__ == "__main__":
    main()
