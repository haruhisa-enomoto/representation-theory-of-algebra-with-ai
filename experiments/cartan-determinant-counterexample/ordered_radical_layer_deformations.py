"""Exact integer normal-word counts and symbolic diamond checks for the two deformations."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
import json

seed = [(2,1)]*2 + [(0,2)] + [(1,0)]*2 + [(2,1)]*2 + [(0,2)]
x = [(1,3)]*2 + [(3,1)] + [(0,1)]*2 + [(0,3)]*2 + [(3,0)]
z = [(3,0)] + [(2,0)]*4 + [(2,3)]*4 + [(3,1)]
y = [(0,3)]*2 + [(3,2)] + [(1,2)]*2 + [(1,3)]*2
old = [(3,0)]*2 + [(3,1)]*2 + seed + x + z + y + [(0,3),(1,3)]
old_rules = {(37,2):15, (37,3):16, (38,0):7, (38,1):8}
same_dimension = [(25,0,22), (25,20,21), (28,0,23), (28,1,24),
                  (25,2,5), (25,3,4), (26,3,9), (28,2,10)]
extra_arrow = [(17,13,19,1), (17,14,18,1), (32,0,12,1), (33,10,15,1),
               (33,11,30,1), (33,24,20,1), (33,25,21,1), (35,27,37,1),
               (35,28,36,1), (38,0,7,1), (39,0,35,1), (39,33,34,1)]

def check(word, rules):
    assert all(a>b and word[a][1]==word[b][0] and
               (word[a][0],word[b][1])==word[c] for (a,b),(c,_) in rules.items())
    def reduce_letters(seq, first):
        order = range(len(seq)-1)
        if not first: order = reversed(order)
        for k in order:
            a,b=seq[k:k+2]
            if a<b: continue
            if (a,b) not in rules: return None
            c,power=rules[a,b]
            tail=reduce_letters(seq[:k]+[c]+seq[k+2:],first)
            return (tail[0],tail[1]+power) if tail is not None else None
        return seq,0

    diamonds=live=0
    for c,b,a in combinations(range(len(word)),3):
        if word[a][1]!=word[b][0] or word[b][1]!=word[c][0]:continue
        d=reduce_letters([a,b,c],True)
        assert d==reduce_letters([a,b,c],False),(a,b,c)
        diamonds+=1
        live+=d is not None
    inputs=defaultdict(list)
    for ab,(c,_) in rules.items(): inputs[c].append(ab)
    @cache
    def weight(c):
        return max([1]+[weight(a)+weight(b) for a,b in inputs[c]])
    layers=[[[int(i==j) for j in range(4)] for i in range(4)]]
    for c,(i,j) in enumerate(word):
        h=weight(c)
        layers.extend([[[0]*4 for _ in range(4)] for _ in range(h)])
        for d in range(len(layers)-1,h-1,-1):
            for s in range(4):layers[d][s][j]+=layers[d-h][s][i]
    while not any(map(any,layers[-1])): layers.pop()
    cartan=[[sum(m[i][j] for m in layers) for j in range(4)] for i in range(4)]
    g=[1,0,2,3]
    bad=next(d for d,m in enumerate(layers) if any(m[i][j]!=m[g[i]][g[j]] for i in range(4) for j in range(4)))
    # Reverse path DP for the highest ordered global dimension.
    ends=[0]*4
    for i,j in reversed(word):ends[j]=max(ends[j],1+ends[i])
    return dict(dimension=sum(map(sum,cartan)),cartan=cartan,
                critical_triples=diamonds,nonzero_diamonds=live,
                depth_counts=sorted(Counter(weight(i) for i in range(len(word))).items()),
                gldim_bound=max(ends),first_asymmetric_degree=bad,
                first_layers=layers[:4])

def allowable_outputs(word, a, b):
    """The quadratic coefficient condition from the decreasing triple ambiguities."""
    i,j=word[a]
    jj,k=word[b]
    if a<=b or j!=jj:
        return set()
    return {c for c,edge in enumerate(word)
            if edge==(i,k)
            and not any(a<h<c and head==i for h,(_,head) in enumerate(word))
            and not any(c<h<b and tail==k for h,(tail,_) in enumerate(word))}

def obstruction_table():
    by_endpoint=defaultdict(list)
    for a in range(len(old)):
        for b in range(a):
            cs=allowable_outputs(old,a,b)
            if cs:
                pair=old[a][0],old[b][1]
                by_endpoint[pair].append((a,b,sorted(cs)))
    assert by_endpoint[0,2]==by_endpoint[3,2]==[]
    assert {(a,b) for a,b,cs in by_endpoint[0,3]}=={(a,b) for a in (15,16) for b in (12,13)}
    assert all(cs==[17,18] for a,b,cs in by_endpoint[0,3])
    assert {(a,b) for a,b,cs in by_endpoint[2,3]}=={(a,b) for a in range(21,25) for b in (17,18)}
    assert all(cs==list(range(25,29)) for a,b,cs in by_endpoint[2,3])
    assert all(not allowable_outputs(old,a,b) for a in range(21,25) for b in (15,16))
    return {str(pair):by_endpoint[pair] for pair in [(0,2),(3,2),(0,3),(2,3)]}

if __name__=='__main__':
    fixed={ab:(c,0) for ab,c in old_rules.items()}
    first=check(old,fixed | {(a,b):(c,1) for a,b,c in same_dimension})
    shifted={(a+1,b+1):(c+1,0) for (a,b),c in old_rules.items()}
    second=check([(3,2)]+old,shifted | {(a,b):(c,q) for a,b,c,q in extra_arrow})
    assert (first['dimension'],second['dimension'])==(2503,3252)
    assert second['first_asymmetric_degree']==3
    print(json.dumps(dict(original_dimension=first,single_padding=second,obstruction_table=obstruction_table()), indent=2))
