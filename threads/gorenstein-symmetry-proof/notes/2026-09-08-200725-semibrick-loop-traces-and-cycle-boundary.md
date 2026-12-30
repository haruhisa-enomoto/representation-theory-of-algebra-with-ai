# Stable semibricks: loop traces, cycle support, and rigid summands

Date: 2026-09-08T20:07:25+09:00
Agent: codex /root/gsc_n2; degree, cone, example and primary-source arguments independently audited by /root
Status: proved/agent

This is a comparison with gorenstein-symmetry-proof claim 89. It extends
the division-endomorphism obstruction under explicit enhancement and
split-brick assumptions. It also gives a seven-dimensional hereditary
counterexample to replacing self-loops by arbitrary directed cycles.
There is no GSC resolution.

## 1. Setup and the first-Ext formula

Work over k=C. Let C be an algebraic, Hom-finite, idempotent-complete
triangulated category with a dg enhancement, and let S_1,...,S_t be
objects such that

    Hom_C(S_i,S_j) = k if i=j, and 0 otherwise,
    Hom_C(S_i,S_j[2]) = 0 for all i,j.                   (1)

The first condition means these objects are pairwise orthogonal split
bricks. Put E_ij=Hom_C(S_i,S_j[1]). Choose bases of the E_ij and let Q
be the quiver with dim E_ij arrows i->j. Write F for the finite
triangulated extension closure of the S_i, including zero.

Fix a finite S_i-filtration of X in F and let v_i be its number of
S_i-factors. Then there is a quiver representation x of Q on vector
spaces V_i=k^{v_i}, nilpotent with respect to the arrow ideal, such that

    Hom_C(X,X[1]) = Coker d_x,                           (2)

where

    d_x : direct-sum_i End_k(V_i)
          -> direct-sum_{i,j} E_ij tensor Hom_k(V_i,V_j),
    (f_i) |-> (x_a f_i - f_j x_a)_{a:i->j}.             (3)

The isomorphism uses the chosen enhanced model and filtration. Formula
(2) is the ordinary first-Ext deformation cokernel of the Ext quiver.
It does NOT identify End_C(X) with End_Q(x), nor claim an equivalence
between F and a hereditary abelian category.

### Proof, including the negative-Hom guard

Take the dg category on the enhanced representatives of the S_i and
choose a minimal strictly unital A-infinity model H. Its graded
morphism spaces are Hom_C(S_i,S_j[p]). This can be done respecting the
individual identity maps: choose a contraction of each morphism
complex retaining the identities, with contracting homotopy zero on
them, and transfer over the semisimple ring R=k^t. Thus every degree-zero
map in H is a scalar multiple of an individual strict identity.

A finite extension object is represented by an unshifted twisted object
whose underlying direct sum has multiplicities v_i, with a strictly
upper triangular twisting matrix delta of degree one. All its
Maurer--Cartan expressions have degree two and hence vanish by (1).
Choosing bases of the E_ij writes delta as the quiver matrices x_a.
The filtration makes all sufficiently long products of arrow matrices
zero.

The degree-zero part of the twisted endomorphism complex is
direct-sum_i End(V_i). In its differential every higher A-infinity
term contains one degree-zero matrix entry, hence a scalar identity;
strict unitality kills all terms except ordinary binary composition.
The differential is exactly (3), up to an irrelevant overall sign.
The degree-one part is the target of (3), and its differential has
target degree two, which is zero. Therefore its first cohomology is
exactly the cokernel in (2).

Negative Hom groups of the S_i are permitted. They can give boundaries
into degree zero, so End_C(X) need not equal the quiver endomorphism
algebra. They do not change degree-one cycles or the image of the
degree-zero differential, and therefore do not affect (2). This is
why the proof does not infer an ordinary semibrick theorem merely from
stable division endomorphisms.

Primary tools checked for this argument:

