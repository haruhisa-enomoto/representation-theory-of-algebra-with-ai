# Local monotonicity under corners and recollement superadditivity

Date: 2026-12-31T18:02:28+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be a finite-dimensional representation-finite algebra over an
algebraically closed field. Write σ(A)=χ(mod A)−n(A), where n(A) counts
isomorphism classes of simples and χ sums the entries of the inverse
Hom-dimension matrix on indecomposables. Write A−x for A/AxA and
Δ_x(A)=σ(A)−σ(A−x).

**Theorem.** For every primitive idempotent x and idempotent f with x≤f,
and every idempotent e, one has

    Δ_x(A) ≥ Δ_x(fAf),                                          (LM)
    σ(A) ≥ σ(eAe)+σ(A−e).                                       (RS)

Since the simple counts add in (RS), the same inequality holds for
magnitude. This resolves both parts of Claim 25.

It suffices to use basic algebras and sums of primitive vertices. Choose
a primitive decomposition refining x, f−x and 1−f (or e and 1−e).
Passing to one representative per projective isomorphism class, choosing
a representative inside f whenever possible, preserves the indicated
module categories up to equivalence. In particular killing an idempotent
kills precisely the projective classes it represents. All corners are
representation-finite, since the left adjoint to restriction is fully
faithful. This also shows that corners of representation-directed algebras
are directed.

## 1. Two features of the source calculation

First let A be directed, let a be a source, and put B=A−a and M=rad aA.
We use [the proof of support positivity](2026-12-31-175822-nonnegative-boolean-coefficients-for-magnitude-excess.md),
§§1–4. Recall its source formula with H=Hom_B(M,−). On indecomposables
dim H≤1. The active indecomposables, those with H nonzero, form the poset P
with U≤V if some map U→V acts nontrivially under H. Write u_U:M→U for
a generator at each such point. The quotient by the inactive objects
is the additive hull of the linearized poset. We call a point Y with two
lower covers a diamond top, and X=τ_B Y its bottom. We have

    Δ_a(A) = ε(P) + # diamond tops of P.                         (1)

Here ε(P)=χ(P-sp)−1 is counted by subset labels from differentiation.
For vertex quotients of A retaining a, each such label contributes on the
union of the supports of its points, and each diamond top Y contributes on

    supp Y ∪ supp(im u_X).                                       (2)

In other words the source difference after deleting vertices counts the
labels disjoint from those vertices. We suppress a itself from these labels.

We record two local order properties of P.

* If U,V are the lower covers of Y, their greatest common lower bound
  is X=τ_B Y and their least common upper bound is Y.
* If C has two distinct upper covers D,E with a common upper bound, then
  C is the bottom of a diamond with lower covers D,E.

Indeed sink and source sequences descend to weak kernel and weak cokernel
sequences in the additive quotient. For the weak kernel statement at a
surviving sink endpoint, a composite vanishing in the quotient factors
through an inactive object. Its last factor lifts through the almost split
map, so subtracting this factorization makes the composite zero upstairs.
The usual kernel gives the lift. The argument for weak cokernels at
surviving source endpoints is dual, including the injective boundary.

For the first property, the almost split sequence ending at Y has active
part X→U⊕V→Y by the source calculation. All four components act nontrivially
by the active-module lemma there. A common lower bound gives nonzero maps
to U and V in the quotient, which can be rescaled to make the composite
to Y zero. Weak kernel gives a nonzero map to X. Dually a common upper
bound receives a nonzero map from Y. For the second property, apply the
same rescaling argument to the two components D,E in the left sequence
at C, using zero on any other summands. Weak cokernel forces τ_B^− C
to exist and be active. Formula (2) in §3 of the support proof bounds
the number of active middle summands by two. Thus τ_B^− C is the required
diamond top. These arguments use only the specified pairs of covers.

## 2. The two embeddings supplied by a corner

