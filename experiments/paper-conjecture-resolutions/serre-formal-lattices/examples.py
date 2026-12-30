from lattice_sf import *
from lattice_sf import _bits
if __name__ != "__main__":
    pass
from lattice_sf import _bits
def poset_from_cover(n, covers):
    up=[1<<i for i in range(n)]
    changed=True
    for a,b in covers: up[a]|=1<<b
    while changed:
        changed=False
        for i in range(n):
            for j in _bits(up[i]):
                if up[i]|up[j]!=up[i]: up[i]|=up[j]; changed=True
    return tuple(up)
# Marczinzik example: 1 bottom; covers 1<2,1<4,1<3,2<7,4<7,4<5,3<5,7<8,5<6,8<9,6<9 (labels 1..9 -> 0..8)
if __name__=='__main__':
    cov=[(1,2),(1,4),(1,3),(2,7),(4,7),(4,5),(3,5),(7,8),(5,6),(8,9),(6,9)]
    M=poset_from_cover(9,[(a-1,b-1) for a,b in cov])
    print("Marczinzik 9:",comb_serre_formal(M))
    chain=poset_from_cover(4,[(0,1),(1,2),(2,3)]); print("chain4:",comb_serre_formal(chain))
    B2=poset_from_cover(4,[(0,1),(0,2),(1,3),(2,3)]); print("B2:",comb_serre_formal(B2))
    B3=poset_from_cover(8,[(0,1),(0,2),(0,4),(1,3),(1,5),(2,3),(2,6),(4,5),(4,6),(3,7),(5,7),(6,7)]); print("B3:",comb_serre_formal(B3))
    M3=poset_from_cover(5,[(0,1),(0,2),(0,3),(1,4),(2,4),(3,4)]); print("M3:",comb_serre_formal(M3))
    N5=poset_from_cover(5,[(0,1),(0,2),(1,3),(2,4),(3,4)]); print("N5:",comb_serre_formal(N5))
    # Tamari A3 (14 elements) via bracketings: build as lattice of triangulations? use known Hasse: use weak order? skip
