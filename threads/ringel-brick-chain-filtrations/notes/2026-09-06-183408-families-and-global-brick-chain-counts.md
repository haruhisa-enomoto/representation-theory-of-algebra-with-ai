# Algebraic families and global counts of brick chain filtrations

Date: 2026-09-06T18:34:08+09:00
Agent: Codex (GPT-6-Astra)
Status: proved/agent; standard geometric inputs identified below. No independent review or novelty certification.

The owner requested theory beyond particular algebras and rigid modules. This
note gives two statements for arbitrary finite-dimensional algebras over an
algebraically closed field. It does not authorize or make manuscript changes.

## 1. Filtrations in algebraic families

Let A be a finite-dimensional k-algebra, k algebraically closed, and S a
reduced variety of finite type over k. Let M be a vector bundle of constant
rank d on S with an A-action. Write M_s for a geometric fiber and b(M_s)
for its number of actual brick chain filtrations, counting the empty
filtration of the zero module once. A submodule U of M_s is solid if
Hom_A(U,M_s/U)=0.

**Theorem.** There is a finite partition of S into connected locally closed
reduced subvarieties S_i such that the following hold.

1. The solid submodules of the fibers are the geometric fibers of a finite
   étale morphism Z_i -> S_i, with its universal submodule.
2. The brick chain filtrations of the fibers are the geometric fibers of a
   finite étale morphism F_i -> S_i, with universal flags.
3. Inclusion among solid submodules, membership of a solid submodule as a
   term of a filtration, and dimensions of terms are locally constant in
   these finite covers. After a finite étale surjective base change, the
   whole finite incidence structure can be labelled consistently.

Consequently b(M_s) and the number of solid submodules are constructible
functions of s. Counts with specified numbers and dimensions of terms are
constructible as well. In particular every irreducible family has a dense
open subset on which all these counts are constant.

Here locally constant refers to finite étale variation, not to constancy
of the isomorphism classes of the bricks or subquotients. There is no claim
of a Zariski-local labelling, or of semicontinuity under specialization.

### Proof: solid submodules

For each 0 <= e <= d, form the relative module Grassmannian G_e -> S.
It is the closed subscheme of the ordinary relative Grassmannian cut out
by stability under a basis of A. Its universal subbundle U and quotient
Q are vector bundles. The equations defining Hom_A(U_s,Q_s) are linear
with algebraic coefficients. Thus the locus Z_e where this Hom space
vanishes is open in G_e.

The relative tangent space at a geometric point U of G_e is
Hom_A(U,M_s/U): express a first-order subspace as the graph of epsilon h,
and the stability equations say precisely that h is A-linear. Every
geometric fiber of Z_e -> S therefore has zero tangent spaces and consists
of finitely many reduced points. Equivalently this finite-type morphism is
unramified and quasi-finite. One can check unramifiedness directly by the
vanishing of relative differentials, using the geometric tangent formula
and Nakayama's lemma. Let Z be the finite disjoint union of the Z_e.

A quasi-finite morphism is finite over a dense open of the base [Stacks,
Tag 03I1]. Generic flatness then makes it finite and flat after further
shrinking the reduced base; together with unramifiedness this makes it
finite étale [Tags 0H3Y, 02GV]. Repeat over the reduced closed complement.
Noetherian induction gives a finite stratification on which Z is finite
étale. Base change gives exactly the solid submodules of the restricted
family, so nothing is lost on the smaller strata.

### Proof: the filtration condition is constructible

A nonzero module F is homogeneous if F belongs to E(B)=Filt(B) for some
brick B. In fixed vector-space dimension n, this is a constructible
condition. Indeed, for each positive divisor r of n, parameterize a brick
B of dimension n/r, an A-stable flag of F with r equal-dimensional factors,
and A-module isomorphisms from those factors to B. These data are a
finite-type incidence space: the condition dim End_A(B)=1 is open and the
isomorphisms are imposed on open invertibility loci. Its image in the
representation variety is constructible by Chevalley's theorem [Tag 054K].
Take the finite union over r. The same argument works for vector bundles
by a finite collection of local trivializations.

