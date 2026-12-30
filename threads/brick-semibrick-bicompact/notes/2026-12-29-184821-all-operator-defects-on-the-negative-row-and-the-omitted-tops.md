# All right defects of the negative row and the simple tops of long labels

Date: 2026-12-29T18:48:21+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use the algebraically closed [negative-row setup](2026-12-29-175143-the-effect-of-one-rank-one-operator-on-the-negative-row.md).
Write A for the basic corner, D=End_L(eA)ᵒᵖ with L=eAe, and *
for vector-space duality. We use the cut (t,f) on A, the inverse
image by r of the one on B, and write h=f[1]∗t for the tilted heart.
Long labels X below are old labels transported to A, on either sign.
All assertions about their sizes can equivalently use dim rX.

## The action of all operators

For a long X use the canonical embedding into

    I(X)=Hom_L(eA,eX).

For every d∈D outside A the map

    X → I(X)/X,        x ↦ d x mod X                             (1)

has rank at least c dim X. The constant c>0 and length threshold
are independent of d. Consequently

    (D/A)* ∈ t,             Ext¹_A(P,A)* ∈ t

for every finite A-module P with eP=0.

Indeed let Q=D/A. It is supported away from e, hence in t.
Use the single fixed A-extension

    0 → A → D → Q → 0.

For the uniform estimate on one d consider the left subextension
by the cyclic submodule A d mod A of Q. To avoid varying
the source of the regular test, it suffices first to use a fixed
finite list of cyclic *test modules*. For a primitive component
d∈e_i D with d outside A, i≠e, take

    P_i=A e_i / A e A e_i.

The left A-map P_i→Q given by d mod A is defined since eQ=0.
Pull back the displayed extension along it. The resulting class
in Ext¹_A(P_i,A) remains nonzero after pushout by A→F′=b F b.
Indeed an extension of this last inclusion to the pullback would
give y∈F′, the value on the generator (e_i mod A e A e_i,d),
with

    p y=p d               for all p∈eA.

Thus eB y⊆eB by the row identification, so y∈A by the defining
stabilizer. Right multiplication on eA would give d=y,
a contradiction. As in the
[one-operator argument](2026-12-29-184821-relative-projectives-and-the-action-on-the-top-of-a-label.md), nonsplitting persists
after the Morita equivalence and restriction to B by the defect
test into F b. Likewise all B-maps rA→rX are A-linear in the
Morita convention, and splitting of a pushed-out extension with
kernel X can be tested over B. The
[regular test](2026-12-13-054512-testing-maps-by-the-regular-module-and-generating-all-late-modules-after-tilting.md)
on this finite list of endpoints therefore gives a uniform linear
lower bound on the rank of the boundary on Hom_A(A,X)=X.

That boundary has the same kernel as (1). Indeed x provides
a map A→X extending into I(X) across the pullback via the action
of D on x. Any two extensions into I(X) coincide since
Hom_A(P_i,I(X))=0 by adjunction. The exhibited extension lands
in X exactly when d x belongs to X. For arbitrary d pick i with
e_i d outside A and project (1) onto the i-part. This proves
the uniform bound.

For any fixed sufficiently long positive X, the maps

    Q → I(X)/X,          d mod A ↦ d x mod X

are jointly injective as x varies. More precisely for the assertion
on the right module Q, take any vector-space functional w on I(X)/X.
Then

    X → Q*,          x ↦ [ d mod A ↦ w(d x mod X) ]

is A-linear. The sum of these images is Q* by joint separation,
so Q*∈t. Finally Ext¹_A(P,A)=Hom_A(P,Q) as right A-modules.
Indeed D as a left A-module identifies with Hom_L(eA,eA) by
precomposition. It has Hom_A(P,D)=Ext¹_A(P,D)=0 when eP=0:
a short exact sequence with kernel D and quotient P splits by
extending the identity at e using adjunction. Thus Ext¹_A(P,A)
embeds on the right into a finite sum of copies of Q,
proving the second assertion.

## The vertices which occur in the top

For an ordinary positive simple S_i, exactly one of the following holds.

* It is simple in h. Then Hom_A(X,S_i)=Ext¹_A(S_i,X)=0 for
  sufficiently long labels X of either sign, and Ext¹_A(S_i,A)=0.
* It is not simple in h. Then each of Hom_A(X,S_i) and
  Ext¹_A(S_i,X) has dimension at least c_i dim X on both tails,
  with c_i>0.

To see this, suppose S_i has a proper nonzero subobject in h.
Cohomology gives a nonsplit sequence

    0 → N → W → S_i → 0,       N∈f nonzero, W∈t.

Indeed the subobject is ordinary positive. Any nonzero map to S_i
is surjective as an ordinary map, and the quotient in h is N[1].
No nonzero submodule of W is supported away from e. Any such
submodule misses N by the signs, and hence would split the sequence.
Thus all B-maps rX→rW respect the A-action, since their defects
would have image supported away from e in the A₀-module of W.
Here one needs the target test over B, which follows as well:
a B-submodule of rW supported away from e generates an A₀-submodule
still supported away from e since eA₀=eB. It follows that

    hom_A(X,W)=hom_B(rX,rW) ≥ c dim X