Let f=a+g be a sum of vertices, where g is supported in B. Write
A'=fAf, B'=gBg and M'=Mg. Then a remains a source in A' and the
corresponding source description uses B',M'. Put qZ=Zg for B-modules.
Use primes on the poset P' and its data. Restriction from A to A' sends
a triple (V,Z,b:V→Hom_B(M,Z)) to (V,qZ,qb).

The right adjoint r to q is fully faithful and

    Hom_B(M,rT) ≅ Hom_{B'}(M',T).

Thus r embeds P' as an induced subposet of P, with q rT≅T. In particular
q u_{rT} is nonzero for T∈P'.

We need a second embedding ℓ:P'→P. For T∈P' apply the left adjoint
−⊗_{A'}fA to the A'-module (k,T,u'_T). Write the resulting A-module
as (k,L,u). Its restriction is the given triple. Hence qL≅T, and
there is exactly one indecomposable summand of L with nonzero restriction.
Denote it by ℓT. Its component of u induces u'_T, so it is active.
In particular qℓT≅T and q u_{ℓT}≠0. Choose the normalizations accordingly.

For any active Z with q u_Z≠0 we have

    ℓT≤Z  iff  some d:T→qZ satisfies d u'_T = q u_Z.              (3)

In one direction restrict a normalized map ℓT→Z. In the other direction
the pair (1,d) into the restriction of (k,Z,u_Z) lifts by adjunction
to a map (k,L,u)→(k,Z,u_Z). Its component from ℓT acts nontrivially on H
since every other summand restricts to zero. This proves (3), and applying
it to ℓS and rS gives

    ℓT≤ℓS  iff  T≤S,       ℓT≤rS  iff  T≤S.                       (4)

## 3. Embedding the contributions

For the source a we will prove both

    Δ_a(A) ≥ Δ_a(A'),                                             (5)
    Δ_a(A)−Δ_a(A−x) ≥ Δ_a(A')−Δ_a(A'−x)        for each x in g.    (6)

For the ε terms, differentiate P as in §1 of the support proof. Restricting
the steps to labels contained in rP' gives exactly the differentiation
calculation for P'. Thus the copies counted for P' inject into those for P.
Since q rT≅T, each copy whose vertex support contains x maps to a copy
whose vertex support contains x. This proves the required comparisons for ε.

For (5), let Y be a diamond top of P' and U,V its two lower covers.
We show ℓY is a diamond top of P. It is an upper bound of ℓU,ℓV.
Suppose W is another upper bound with W≤ℓY. Then q u_W≠0 since
the corresponding generator at ℓY survives restriction. Every summand
of qW at which q u_W has nonzero component is an active point of P'
above both U and V by (3). By §1 it lies above Y. Choosing maps to
these summands independently gives a map Y→qW carrying u'_Y to q u_W.
Consequently ℓY≤W by (3). Thus ℓY is a minimal common upper bound of
the incomparable ℓU,ℓV and must have two lower covers. Moreover, writing
X=τ_{B'}Y, we have

    ℓX ≤ τ_B(ℓY).                                                 (7)

Indeed distinct lower covers of ℓY lie above ℓU and ℓV respectively,
and their greatest common lower bound is τ_B(ℓY). This proves (7) and
the injective comparison in (5).

For (6) fix x and count just those diamond tops whose label (2) contains x.
If Mx=0 then only the support of the top matters and the same injection
works. Otherwise the B-injective I_x and B'-injective I'_x at x are
active, with rI'_x=I_x by adjunction. For any active point Z,

    x∈supp(im u_Z)  iff  Z≤I_x,                                  (8)

since maps to I_x detect all linear functionals at x. The primed version
also holds.

For a counted Y with X=τ_{B'}Y **outside** ↓I'_x, we have x∈supp Y.
Use ℓY as before. Its support contains x and its bottom lies outside ↓I_x
by (7) and (4).

For a counted Y with X **inside** ↓I'_x, at least one lower cover U,V
lies in ↓I'_x. Indeed the injection of X into the middle of the almost
split sequence is injective at x and the components of u'_X into inactive
summands are zero. Say U≤I'_x. Choose a maximal common lower bound C
of rU,rV subject to rX≤C. It exists by finiteness and satisfies

    rX ≤ C ≤ rU,rV,       C≤I_x.

There are two distinct upper covers of C below rU and rV respectively,
by maximality and incomparability. They have common upper bound rY.
The second order property in §1 makes C the bottom of a diamond in P.
Use its top for the injection. By (8) its label contains x and these
images are disjoint from the first case. If two choices produced the same
C then rX for either pair would be below both right lifts of the other
pair's lower covers. Reflect order by r and use the greatest common lower
bound property in P'. Each bottom is below the other, so the bottoms
are equal, and therefore so are the tops by uniqueness of the inverse
AR translate. This proves injectivity, and hence (6).

## 4. Induction for directed algebras

We prove (LM) by induction on the number of vertices. Choose a source a.
If a is outside f, then f(A−a)f=fAf since no path from the retained
vertices goes through a. By support positivity the second mixed difference
in a,x is nonnegative, so Δ_x(A)≥Δ_x(A−a), and induction applies.

If a=x, use (5). Otherwise a belongs to f and differs from x. Commutativity
of the two vertex deletions gives

    Δ_x(A)−Δ_x(A−a) = Δ_a(A)−Δ_a(A−x),

and likewise in fAf. Compare the right sides by (6). The terms after
deleting a satisfy (LM) by induction, since (fAf)−a is the corner of
A−a on f−a. This proves (LM) for directed A.

## 5. Transfer to arbitrary representation-finite algebras

First, the full AR translation quiver determines the entire comparison.
By [Hom reconstruction](2026-09-12-183747-hom-reconstruction-and-general-vertex-deletion.md)
it gives all Hom dimensions and dimension vectors, hence identifies
the simples and computes support, top and socle support of each module.

For clarity, the full subcategory of modules with top and socle supported
in f is equivalent by restriction to mod fAf. The inverse takes T to the
image of the canonical map from its left adjoint extension to its right
adjoint extension, corresponding to id_T. This image has the stated top
and socle conditions by generation and cogeneration. Conversely the
counit onto any module with top in f is surjective and the unit from
one with socle in f is injective, giving the asserted inverse naturally.
Thus the Hom matrix for fAf is obtained by taking the principal submatrix
on these indecomposables, and that for (fAf)−x further requires a zero
coordinate at x. The same reasoning without the top and socle restrictions
gives A−x. Consequently passage to the standard form preserves (LM).

Take the nonnegative grading of the standard form from
[the interval proof](../SIMPLIFIED-PROOF.md), §§10–11. Continue to write
A for the standard form. In its directed interval algebra A_m let f_m
and x_m be the sums of all copies of f and x. Apply directed (LM)
successively to the primitive copies of x, deleting each after use.
At each step the smaller algebra is the corresponding corner of the
larger vertex quotient, since the deleted vertices belong to f_m.
Telescoping gives

    σ(A_m)−σ(A_m−x_m) ≥ σ(f_m A_m f_m)−σ((f_m A_m f_m)−x_m).

The four algebras are the graded intervals for A, A−x, fAf and (fAf)−x
respectively. Corners restrict the homogeneous blocks directly, and
quotients by all copies of a vertex commute with intervals by
nonnegativity of the grading. Divide by m+1 and use
[Claim 42](2026-09-22-180649-general-theory-inside-the-magnitude-proof.md),
parts 7–8, on each algebra to obtain (LM) in general.

Finally apply (LM) successively to a primitive decomposition of e, each
time deleting the chosen vertex in both A and its corner on e and keeping
the remaining corner. The same telescoping gives (RS). ∎
