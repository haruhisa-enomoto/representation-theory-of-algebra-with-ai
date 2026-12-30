"""Exact sign and quadratic-obstruction sieve for extensions of the 93D quotient."""
from collections import Counter
from itertools import combinations, product
import json

# Each row gives all possible vertex itineraries of a dual quadratic coordinate.
# The list is obtained by contracting the two sextic tensors to degree two.
ROW_TYPES = {
    ((0,2,0),(0,3,0)):1, ((0,2,1),(0,3,1)):1,
    ((0,3,0),):1, ((0,3,1),):1,
    ((1,2,0),(1,3,0)):1, ((1,2,1),(1,3,1)):1,
    ((1,3,0),):1, ((1,3,1),):1,
    ((2,0,3),(2,1,3)):2, ((3,0,2),):1, ((3,0,3),):4,
    ((3,0,3),(3,1,3)):2, ((3,1,2),):1, ((3,1,3),):4,
}
ARROWS = [[0,0,2,5], [0,0,2,5], [4,4,0,4], [4,4,1,0]]
EDGE_TYPES = [(0,2),(2,0),(0,3),(3,0),(2,3),(3,2)]
TEST_VALUES = [(1,4),(1,3),(1,5),(2,7),(3,10),(2,5),(1,2),
               (3,8),(4,11),(2,9),(3,7),(4,7),(2,3),(1,1)]


def options(cost, forward):
    """Endpoint increments that escape the indicated triangle obstruction."""
    for i in range(cost // 2 + 1):
        for j in range((cost - 2*i) // 2 + 1):
            k = cost - 2*(i+j)
            if forward:
                forced = i<=4 and j<=6 and k<=3 and i+j+k<=6
            else:
                forced = i<=4 and j<=3 and k<=5 and i+j+k<=5
            if not forced:
                yield i,j,k


def signed_profiles(total):
    for a in range((total-6)//4+1):
        for x in range(max(0,4-a),total-4*a-6+1):
            for y in range(max(0,4-a,4-x),total-4*a-6-x+1):
                free = total - 4*a - 6 - x - y
                for cost in range(4,free-6+1):
                    for p,q,r in options(cost,True):
                        for u,v,s in options(free-cost,False):
                            det = ((9+2*a)*((1+x)*(19+y)-(8+s)*(3+r))
                                   -(2+u)*((10+2*q)*(19+y)-(8+s)*(18+2*v))
                                   +(9+p)*((10+2*q)*(3+r)-(1+x)*(18+2*v)))
                            if det == -1:
                                yield (a,x,y,p,q,r,u,v,s)


def fold(matrix):
    return [[row[0]+row[1],row[2],row[3]] for row in (matrix[0],matrix[2],matrix[3])]


def data_for_mask(mask):
    selected = {edge for n,edge in enumerate(EDGE_TYPES) if mask & (1<<n)}
    generators = [[ARROWS[i][j] if (0 if i<2 else i,0 if j<2 else j) in selected else 0
                   for j in range(4)] for i in range(4)]
    live = [[any(generators[i][k] and generators[k][j] for k in range(4))
             for j in range(4)] for i in range(4)]
    ranks = [[0 for _ in range(4)] for _ in range(4)]
    for support, multiplicity in ROW_TYPES.items():
        i,j = support[0][0],support[0][-1]
        if any(generators[i][k] and generators[k][j] for _,k,_ in support):
            ranks[i][j] += multiplicity
    return fold(generators),live,ranks


def cross(left,right):
    return [left[1]*right[2]-left[2]*right[1],
            left[2]*right[0]-left[0]*right[2],
            left[0]*right[1]-left[1]*right[0]]


def witness(generators,relations):
    for n,m in TEST_VALUES:
        matrix = [[int(i==j)*m*m-n*m*generators[i][j]+n*n*relations[i][j]
                   for j in range(3)] for i in range(3)]
        for x,y in combinations(matrix+[[-1,0,0],[0,-1,0],[0,0,-1]],2):
            w = cross(x,y)
            if max(w)<=0:
                w = [-s for s in w]
            if min(w)<0 or not any(w):
                continue
            if all(sum(a*b for a,b in zip(row,w))<=0 for row in matrix):
                return n,m,w


def find_witness(profile,masks):
    a,x,y,p,q,r,u,v,s = profile
    extra = [[a,a+3,u,p],[a+3,a,u,p],[q,q,x,s],[v,v,r,y]]
    for mask,(generators,live,ranks) in masks.items():
        relations = fold([[ranks[i][j]+int(live[i][j])*extra[i][j]
                           for j in range(4)] for i in range(4)])
        proof = witness(generators,relations)
        if proof:
            return [mask,*proof]


if __name__ == "__main__":
    assert sum(ROW_TYPES.values()) == 22
    masks = {m:data_for_mask(m) for m in range(63,0,-1)}
    rows = {}
    for cost in range(24,40):
        entries = []
        for profile in signed_profiles(cost):
            proof = find_witness(profile,masks)
            assert proof is not None, profile
            entries.append([profile,proof])
        rows[cost] = entries
    assert sum(map(len,rows.values())) == 452
    print(json.dumps({"base_dimension":93,"required_dimension_at_least":133,
                      "counts":{cost:len(entries) for cost,entries in rows.items()},
                      "witnesses":rows},separators=(",",":")))