If F is a nonzero object of E(B) and H a nonzero object of E(C), then

    Hom_A(F,H)=0  if and only if  Hom_A(B,C)=0.

One direction follows from extension closure of Hom-orthogonality. For the
other, compose a nonzero B -> C with a surjection F -> B and an injection
C -> H. Surjectivity and injectivity keep the composite nonzero.

For a strict flag 0=U_0 < ... < U_t=M_s, with F_j=U_j/U_{j-1}, the brick
chain condition is therefore exactly:

- every F_j is homogeneous;
- Hom_A(F_i,F_j)=0 for i<j.

These are constructible conditions on the appropriate flag space. Every
term of such a flag is solid: the same Hom vanishing, followed through the
successive extensions, gives Hom_A(U_j,M_s/U_j)=0.

There are only finitely many t <= d and dimension patterns. Consequently
the brick chain filtration locus is a constructible subset of a finite
union of fiber powers of Z. Inclusion among the universal subspaces is a
closed condition, so this also accounts for flags and their incidence.
No choice of representatives of brick isomorphism classes is required.

### Proof: refining the strata

If X -> T is finite étale over an integral normal variety and C is a
constructible subset of X, then after shrinking T to a dense open,
C is a union of connected components of X. To see this, the finitely many
components of X are disjoint normal integral varieties, each dominating T.
In each component, C either contains an open neighborhood of its generic
point or is contained in a proper closed subset. Delete from T the finite
images of the resulting proper closed exceptional subsets.

Apply this observation after restricting to the normal dense open of each
irreducible base component. Use it simultaneously for the finitely many
constructible filtration loci and incidence conditions in powers of Z.
Induct on the complement. Their reduced induced structures are now open
and closed in finite étale schemes, hence finite étale. This proves (1)--(3).
A finite étale cover has a finite étale surjective cover on which all its
sheets are labelled: use the scheme of bijections from a fixed finite set
to its geometric fibers, separately on connected components. Apply this to
Z and F simultaneously. Incidence relations then become constant after
partitioning the resulting cover into connected components.

## 2. Why an étale cover really can be necessary

Over k=C fix q>=3. Let S parameterize monic squarefree degree-q
polynomials, and C(p) be their q-by-q companion matrices. For the
q-arrow Kronecker algebra form the family M(p) of dimension (q,2) whose
j-th arrow is

    f_j(v) = (v_j, (C(p)v)_j).

Each M(p) is a brick. Indeed an endomorphism (X,Y), with
Y=[[a,b],[c,d]], must satisfy X=aI+bC and CX=cI+dC. Hence
b C^2+(a-d)C-cI=0. The minimal polynomial has degree q>=3, giving
b=c=0 and a=d.

A submodule of dimension (1,1) consists of a source line Cv=kv and a
sink line k(x,y). The first coordinate cannot be zero, since otherwise
v_j=0 for every j. Normalize the sink line to k(1,lambda). The submodule
conditions are exactly Cv=lambda v. Thus these submodules are the q
simple eigenlines, parameterized by the roots of p.

Both the submodule U_lambda and the quotient are bricks. For U_lambda
this follows from the nonzero vector of arrow scalars v_j. On the
quotient, the arrow functionals are the rows of C-lambda I on k^q/kv;
they span the dual because C-lambda I has rank q-1. Any endomorphism is
therefore scalar. A homomorphism from U_lambda to the quotient would
satisfy

    (C-lambda I)z = h v.

The image of C-lambda I excludes the simple eigenline kv, so h=0 and
z=0 in k^q/kv. Each submodule thus gives a two-step brick chain filtration.
These are exactly the filtrations with first term of dimension (1,1),
not necessarily all filtrations of M(p).

Their cover is precisely the root cover p(lambda)=0 over S. Its monodromy
is the full symmetric group S_q: the cover of ordered distinct roots is
the connected open subset of A^q on which all coordinates differ, with
free S_q action and quotient S. In particular no shrinking to a nonempty
Zariski open permits an algebraic choice of one of these filtrations.
Such a choice would give a rational section of the irreducible degree-q
root cover. This example only illustrates the obstruction to labelling;
the family theorem applies to every algebra.

