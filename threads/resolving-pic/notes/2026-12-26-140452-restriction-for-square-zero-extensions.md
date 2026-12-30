# Finite restriction over a split square-zero extension and the two degreewise periodic classes

Date: 2026-12-26T14:04:52+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

Let (C,V) be a complete hereditary cotorsion pair of finite left
modules over an Artin algebra A. For an A-bimodule I with S=A⋉I
also Artin, write U:mod S→mod A for restriction along the section.
Assume

    Tor₁ᴬ(I,C)=0.

Write λ_X:X→V_X for a minimal special V-preenvelope and H_X for
its cokernel, an object of C. Iterate on isomorphism classes by

    X₀=X,       X_{j+1}=I⊗_A H_{X_j}.                           (1)

## A criterion with simple starting modules

**Theorem.** The following are equivalent.

1. Starting from each simple A-module, (1) eventually reaches zero.
2. There is a uniform step at which (1) reaches zero from every X.
3. The class W={Y: UY belongs to V} is covariantly finite in mod S.
4. W is the right class of a complete hereditary pair over S.

In this case the left class L satisfies

    L={M : M/IM belongs to C, Tor₁ˢ(A,M)=0},
    K₀(L) ≅ K₀(C)

by reduction and induction. In particular the discrepancy is unchanged.
The necessity is pointwise. If the inflated X has a left W-approximation
X→N, then

    length_A UN ≥ ∑_{j≥0} length_A V_{X_j}.                    (2)

Thus one infinite sequence forbids even an individual approximation.

This includes the split square-zero case of the
[nilpotent lifting theorem](2026-12-12-075846-lifting-over-nilpotent-ideals.md),
where I⊗_A C lies in V and at most two steps suffice. Here the right
class is prescribed by restriction. Other pairs over S are not excluded.

### Uniformity and the finite construction

