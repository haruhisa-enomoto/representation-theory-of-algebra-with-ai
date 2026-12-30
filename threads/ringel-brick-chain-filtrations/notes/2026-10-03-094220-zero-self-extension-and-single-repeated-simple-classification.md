# Zero self-extension and the single-repeated-simple classification

Date: 2026-10-03T09:42:20+09:00
Agent: Codex (GPT-6)

Status: proved/agent, constructing-agent verification and proof development.
Not independently audited, owner-checked, or novelty-certified.
This extends the same restricted family; it does not characterize general M.
No computation, enumeration, new literature-priority claim, or completion.

## 1. Scope and answer

Let A be a split basic finite-dimensional algebra over any field k with
rad(A)^2=0. Let R=rad M and T=top M be composition-multiplicity-free
semisimple modules, sharing exactly one simple type S.
Write xi_{j,i} in Ext^1_A(T_i,R_j) for the components of the defining
extension 0->R->M->T->0. The self component xi_{S,S} may now be zero.

Then Sol(M), ordered by actual inclusion, is a lattice exactly when

    xi_{j,S}=0 for all R_j != S,
    OR
    xi_{S,i}=0 for all T_i != S.                         (1)

The first condition makes join ordinary submodule sum.
The second makes meet ordinary intersection.

The order type of Sol(M) depends only on the nonzero pattern of the
off-diagonal extension components. It is independent of their nonzero
scalar/vector values and, within the stated family, independent of whether
xi_{S,S} vanishes. Top and radical are held fixed in this comparison.

The mechanism is the canonical top-to-radical nilpotent endomorphism.
It replaces the earlier unnecessary nonzero-self-extension restriction
for the SOLID submodules, but not for the full submodule parametrization.

## 2. Why the previous full-submodule parametrization was valid

A has a presentation kQ/(all paths of length two). In the representation M,
every vertex other than S has dimension at most one; the S vertex has
basis u,v, with k u the radical copy and v a lift of the top copy.
Arrow matrices are exactly the components of the defining extension.

If xi_{S,S} != 0, at least one loop at S sends v to a nonzero multiple
of u and sends u to zero. A one-dimensional invariant subspace for this
rank-one nilpotent must equal k u: otherwise its nonzero image would
force k u into a different one-dimensional subspace. Thus the only
possibilities at S are 0,k u,k u+k v.

There are no choices at the other vertices. If both the radical and top S
belong to a submodule, its S space is the WHOLE two-dimensional space;
changing the lift v by a multiple of u makes no new subspace.

Consequently every actual submodule is uniquely a pair (B,H), where B
is its set of radical types and H its set of top-image types, with

    N(i) subset B for i in H,
    N(i)={j:xi_{j,i} != 0}.

The loop supplies S in N(S), so top S cannot be chosen without radical S.
These conditions are also sufficient for arrow stability. This proves
the COMPLETE parametrization in the nonzero-self-extension case and
shows explicitly why no diagonal or lift subspaces were missing.

## 3. What changes when the self component is zero

Now all loops at S act as zero. In addition to 0,k u,k u+k v, a submodule
may have a transverse line k(v+lambda u), lambda in k, at S.
Such a line is possible precisely with the following other coordinates:

- all radical types in N(S) are included, while radical S is not;
- no included top type sends a nonzero component into radical S;
- the other arrow-stability conditions N(H) subset B hold.

These are the only extra choices: every line different from k u has this
unique expression after fixing v. Thus this also describes the missing
actual submodules in the zero-self-extension case.

However NONE of these transverse-line submodules is solid. Choose nonzero
identifications of the two S copies and form the A-endomorphism

    n: M -> T -> S -> R -> M.

It has n(v)=u, n(u)=0, and all other vertex components zero.
It exists regardless of xi_{S,S}, since it is a composite of module maps.
Also n^2=0 because R maps to zero in T.

Every solid submodule is stable under every endomorphism: the composite
U->M->M/U must vanish. For a transverse line, n sends v+lambda u
to u outside that line. Equivalently this composite is an explicit
nonzero map U->M/U. Thus all solid submodules still have only the three
coordinate possibilities 0,k u,k u+k v at S.

This argument uses the standard endomorphism-invariance of torsion parts,
already stated in Pavon, arXiv:2312.04384v1, source/torsion-simple.tex
562--585. The new use here is its particular top-to-radical endomorphism,
not a claim that invariance itself is new.

## 4. Uniform parametrization and the Hom lemma

In both cases it is enough to test coordinate pairs (B,H) satisfying

    N(i) subset B for every i in H,
    S in H implies S in B.                             (2)

These parametrize all n-invariant submodules; every solid is among them.
For a coordinate pair set

    O+ = {S} union N(S),
    I+ = {S} union {i:xi_{S,i} != 0}.

The extra occurrence of S is forced by n-invariance in (2), not by a
new assumption on the defining extension. The exact formula is

    dim_k Hom(U,M/U)=1
       iff O+ subset B and H intersect I+ is empty,      (3)

and it is zero otherwise.

