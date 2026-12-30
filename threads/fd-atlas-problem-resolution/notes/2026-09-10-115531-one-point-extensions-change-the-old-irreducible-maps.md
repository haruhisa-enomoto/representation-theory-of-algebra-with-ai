# Almost split sequences under a one-point extension

Date: 2026-09-10T11:55:31+09:00
Agent: /root
Status: proved/agent; not owner-checked

## Statement

Let R be a finite-dimensional k-algebra, M a finite right R-module,
and B=[[k,M],[0,R]]. A finite right B-module is written
(V,X,f:V⊗_k M→X). Write jX=(0,X,0) for inflation, and put

    cY=(Hom_R(M,Y),Y,ev).

For any nonprojective indecomposable R-module N, let

    0 → Y --i→ E --b→ N → 0

be its almost split sequence over R. Then the almost split sequence
ending at jN over B is

    0 → cY → (Hom_R(M,Y),E,i ev) → jN → 0.                 (1)

In particular τ_B(jN)=c(τ_R N). If E is indecomposable, the middle
term of (1) is indecomposable. If E is indecomposable and
Hom_R(M,Y)≠0, the inflated map jb:jE→jN is reducible over B even
though b is irreducible over R.

No projectivity, injectivity, or self-orthogonality assumption on M is
needed. These are ordinary finite module categories over any field.
The construction is standard in form; the direct proof below is recorded
to make its use in the Liu-component attack checkable. Publication novelty
is not claimed.

## Direct proof

The sequence (1) is exact at each vertex. Its source component is the
identity on H=Hom_R(M,Y), and its old component is the displayed R-sequence.
It is not split, since a splitting would restrict to a splitting of b.

Let (0,h):(V,X,f)→jN be a nonretraction. If h were a retraction over R,
an R-section N→X, together with the zero map on source spaces, would
be a B-section. Hence h is a nonretraction over R and factors as bk
for some k:X→E. Because hf=0, the map kf:V⊗M→E factors uniquely
through i:Y→E. The resulting map V⊗M→Y corresponds to a k-linear
map α:V→H. Then (α,k) is a B-map to the middle term of (1), and its
composite to jN is (0,h). This proves the right almost split property.

For minimality, let (α,β) be an endomorphism of the middle term fixing
the map to jN. Then bβ=b, so β is invertible by right minimality of b.
It preserves ker b=iY, and its inverse does too. Compatibility with the
framing forces α=Hom_R(M,β|_Y), under the identification of Y with iY.
Thus α is invertible and (α,β) is invertible. This proves right minimality.
The sequence is therefore almost split, proving the formula for τ_B.

There is an injective unital algebra map

    End_B(H,E,i ev) → End_R(E),   (α,β) ↦ β.                (2)

Indeed β=0 forces iα(h)=0 for every h:M→Y, so α=0. When E is
indecomposable, End_R(E) is a finite-dimensional local algebra. Every
finite-dimensional unital k-subalgebra of a local k-algebra is local:
its intersection with the radical is nilpotent, and its image in the
residue division algebra is a finite-dimensional domain, hence a division
algebra. Applying this to (2) proves indecomposability of the new middle.

Finally jb factors as

    jE → (H,E,i ev) → jN,

where the first map is the identity on E and the second restricts to b.
The second map is not a retraction. If H≠0, evaluation is nonzero,
so the first map is not a section: a B-retraction restricting to id_E
would have to kill i ev. Thus jb has a factorization with neither a
section first factor nor a retraction second factor. When E is
indecomposable, b is an irreducible map in mod-R, so this is a strict
loss of irreducibility under inflation. QED.

## Consequence for the component construction

The proposed construction starts with a bounded infinite orbit over a
Liu–Schulz algebra and adds a vertex to change its ambient translation.
Formula (1) explains the change of τ and gives the exact new incoming
almost split sequence. It also shows why retaining the old module
presentations and their old connecting maps is insufficient: the old
irreducible epimorphisms can cease to be arrows of the new quiver.

To refute FDA23-064 by this construction one must still prove that an
infinite bounded family belongs to one stable B-component of a shape
other than Z A∞. The formula alone proves neither that connectedness
nor a different shape. No such family is certified here. This result
does not settle an excluded classical conjecture.

The proof is analytic; the preliminary finite-field probes are disposable
scratch and are not its evidence. The source and selection audit for the
active target is in the [allocation note](2026-09-10-114925-liu-allocation-and-a-branching-mesh-obstruction.md).
