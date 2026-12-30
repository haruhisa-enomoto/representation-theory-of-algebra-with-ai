# Simple loss through intermediate modules

Date: 2026-10-10T08:10:07+09:00
Agent: Codex /root
Status: proved/agent. Not independently audited or owner-checked.
Question: general-simple-mutation

## Purpose and literature boundary

Serves: a general mutation rule for the simple generators of extension- and
summand-closed subcategories of representation-finite module categories.
The proposed next step was to use approximations involving the added simple
and the old simple generators. Success would identify which old simples
cease to be simple without first reconstructing the whole enlarged category.
Failure should identify the missing information, rather than classify
another special family.

The local catalog and a focused literature search found the neighboring
simple-minded and HRS-tilting theories, including Broomhead–Coelho Simões–
Pauksztello–Woolf, *Simple tilts of length hearts and simple-minded mutation*,
arXiv:2401.02947v3. Its setting uses length hearts and orthogonal collections
in triangulated categories; it does not directly supply the desired rule
for arbitrary inherited exact subcategories of mod A. No novelty claim is
made for the elementary filtration argument below.

Here an intrinsic simple of C is a nonzero object S admitting no exact
sequence 0→U→S→V→0 with nonzero U,V in C. Every object has a finite
filtration by such simples, by induction on ambient module length.
A cover C⋖D means that no extension- and summand-closed category lies
strictly between C and D. An old simple is *lost* if it is simple in C but
not in D. Simples of D that already belong to C are simple in C as well.

## 1. A general one-sided survival test

Let A be any Artin algebra and let C⊆D be extension- and summand-closed
subcategories of finite-length modules. Write B for the simples common to
C and D, and T for the set of simples of D that are not in C. Suppose
S is simple in C and not simple in D.

If Hom(T,S)=0 for every T∈T, then there are T∈T and B∈B with

    Ext¹_A(T,B)≠0.                                      (1)

Dually, if Hom(S,T)=0 for every T∈T, then there are T∈T and B∈B with

    Ext¹_A(B,T)≠0.                                      (2)

Neither representation finiteness nor the cover assumption is needed.

**Proof.** Choose a D-simple filtration of S. It contains at least one
factor outside C: otherwise the filtration would give a proper exact
decomposition of S inside C. Let T be its first factor outside C, and
write Y⊂Z for the consecutive terms with Z/Y≅T. All factors of Y are
common simples, so Y∈C. The exact sequence

    0→Y→Z→T→0

cannot split, since a splitting would give a nonzero injection T→S.
Thus Ext¹(T,Y)≠0. If Ext¹(T,B) vanished for every simple factor B of Y,
the long exact sequences along that filtration would imply Ext¹(T,Y)=0.
This proves (1). Using the last new factor and the quotient of S above
it proves (2). This argument does not assume that arbitrary kernels or
quotients of objects of C belong to C. ∎

For a cover with exactly one new simple T, this gives an input-only
sufficient condition: if Hom(T,S)=0 and Ext¹(T,B)=0 for every old simple
B, then S survives. The dual condition also suffices. Checking all old
simples avoids having to know the surviving ones in advance. In particular,
a lost old simple orthogonal to T in both Hom directions requires
nonzero extensions in both directions between T and surviving old simples.
This is a necessary pattern, not a sufficient rule for mutation.

## 2. A cover with loss invisible to direct maps from the new simple

Take k algebraically closed of characteristic two and use right modules over

    A=kQ/(a²−bc, cb),
    Q: a is a loop at 1, b:1→2, c:2→1,

with traversal-order path multiplication. This standard representation-finite
symmetric algebra has twenty indecomposables. Its source and presentation
are recorded in the preceding [three-factor obstruction](2026-10-10-075903-binary-input-checks-miss-a-three-factor-obstruction.md).
The algebra is used only as a witness against a general mutation rule.

Let S₁,S₂ be its vertex simples and put T=S₂. Let R have dimension vector
(2,0), with basis r₁,r₀ at vertex 1 and a(r₁)=r₀, a(r₀)=0. Define

    C={M : Ext¹_A(R,M)=0},       D=mod A.

The long exact sequence for Ext¹(R,−) proves extension closure of C;
additive and summand closure are immediate. The certified full table gives

    ind C = {P₁,P₂,S₁,U,V,R,X},
    simp C = {P₂,S₁,U,V,X},
    simp D = {S₁,T}.