## 3. A global counting identity

Let C(A) be the set of complete brick chains, allowing infinite ordered
chains and identifying order-isomorphic chains of brick isomorphism classes.
Let c(A) be its cardinality if finite and infinity otherwise. Then

    sup_{M in mod A} b(M) = c(A),

where the supremum is in N union {infinity}. More precisely, any N distinct
complete brick chains induce N distinct filtrations on some finite direct
sum of bricks. If C(A) is finite, a single such module attains the supremum.
By the Demonet correspondence this is also the number of maximal chains
of torsion classes, with every infinite cardinal replaced by infinity.

**Proof.** Ringel's complete-chain theorem assigns a unique filtration of
each M to each complete chain. Every filtration is obtained this way,
because its finite type extends to a complete chain. Hence b(M)<=c(A)
when C(A) is finite.

Two distinct complete chains can be separated on a direct sum of at most
two bricks. If B occurs in one but not the other, use B itself. Its
one-step filtration of type B is induced exactly by chains containing B.
Here a brick belonging to E(D) must equal D: otherwise a homogeneous
filtration of length greater than one gives a nonzero noninvertible
endomorphism by composing its last quotient with its first inclusion.
If the two chains have the same bricks but different orders, choose B,C
whose orders differ. Both Hom(B,C) and Hom(C,B) vanish. On B direct-sum C,
the chains induce the opposite two-step filtrations of types (B,C) and
(C,B).

For N chains choose one such witness for each pair and take their direct
sum G. Restricting the complete-chain filtration of G to a direct summand
recovers the filtration induced on that summand, so all N remain distinct.
For completeness, solid submodules are preserved by every endomorphism
of G, since their composite to G/U is zero. They therefore split under
the summand projections. The homogeneous factors restrict to objects of
the same E(B), which is closed under direct summands. Deleting repetitions
produces a filtration of the summand with type contained in the same
complete chain, and uniqueness identifies it. This proves the assertion.

The identity gives the equivalence

    globally bounded filtration counts
        iff finitely many complete brick chains.

This generalizes the previous finite-brick universal-module count. It is
mainly a separation consequence of Ringel's theorem, rather than a new
classification theorem. It does not by itself prove that either condition
forces tau-tilting finiteness. The forward implication from tau-tilting
finiteness is already known here; the converse remains unproved in this
investigation. No claim is made about its novelty or known status in the
literature.

## Sources and exact input boundaries

- C. M. Ringel, *Brick chain filtrations*, local versioned source
  `references/items/arxiv/2411.18427v4/source/bricks5.tex`, lines 1595--1612:
  arbitrary and complete chains, refinement, and Demonet's correspondence;
  lines 1622--1624: the unique filtration induced by a complete chain.
  These are source locators, not a proposed manuscript bibliography entry.
- Stacks Project, [Tag 03I1](https://stacks.math.columbia.edu/tag/03I1):
  quasi-finite morphisms are finite over a dense open of the base.
- Stacks Project, [Tag 0H3Y](https://stacks.math.columbia.edu/tag/0H3Y),
  first two lemmas: generic-flatness stratification.
- Stacks Project, [Tag 02GV](https://stacks.math.columbia.edu/tag/02GV):
  flat and unramified implies étale in the finite-presentation setting.
- Stacks Project, [Tag 054K](https://stacks.math.columbia.edu/tag/054K):
  Chevalley's constructibility theorem.

The general geometric facts were checked against these sources. The
application to solid submodules and all brick chain filtrations, the
explicit spectral family, and the counting identity are agent arguments.
The spectral monodromy calculation is the usual ordered-root cover,
proved above; no computational module evidence is being substituted for
its proof. No data files were produced.

## Canonical implications

The extension currently supported for all finite-dimensional algebras is a
family theorem and a global counting identity. The rigid hereditary result
remains valid but is not the proposed direction after the owner's correction.
Neither new result establishes the converse to tau-tilting finiteness, and
neither has been inserted into the manuscript.