For a short exact sequence X'→X→X'' the
[special approximation horseshoe](2026-12-26-110518-simple-approximations-and-deleting-core-simples.md)
gives a special preenvelope of X with cokernel an extension of H_{X''}
by H_{X'}. The minimal cokernel H_X splits off this extension. Tensoring
the extension with I preserves exactness by the Tor hypothesis.
The operation in (1) respects finite direct sums, by minimality of
direct sums of minimal approximations. Thus by induction on m the
class of objects reaching zero by step m is closed under extensions
and summands. At m=0 this is clear, and for the step use the preceding
description of the first iterate. This proves 1⇒2 by a composition
series and the finite list of simple types.

Write F=S⊗_A−. Since C is resolving, all positive Tor groups from I
to members of C vanish by dimension shifting. Inducing a projective
resolution gives

    Extⁿ_S(FC₀,Y) ≅ Extⁿ_A(C₀,UY)       (C₀ in C, n≥0).

Thus W is coresolving and W=(FC)^⊥₁. Put L={}^⊥₁ W, which is
resolving and contains FC.

For a finite S-module Y₀ put X₀=UY₀ in (1), and abbreviate V_{X_j}
and H_{X_j} by V_j and H_j. Starting with Y₀, at each stage we have
an A-extension

    0 → V' → UY_j → X_j → 0

with V' in V, initially zero. Lift it to an extension of V_j by V'
along λ_{X_j}, using Ext²_A(H_j,V')=0. Pullback gives a special
preenvelope

    0 → UY_j → V'' → H_j → 0

with V'' in V. Induce and push out along multiplication FUY_j→Y_j.
Induction is exact on the sequence by Tor vanishing. We obtain

    0 → Y_j → Y_{j+1} → F H_j → 0,
    0 → V'' → UY_{j+1} → I⊗_A H_j → 0.

For the second sequence restrict the pushout to A. The identity on
the UY_j summand of FUY_j identifies that summand with the whole
copy of UY_j being pushed out. The remaining relations identify
I⊗_A UY_j inside I⊗_A V'' with its action image in V''. Since the
map I⊗_A UY_j→I⊗_A V'' is injective, the claimed sequence follows.

Termination gives a special W-preenvelope with cokernel filtered by
objects F H_j. The usual pushout from a projective presentation, using
this preenvelope on its kernel, provides a special L-precover. This
proves completeness and identifies L with the summand closure of objects
filtered by FC since the S-projectives belong to add FC. Thus 2⇒4⇒3.

### Why an approximation must accommodate the whole sequence

Fix X and abbreviate λ_{X_j} by λ_j, with V_j and H_j as above.
Set q_j:I⊗_A V_j→X_{j+1} equal to the epimorphism induced by V_j→H_j.
For each m make

    Y=V₀⊕⋯⊕V_m

an S-module by the actions I⊗_A V_j→V_{j+1} given by λ_{j+1}q_j
for j<m, and zero on I⊗_A V_m. Two successive actions vanish because
q_j kills I⊗λ_j. Thus Y belongs to W and the map X→Y given by λ₀
into the first summand is S-linear, with X inflated.

Let f:X→N be a left W-approximation and factor this map as gf.
Write g_j:UN→V_j for the components, and u:I⊗_A UN→UN for the
action on N. We prove that g is onto, in fact split over A.
Choose h₀:V₀→UN with h₀λ₀=f, using UN in V. Then g₀h₀ fixes λ₀,
so is an automorphism. Adjust h₀ on the right by its inverse. We have

    g₀h₀=1,          u(I⊗h₀λ₀)=0.

Suppose maps h_i:V_i→UN have been chosen up to j<m with

    g_i h_i=1,     g_r h_i=0 for r<i,     u(I⊗h_iλ_i)=0.

The last condition allows u(I⊗h_j) to factor through q_j as
f_{j+1}q_j. Moreover u(I⊗f_{j+1})=0 by square-zero multiplication
and surjectivity of I⊗q_j. S-linearity of g now gives

    g_r f_{j+1}=0 for r≤j,       g_{j+1} f_{j+1}=λ_{j+1}.

Indeed one checks these identities after precomposing with q_j,
using the displayed equations for the h_i. Extend f_{j+1} along
λ_{j+1} to a map h:V_{j+1}→UN. Subtract successively h_r g_r h
from the current h for r=0,…,j. These operations clear g_r h
without altering hλ_{j+1}=f_{j+1} or the earlier zero rows.
Now g_{j+1}h fixes λ_{j+1}, so it is invertible. Adjusting on the
right by its inverse gives h_{j+1} as required.

Thus the matrix of g composed with the column family h₀,…,h_m
is triangular with identity diagonal. It is invertible. As m is
arbitrary this proves (2), hence 3⇒1.

## The exact Grothendieck group

Assume the equivalent conditions. For M put X=M/IM. From the
short exact sequence I→S→A the Tor condition of the theorem is
equivalent to injectivity of I⊗_A X→M. Call such an M a lift of X
in this proof. A lift with X in C amounts precisely to an A-extension

    0 → I⊗_A X → UM → X → 0,

with the I-action induced by projection onto X followed by the given
inclusion of I⊗_A X. Every such extension has that action, and all
extension isomorphisms preserving the ends respect it.

The class of such lifts is closed under extensions and summands by the
Tor sequence and contains FC. Thus L consists of lifts, and reduction
on L is exact. Conversely every lift M of X in C belongs to L and

    [M]=[FX] in K₀(L).                                        (3)

To prove this, start from I⊗_A X in (1). Put D=H_{I⊗X} and induct on
the number of steps remaining. The sequence starting from I⊗D is the
tail. Write β for the special preenvelope extension of D by I⊗X.
Its middle term belongs to V. Thus the extension class ξ of M satisfies
ξ=α*β, the pullback along some map α:X→D, by Ext¹_A(X,V)=0.

Take the lift E of X⊕D whose extension matrix has rows for I⊗X,
I⊗D and columns for X,D given by

    [ ξ   β ]
    [ 0   0 ].

Then 0→M→E→FD→0 is exact. Indeed for any such upper triangular
extension matrix the inverse image of X in E is the direct sum,
over A, of the first diagonal extension and I⊗D because the lower
left block vanishes. Its copy of the first diagonal extension is an
S-submodule by the action formula. The quotient by it realizes the
second diagonal extension, as is seen by restricting to D and
killing I⊗X.

Change coordinates by the automorphism of X⊕D sending (x,d) to
(x,d−αx), using pullback on the columns and pushout by its tensor
inverse on the rows. This reexpresses the same S-module E with
extension matrix

    [ 0   β ]
    [ 0   (I⊗α)_*β ].

Now 0→FX→E→M'→0 is exact, with M' a lift of D. Induction gives
M' in L with [M']=[FD]. Hence E belongs to L by extension closure.
The first sequence shows M belongs to L by kernel closure and proves
(3). If I⊗X=0 the assertion is immediate.

Induction and reduction are thus inverse on exact Grothendieck
groups. Both algebras have the same simple count since I is nilpotent,
so the [exact rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md)
gives equality of the discrepancies.

## Two consequences

For algebras over a field take I=⊕ₐ X_a⊗ₖ Z_a with left X_a and
right Z_a satisfying Tor₁ᴬ(Z_a,C)=0. Draw a directed edge a→b when
Z_b⊗_A H_{X_a}≠0. The criterion is precisely acyclicity of this finite
graph. Indeed after one step the iteration uses sums of the X_a,
and one further step follows the outgoing edges with their positive
multiplicities. A cycle gives an infinite iteration starting at any
X_a on the cycle.

For two-periodic A-complexes, use A×A as the base algebra, the
componentwise pair, and the bimodule swapping the two components
by tensor product. The split square-zero extension is the two-periodic
complex algebra. Its class W is the complexes with both terms in V.
The iteration alternates the two components, using a minimal special
preenvelope cokernel each time. On C this is a minimal cosyzygy
in its exact structure. Hence W is a complete hereditary right class
if and only if C has finite exact global dimension. Indeed uniform
termination bounds the injective dimensions in C, and conversely
after the first step both modules belong to C. Even just objectwise
finite injective dimensions in C suffice by testing the two copies
of the finitely many simples. The corresponding left class consists
of acyclic complexes with cycles in C, by the multiplication
injection above. Dually the complexes with both terms in C form
a complete hereditary left class if and only if V has finite exact
global dimension.

## Canonical implications

This sharpens the [two endpoint obstructions](2026-10-21-053644-finite-right-class-density-and-periodic-telescope.md)
for the prescribed degreewise classes in finite modules, without
asserting the same for a different right or left class inside the
periodic interval. The existence of a general intermediate lift
with contractible core remains open.
