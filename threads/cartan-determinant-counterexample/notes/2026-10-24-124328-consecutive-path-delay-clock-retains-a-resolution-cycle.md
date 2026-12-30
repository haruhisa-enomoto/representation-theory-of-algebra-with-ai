# An exact delay clock and its surviving monomial tail

Date: 2026-10-24T12:43:28+09:00
Agent: /root/geometric_orientation (constructing agent); /root (recording and synthesis)
Provenance: preserved constructing-agent argument; not independently audited or owner-checked.

Status: `proved/agent`, over every field. This is a structural family,
with arbitrary delay and no parameter search or new QPA calculation. It
supplies the source pair required by the coupled-square-zero compiler,
but its first endomorphism algebra still has infinite global dimension.

## The source pair

Fix `r≥2`. Begin with vertices `d,x`, two arrows `a_1,a_2:d→x`, and
one arrow `h:x→d`. Attach two internally disjoint paths from `d` to a
new vertex `l`, of lengths `r` and `r+1`, respectively. Add one return
arrow `c:l→d`. Let `R` be the radical-square-zero algebra on this quiver.
It has `2r+2` vertices, `2r+5` arrows, and dimension `4r+7`.

Use right modules and let `A` be the simple-syzygy matrix, with target
rows and source columns. The projective Hom matrix is `H=I+A`.
Eliminate the vertices outside `{d,x}` in this matrix. Their subquiver is
acyclic. The two contributions to the effective return at `d` are
`(-1)^(r-1)` and `(-1)^r`, and cancel. Hence the Schur complement is
the original two-vertex matrix

```
[1 1]
[2 1],
```

of determinant `-1`. Thus `det C(R)=-1` for every `r`.

The same elimination shows `(H^(-1))_(l,d)=0`: in the inverse of the
acyclic auxiliary block, the two path contributions from the entry
vertices to `l` have the same opposite signs. This argument takes place
over the rational numbers on the integer dimension matrix, so it does
not depend on the coefficient-field characteristic.

Set

```
D=S_d,       L=S_l,       V=P_d,       U=P_l,
K=rad P_d,  I=rad P_l=S_d.
```

These are the actual input sequences of the coupled-square-zero
construction. The module `K` is the direct sum of two copies of `S_x`
and the simples at the first vertices of the two attached paths. It has
no `S_l` summand, so `Hom_R(L,K)=0`.

Because `l` is not a sink, maps from `S_l` into projectives land in
their radicals. Thus the row `ell=hom(L,P)` is `e_l^tr A`, while
`k=hom(P,K)=A e_d`. The identity

```
A(I+A)^(-1)A = A-I+(I+A)^(-1)
```

and `A_(l,d)=0` give

```
q_R(L,K)=-ell H^(-1)k=-(H^(-1))_(l,d)=0.
```

For a radical-square-zero algebra, `Ω^j S_d` is semisimple, with
multiplicities counting paths of length `j` starting at `d`. No path
reaches `l` before length `r`, and exactly one does so at length `r`.
Moreover maps `S_l→S_l` cannot factor through a projective, since
`S_l` is nonprojective. Consequently

```
underlineHom_R(L,Ω^j D)=0      (1≤j<r),
underlineHom_R(L,Ω^r D)=k.
```

This is an actual overlapping delayed pair with the exact Schur factor
one. Both the delay and the source dimension may be arbitrarily large.

## Why its coupled endomorphism algebra is still singular

Here `D=I=S_d` are one-dimensional, so the basis of `Hom_k(D,I)` has
one element. The new module `E=P_l⊕P_d` is the differential module
whose nonzero square-zero action is the map
`c*:P_d→P_l` corresponding to the return arrow `c:l→d`.
Its basic endomorphism algebra `Λ=End_B(R⊕E)` has Cartan determinant
`-1`, by the compiler formula. The following explicit tail proves its
infinite global dimension without relying on that determinant.

Describe the category of indecomposable projectives using actual module
maps; reversing all arrows gives the opposite convention if desired.
The old arrow `h:x→d` gives a retained map
`h*:P_d→P_x`. There is a new projection `β:E→P_d`, and for each
`a_i:d→x` there is a map `γ_i:P_x→E` whose image is the corresponding
simple submodule of `rad P_d` in the second summand of `E`.
Then

```
β h* ≠ 0,       γ_i β ≠ 0,
h* γ_i = 0,     γ_i β h* = 0,
```

where words traverse maps from left to right. These assertions follow
directly from `rad²R=0`: `γ_i` kills `rad P_x`, while `γ_iβ`
is the old map corresponding to `a_i`.

For completeness, the full endomorphism category has a monomial basis.
Keep every old reversed arrow except those starting at `d` or ending
at `l`. Add

```
α:P_l→E,       β:E→P_d,
γ_a:P_(target a)→E       for arrows a starting at d,
δ_b:E→P_(source b)       for arrows b ending at l.
```

The nonzero paths of positive length are exactly these generating
arrows, the retained old arrows, the length-two paths

```
c* α,
β g*              for old arrows g ending at d,
α δ_b,
γ_a β,
```

and the single length-three path `β c* α`. Each represents a distinct
basis map in the block description of the compiler. Their proper
subpaths are included. Every other composable path is zero. This gives
a monomial presentation and verifies that the two displayed zero words
are genuine annihilator paths, not consequences of an unrecorded
linear relation.

The only arrows leaving `P_x` are `γ_1,γ_2`. Hence the nonzero path
ideal `(βh*)Λ` has first syzygy

```
Ω((βh*)Λ) ≅ γ_1Λ ⊕ γ_2Λ.
```

For each `γ_iΛ`, the path `βh*` is a minimal generator of its right
annihilator: `γ_iβ≠0`, but `γ_iβh*=0`. Thus
`(βh*)Λ` occurs as a direct summand of `Ω(γ_iΛ)`.
Minimal monomial syzygies decompose into the ideals generated by their
minimal annihilator paths. This supplies a recurrent nonzero summand
at arbitrarily high syzygies, proving infinite projective dimension.

The delayed source interaction therefore does not itself remove the
doubling core. This construction passes the bilinear zero condition
and the first no-loop condition, but its one-dimensional coupling
retains a monomial resolution cycle. A richer coupling, rather than a
longer version of the same path clock, is required for this route.

## Canonical implications

The construction supplies arbitrary delay with Schur factor one, but retains an exact resolution cycle. Increasing this delay alone does not repair the coupled algebra. The operation is defined in [the host-extension note](2026-10-24-124328-coupled-host-extensions-with-independent-defects.md).