- Bernhard Keller, *Introduction to A-infinity algebras and modules*,
  arXiv:math/9910179v2, local
  `references/items/arxiv/math-9910179v2/source/ainf.tex`:
  minimal-model theorem at lines 725--752; strict-unit definition and
  transfer over a semisimple base at lines 899--939; twisted-object
  realization at lines 1965--1972; upper triangular degree-one
  twisting matrices and their equations at lines 1997--2023; morphism
  spaces and the twisted differential at lines 2025--2084.
- Bernhard Keller, *A-infinity algebras, modules and functor categories*,
  arXiv:math/0510508v3, local
  `references/items/arxiv/math-0510508v3/source/AinfProcICRA.tex`,
  lines 772--789: strict unitality and the strictly unital model
  proposition, citing Lefevre-Hasegawa. The model above uses the
  corresponding many-object construction, obtained by retaining the
  individual identities in the contraction.

The identities and degree calculation above are the application proved
here; no theorem equating general stable extension categories with
hereditary module categories is quoted.

## 2. A surviving trace for every occupied self-loop

Apply matrix trace to each diagonal loop block in the target of (3),
and set the off-diagonal blocks to zero. This gives a surjective map

    direct-sum_{i,j} E_ij tensor Hom(V_i,V_j)
       -> direct-sum_{i:v_i>0} E_ii.

Every loop component of d_x is a commutator and has trace zero.
Consequently (2) gives a surjection

    Hom_C(X,X[1]) -> direct-sum_{i:v_i>0} E_ii.          (4)

In particular,

    dim Hom_C(X,X[1]) >= sum_{i:v_i>0} dim E_ii.        (5)

Surjectivity of trace uses a matrix unit of trace one. No division by
v_i occurs. The construction depends on the chosen presentation of X,
which is sufficient for the nonvanishing statement.

Thus if every S_i has a nonzero first self-Ext, every nonzero object
of F has a nonzero first self-Ext. Conversely, if E_ii=0 for some i,
the generator S_i itself is a nonzero rigid object of F. Under (1),
therefore,

    F has no nonzero rigid objects
       iff every E_ii is nonzero.                     (6)

The enhancement and split-brick hypotheses remain part of this
statement. It is not asserted for arbitrary triangulated categories
or arbitrary division endomorphism rings.

## 3. Summand closure under an outgoing-edge condition

This step is purely triangulated and extends the cone proof in claim
89. Assume that for each i there exists j with E_ij!=0. Self-loops
at every vertex are a sufficient special case. Then F is closed under
direct summands.

First, Hom_C(F,F[2])=0 by devissage. If a bottom map S_i->X in a
filtration were zero, its quotient V in F would be isomorphic to
X direct-sum S_i[1]. Choosing j with E_ij!=0 contradicts

    Hom_C(V,S_j[2])=0,
    Hom_C(S_i[1],S_j[2])=E_ij!=0.

Next, every nonzero map f:S_i->X has cone with a shorter semibrick
filtration. Indeed, compose it with a top quotient p:X->S_j. If pf
is nonzero, orthogonality forces i=j and pf is invertible, so the
triangle splits and its complement is the cone. If pf=0, lift to the
previous filtration object and use induction and the octahedral axiom,
exactly as in claim 89.

For a direct sum X=Y direct-sum Z, project a nonzero bottom map into
one summand, say Y. Its cone is Cone(S_i->Y) direct-sum Z and has a
shorter filtration. Induction puts both summands of that cone in F;
the cone triangle then puts Y in F as well. This proves summand
closure.

Combining this with (4): if every vertex has a self-loop, every
nonzero direct summand of every finite extension object retains a
first self-Ext. This closes the semisimple stable-endomorphism
version of the construction precisely when every generating brick
already has a first self-extension.

## 4. Longer cycles protect supported objects, but not all summands

Formula (2) also gives a support condition. If the full induced
subquiver of Q on {i:v_i>0} contains a directed cycle, then
Hom_C(X,X[1])!=0.