by [fixed tests](2026-12-29-135725-linear-growth-for-fixed-tests-in-the-tilted-heart.md).
These maps inject on composition to S_i since Hom_A(X,N)=0
by the sign or by the length and label property. Dually
Hom_A(N,X)=Hom_B(rN,rX) has the same kind of lower bound by the
defect test into X. These maps inject into Ext¹_A(S_i,X) since
Hom_A(W,X)=0 by the analogous sign and length test.

If S_i is simple in h, then Hom_A(X,S_i)=0 on the positive tail,
and Ext¹_A(S_i,X)=0 on the negative tail, by the strictly
positive additive θ-length in h, tending to zero on signed
labels. To transfer these vanishings to the other tails use a
fixed sufficiently late genuine stage S containing A₀.
Set S′=b S b, so that b remains full. The fixed tests apply to S′
since genuine stages admit the [transfer](2026-12-13-035704-the-minimum-rank-hypotheses-at-finite-stages-and-on-images-of-tilting-modules.md)
and have the same long labels. The opposite orientation in the
one-negative model interchanges the dual versions of the estimates.

In more detail, for any fixed finite A-module M,

    Hom_A(X,M) = Hom_{S′}(X,Hom_A(S′,M))

on the tails. If the coinduction has a nonzero torsion submodule
this has linear lower bounds on both tails, and otherwise it
vanishes on both tails by the length and sign tests. For any
fixed P∈t, if S′⊗_A P≠0 it belongs to t over S′ by adjunction
against all negative objects. The natural injection

    Ext¹_{S′}(S′⊗_A P,X) ↪ Ext¹_A(P,X)

then gives the linear lower bound on both tails. The injection
follows by testing an induced projective resolution in degrees
zero and minus one: cocycles vanishing also on first homology
form the left-hand group modulo boundaries. If S′⊗_A P=0
the induced differential at degree zero is split surjective,
so

    Ext¹_A(P,X) = Hom_{S′}(Tor₁^A(S′,P),X).

This likewise has linear lower bounds on both tails, or vanishes
on both, according as the Tor module has a nonzero negative
quotient or is positive. This proves the two remaining vanishings
for a simple S_i in h.

For such an S_i, if Ext¹_A(S_i,A)=Hom_A(S_i,Q) were nonzero,
a nonzero map S_i→Q would give d mod A, d∈e_i D, whose test (1)
factors through the boundary on Ext¹_A(S_i,X). Indeed the
pullback from P_i factors through S_i. This contradicts the
linear lower bound in (1), proving Ext¹_A(S_i,A)=0.

The argument used for transfer also proves a useful general
test. For **any** fixed M, Hom_A(X,M) either vanishes eventually
on both tails or has linear lower bounds on both. For
**any** fixed P∈t the same is true of Ext¹_A(P,X).

## Consequences for a single new operator

In particular for each new z∈e_i D e_j with Jz⊆J, zJ⊆J,
both simple tops i,j occur with multiplicity at least c dim X
in all long labels. Here i,j are positive. Indeed (1) factors
through the j-top if zJ⊆J, and Jz⊆J supplies a nonzero map
S_i→Q. The j=e case would contradict the missing e-top, since
X has only e in its socle and is a nonsimple brick.

For the simultaneous radical variation in the
[descent argument](2026-12-29-184821-relative-projectives-and-the-action-on-the-top-of-a-label.md), one thus has

    dim End_A(JX) ≥ c′ (dim X)²

for a fixed c′>0. Take any one of the rank-one operators
provided by the negative-row setup. Both the multiplicity
of S_i in the top and the codimension of the corresponding
subspace in the allowed i-space have linear lower bounds,
the second from (1). Their product is a summand in the dimension
formula for the endomorphisms. The same bound holds for the
endomorphism algebra of (A+kz)X in I(X) over A+kz.

## All the extra simple objects

In fact *all* simple objects of h are precisely the ordinary
S_i of the first alternative. Indeed a simple in degree zero
is a positive relative simple, by testing proper torsion
submodules. If its e-part is nonzero it has no nonzero submodule
supported away from e. Thus as in the proof for W, all B-maps
from long positive labels into it are A-linear and give nonzero
maps in h. This contradicts simplicity by the additive θ-length.
If its e-part is zero, positive relative simplicity forces
ordinary simplicity.

A shifted negative simple would come from an ordinary negative
relative simple N, by testing proper negative quotients. The
module rN is negative. A fixed nonzero map from it to a longer
negative label X exists by the fixed tests, and is A-linear by
the defect test into X. It is monic by relative simplicity
of N and has nonzero torsion cokernel by that of X.
Hence N[1] has a proper quotient in h. This excludes all
shifted simples, and the heart decomposition into the two
signs gives the assertion.

Consequently if n is the rank of B and m the number of
ordinary simples of A, then exactly m−n ordinary simple
vertices are absent from the tops of long labels besides e.
In particular **the common top support has n−1 vertices**.
Indeed the one-sided count in the
[rank closure argument](2026-12-29-184821-the-least-enlargement-of-rank-n-on-one-side.md) gives exactly m−n
simple objects in h. Apply it in the orientation where A₀/B
has the left sign, then pass to the basic corner. This uses
the fact that A₀/B is supported away from e. The same count
shows that the classes of the tail labels project
unimodularly onto the coordinates of e together with those
n−1 vertices. In detail, the omitted simple classes together
with the tail generate the whole composition lattice, and
the tail spans rank n integrally isomorphic by r to the
lattice of B. Quotient by the omitted coordinate vectors.