Proof. Except at S, at least one of the source/target vertex spaces is
zero because the corresponding simple occurs only once in M.
At S a nonzero component requires radical S in U and top S outside U.
It is then a scalar map k u -> k v in the quotient.

An included top i with xi_{S,i} != 0 forces the scalar to vanish by
commutativity with an incoming arrow. A remaining radical j with
xi_{j,S} != 0 forces it to vanish by commutativity with an outgoing arrow.
If neither obstruction occurs, every scalar satisfies all equations.
Loops act as zero on both these one-dimensional source/target spaces,
whether or not they acted nontrivially on M. This proves (3).
It also shows that no actual values or ratios of nonzero components enter.

The coordinate pairs (2), ordered by componentwise inclusion, form a
distributive lattice: they are ideals of the height-two incidence poset
with the additional relation radical S < top S. The entire Sub(M) need
not be this lattice when xi_{S,S}=0.

## 5. Proof of the exact criterion

If |O+|=1, a sum of two solids cannot satisfy the forbidden condition (3).
Indeed if the sum contains radical S, one operand does; that solid operand
must contain a top from I+, so the sum does too. Thus solids are sum-closed
and their finite bounded poset is a lattice.

If |I+|=1, the dual argument makes solids intersection-closed:
an intersection containing all O+ would force each solid operand to contain
the sole top S, hence force their intersection to contain it.
Again the finite bounded poset is a lattice.

If both cardinalities exceed one, let K be the radical submodule on O+,
U its S summand, and V its complementary radical summands. U,V are solid
by (3), while K=U+V is not. Pick i in I+ minus {S}. There are solid
upper bounds with coordinates

    L=(O+, {S}),
    W=(O+ union N(i), {i}).

Their intersection is K. Hence U,V have no join and L,W have no meet.
This proves lattice existence iff |O+|=1 or |I+|=1, which is (1).

In the zero-self-extension case, R really being rad M forces some
OTHER top type to map nontrivially into radical S. Thus |I+|>1.
Condition (1) then reduces to N(S) being empty, equivalently the top-S
extension summand splits, equivalently M has a simple direct summand
whose image in top M is its S summand.
This equivalence refers to the stated unique S in top, not to the mere
presence of an S submodule (which always exists in R).

## 6. A parameter family separating Sub(M) from Sol(M)

Fix the radical-square-zero algebra with arrows

    x:1->1, a:1->2, b:3->1, c:3->2.

For t in k let M_t have spaces (k u+k v, k w, k z), with

    x(v)=t u, x(u)=0,
    a(v)=w, a(u)=0, b(z)=u, c(z)=w.

For every t, its radical is k u+k w and its top has types S1,S3.
It satisfies the SAME single-repeated-simple hypotheses.

If t != 0, its seven actual submodules are

    0, k u, k w, k u+k w,
    k u+k v+k w, k u+k w+k z, M_t.

If t=0, there are additionally exactly the affine-line family

    (k(v+lambda u), k w, 0),  lambda in k.

Every extra submodule is nonsolid by n(v)=u.
For every t, the coordinate submodule k u+k w is also nonsolid.
The other six coordinate submodules are solid, by (3).
Thus Sol(M_t) is CONSTANT while the submodule set gains an affine
family at t=0 (over a finite field, exactly |k| additional actual submodules).

The modules remain indecomposable: b,a,c force an endomorphism to have
the same scalar on u,v,w,z, with only the additional component v->u.
Therefore End(M_t)=k[epsilon]/(epsilon^2) for all t.
The same equations for an isomorphism M_t->M_s force t=s; hence this is
also a family of pairwise nonisomorphic indecomposable modules.
These extra observations follow directly from the displayed matrices,
not from a census or a new classification claim.

A positive zero-self-extension example is S1 direct-sum P3 for the
one-arrow quiver 3->1: N(S1) is empty and Sol is B2.
The old linear-A3 no-join example [1,2] direct-sum [2,3] has zero
self component at S2, but both off-diagonal directions are nonzero,
so it falls on the negative side of (1).

## 7. Evidence, source comparison and limits

The original nonzero-self-extension proof is retained in
[the earlier scoped note](2026-10-03-093640-single-repeated-simple-lattice-criterion-and-review-scope.md).
Its full-Sub(M) parametrization was valid under its stated hypothesis.
The present proof removes that hypothesis for Sol(M), without claiming
that the full submodule set remains coordinate.

Pavon's fixed-object torsion parts, endomorphism invariance, and interval
partition remain known inputs; Enomoto supplies the general finiteness
context. No exact predecessor for this particular restricted criterion
has been certified, and none is claimed absent. The earlier bounded
independent review does NOT cover this proof or its parameter family.

This is a classification only for split basic radical-square-zero A with
composition-multiplicity-free top and radical and exactly one common
simple type. Several common simples or higher multiplicities are not
addressed. No claim concerning preservation of lattice operations by
evaluation follows just from this intrinsic criterion.

## Canonical implications

Strengthen Claim 35 in place to allow zero self component, preserving
the earlier valid scope as a special case. Record the full-submodule
versus solid-submodule distinction and off-diagonal support dependence.