To prove this, consider the full affine representation space Rep(Q,v)
and its change-of-basis group product_i GL(V_i). If (3) were onto,
the orbit of x would be open and hence dense in that affine space.
But the trace of the product of the arrow matrices around a simple
directed cycle is a nonconstant invariant polynomial: it is zero at
the zero representation and equals one when the cycle maps carry one
selected basis vector identically around the cycle and all other
entries are zero. It must be constant on each orbit, contradicting
a dense orbit. The argument uses the entire affine representation
space, although x itself comes from a nilpotent extension filtration.

Thus a rigid extension object can only have acyclic Ext-quiver support
in any chosen such presentation. This is a necessary condition, not
a claim that every object of acyclic support is rigid.

A directed cycle does not put a self-loop at each vertex. Its proper
acyclic supports can therefore still contain rigid generators and
rigid summands. The next example realizes this boundary over a
finite-dimensional hereditary algebra.

## 5. Explicit counterexample: a seven-dimensional hereditary algebra

Let A=kQ for the acyclic triangle

    1 --a--> 2 --b--> 3,
    1 --------c-----> 3.

There are three stationary paths, three arrows, and the path ab, so
dim A=7. Use right representations. Let S=S_2 and let M have dimension
vector (1,0,1), with c acting as the identity and the other arrows zero.
Then

    End_A(S)=End_A(M)=k,
    Hom_A(S,M)=Hom_A(M,S)=0.

For this hereditary algebra the Euler pairing is

    <u,v> = sum_i u_i v_i - u_1 v_2 - u_2 v_3 - u_1 v_3.

At alpha=(0,1,0) and beta=(1,0,1), the four calculations are

    <alpha,alpha> = 1-0-0-0 = 1,
    <alpha,beta>  = 0-0-1-0 = -1,
    <beta,alpha>  = 0-1-0-0 = -1,
    <beta,beta>   = 2-0-0-1 = 1.

Thus the restricted Euler matrix is [[1,-1],[-1,1]]. The displayed
Hom computations therefore give

    Ext^1_A(S,S)=Ext^1_A(M,M)=0,
    Ext^1_A(S,M)=Ext^1_A(M,S)=k,
    Ext^r_A(S direct-sum M,S direct-sum M)=0 for r>=2.

Thus W=S direct-sum M has semisimple End=k^2 and its Ext quiver is
the directed two-cycle. Each primitive idempotent acts nontrivially
on its total first-Ext space, so even the support control coming
from the canonical top-Ext argument is mirrored here. Nevertheless
both summands S and M are rigid.

This is an exact counterexample to a cycle-only no-rigid-summand
lemma. The category used here is D^b(mod A). These modules are not
asserted to be the canonical high-branch objects in B=(DA)^{perp>0};
the example is not a GSC counterexample.

## 6. Scope in the classical campaign

The Iyama--Yang quotient in claim 89 is algebraic and has an enhanced
realization. Over C, if the canonical W has semisimple stable
endomorphism algebra, choose representatives of its nonisomorphic noninjective indecomposable
summands as the S_i in that quotient. They are split orthogonal stable bricks,
and the cross degree-two vanishing is supplied by claim 88.

If every such summand has nonzero first self-Ext, (4) and Section 3
show that no finite extension using these summands, followed by
extraction of noninjective direct summands, yields a self-orthogonal
module. Adding injectives does not change this conclusion.

If some canonical summand instead has zero first self-Ext, it is
already self-orthogonal because all higher self-Ext vanish; it lies
in B and has finite projective dimension. Adjoining DA would give
the conditional Boundedness witness discussed in claims 88--89.
No such summand is constructed here.

Semisimplicity of the canonical stable endomorphism algebra is not
proved. Nonsemisimple stable endomorphisms, other construction
ingredients, and the full GSC high branch remain open.

## Canonical implications

Claim 89 includes the split enhanced semibrick trace obstruction and
its summand consequence. A directed cycle alone cannot exclude rigid
summands, even over a finite-dimensional hereditary algebra. The
canonical semisimplicity and self-loop hypotheses remain unproved;
no classical counterexample or resolution is supplied.