Here P_i are the ordinary indecomposable projectives. U and V have dimension
(2,1) with a(r₁)=r₀ and respectively

    U: b(r₀)=t, b(r₁)=0, c=0;
    V: b=0, c(t)=r₁.

X has bases x₀,x₁,x₂ at vertex 1 and t at vertex 2, with

    a: x₂↦x₁↦x₀↦0,       b(x₂)=t,       c(t)=x₀,

and all other b-images zero. In the preserved catalog the displayed
indecomposables have indices

    P₁=0, P₂=1, S₁=2, T=3, U=6, V=7, R=13, X=16.

The inclusion C⊂D is a cover. For each of the thirteen missing
indecomposables, the certificate supplies a chain of at most three actual
binary extensions and summand extractions forcing T. Since S₁ already
belongs to C, this forces every module. This proves the cover assertion,
rather than inferring it just from the number of added simples.

Although X is an old simple that is lost, both Hom(X,T) and Hom(T,X)
vanish. Indeed b:X₁→X₂ is surjective, so a morphism X→T is zero;
c:X₂→X₁ is injective, so a morphism T→X is zero.

The decomposition becomes available through a new intermediate module N:

    0→R→X→N→0,          0→T→N→S₁→0.                   (3)

Here N has dimension (1,1), with b the identity and a=c=0. The first
injection identifies R with span{x₀,x₁}; its quotient is N. Thus X has
a filtration R,T,S₁ after the enlargement. N is outside C and is not
simple in D. No exact cut of X can have T as either endpoint, because
either such cut would contradict the Hom vanishings.

Consequently an exact-update rule that looks only for cuts involving the
new intrinsic simple misses this loss. This does not show that all
morphism-based rules are impossible: maps and extensions through other
old generators and intermediate modules may encode (3).

For specificity, the complete list of indecomposable-endpoint cuts of X
in the table is (submodule,quotient)

    (15,2), (18,13), (13,14), (2,19).

Each cut has an endpoint outside C; none has endpoint T=3. Claim 26 makes
this a complete simplicity test for X. The positive test of section 1
also explains why the witness needs two-sided extensions: S₁ is the only
surviving old simple, and Ext¹(T,S₁) and Ext¹(S₁,T) both have dimension one.

## 3. Ordinary simple-generator approximations need not stay exact in C

This same category separates an ordinary approximation from an admissible
one in its inherited exact structure. The table also gives

    C={M : Ext¹_A(M,R)=0}.

Thus Ext¹(R,C)=Ext¹(C,R)=0. Write B=simp C. The explicit U,V above give

    0→T→U→R→0,          0→R→V→T→0.                   (4)

A right add B-approximation f:B₀→R means that B₀ is a finite sum of
objects in B and every map from such an object to R factors through f.
It is necessarily surjective, since the surjection U→R in (4) factors
through f. But its kernel cannot belong to C: if it did, the sequence
0→ker f→B₀→R→0 would split by Ext¹(R,C)=0. This would make R a direct
summand of B₀, contrary to R being indecomposable and absent from B.

Dually every left add B-approximation R→B₁ is injective, using R→V,
but its cokernel lies outside C, by Ext¹(C,R)=0 and the same summand
argument. Minimal approximations are included. They exist because B is
finite and the Hom spaces are finite-dimensional.

This refutes an unconditional requirement that kernels and cokernels of
simple-generator approximations remain in the category, even when the
simple family is already valid. It does not refute an approximation rule
that explicitly tests admissibility or uses other ambient modules.

## 4. Evidence scope and canonical implications

The [verification record](../../../results/extension-closed-subcategories/hom-invisible-simple-loss.md)
records exact postprocessing of the preserved complete standard D₂ table
over F₄. The algebraically closed characteristic-two conclusion uses the
earlier [AR defect-flat theorem and its full table certificate](../../../results/extension-closed-subcategories/ar-defect-flats.md):
every flat has one middle candidate, all 790 entries occur over F₄, and
all those flats occur over an infinite split realization of the same
marked graph. Hom and Ext dimensions are recovered from that graph.
This is not an extrapolation from agreement on a finite field. The
explicit displayed module maps work over every field, but this note does
not extend its cover classification beyond the cited transport scope.

Add the obstruction and the general survival test to the claim catalog.
Keep general-simple-mutation live. Its next step must handle intermediate
extensions and the distinction between ordinary and admissible maps.
The input-simple-families question should also retain this obstruction to
requiring ordinary approximation kernels and cokernels to stay inside.
