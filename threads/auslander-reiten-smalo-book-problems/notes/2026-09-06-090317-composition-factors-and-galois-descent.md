# Composition factors and Galois descent

Date: 2026-09-06T09:03:17+09:00
Agent: codex

## Result and scope

Let A be a finite-dimensional algebra over a field k such that A/rad A is
separable over k. This includes every finite-dimensional algebra over a
perfect field, without a splitness assumption. All modules in the proof
are finite-dimensional left modules. Write [Y] for the composition-factor
vector of Y in G_0(A), the free abelian group on the simple A-modules.

The following statements hold at **proved/agent**, using Bongartz's
representation-embedding theorem.

1. A is representation-finite if and only if there is a uniform finite bound
   on the number of indecomposable isomorphism classes with any prescribed
   composition-factor vector. In particular, if indecomposables are
   determined by their composition factors, A is representation-finite.
   This proves ARS C4 in the stated scope.
2. If k is infinite and A is representation-infinite, there are infinitely
   many dimensions in which infinitely many indecomposable modules have
   one common composition-factor vector. Thus the ordinary, fixed-length
   second Brauer--Thrall statement also holds in this scope.
3. For a finite Galois splitting field L/k of degree m, the finite-field
   argument below gives an explicit lower bound: for every r, some
   composition-factor vector is shared by at least
   ceil(I_|L|(r)/m^2) indecomposable classes, where I_Q(r) counts monic
   irreducible degree-r polynomials over F_Q. Their dimensions lie between
   cr and mcr for a fixed positive integer c.

These are general theorems, not conclusions extrapolated from the finite
verification. No owner check or standalone publication-novelty claim is made.
The full Artin-algebra statement and the inseparable-quotient boundary over
imperfect fields are not settled here.

## A finite Galois restriction lemma

Put B=L tensor_k A for a finite Galois extension L/k, with group G and
degree m. Let R denote restriction to A and E=L tensor_k - denote extension
to B. For every A-module Y,

    R E(Y) is isomorphic to Y^m.

For every B-module X,

    E R(X) is isomorphic to direct_sum_{sigma in G} X^sigma.       (1)

Here X^sigma is the semilinear Galois twist; the choice of sigma versus its
inverse does not affect the full sum. Formula (1) follows from the
decomposition L tensor_k L = product_{sigma in G} L. Twisting commutes with
direct sums, preserves indecomposability, and permutes the summands in (1).
Moreover E(Y) is isomorphic to every twist of itself.

**Lemma.** If X is indecomposable, there is a unique indecomposable A-module
Y, up to isomorphism, and an integer 1 <= a <= m such that R(X)=Y^a.
For a fixed Y, at most m indecomposable B-isomorphism classes restrict to a
positive power of Y.

**Proof.** Write

    R(X) = direct_sum_{i=1}^t Y_i^{a_i}

with distinct indecomposable Y_i and positive a_i. Let O be the set of
distinct isomorphism classes among the X^sigma, let h=|O|, and let Z contain
one representative of each class in O. Formula (1) gives

    E R(X) = Z^{m/h}.

Each E(Y_i) is a nonzero direct summand of E R(X). Its indecomposable
summands therefore belong to O. Since E(Y_i) is fixed up to isomorphism by
Galois twisting and G acts transitively on O, Krull--Schmidt implies

    E(Y_i) = Z^{b_i}

for some positive integer b_i. In particular,

    E(Y_i^{b_j}) = E(Y_j^{b_i}).

Restrict this isomorphism to A. It becomes

    Y_i^{m b_j} = Y_j^{m b_i}.

Krull--Schmidt forces Y_i isomorphic to Y_j, so t=1. With R(X)=Y^a and
E(Y)=Z^b, comparison gives ab=m/h. Hence 1 <= a <= m.

Finally X is a summand of E(Y), because it is a summand of E R(X)=E(Y)^a.
The argument already showed that E(Y) has h <= m distinct indecomposable
summands. Every other X' restricting to a power of this Y is also a summand
of E(Y). There are at most m such classes. This proves the lemma.

This proof uses neither division-ring splitting for endomorphism rings nor
an assertion that restriction preserves indecomposability. Repeated copies
of one indecomposable really occur.

## Passing to a splitting field

Since A/rad A is separable, choose a finite Galois extension L/k splitting
that semisimple algebra. One way to see finiteness is to choose matrix units
for its split form over a separable closure, retain their finitely many
coefficients, and take the normal closure of the resulting finite separable
extension.

The ideal L tensor_k rad A is nilpotent and the quotient is split
semisimple. Consequently it is exactly rad B, and B is L-split.

If B were representation-finite, let X_1,...,X_s represent its
indecomposables. For every indecomposable A-module Y, E(Y) is a sum of the
X_i, while R E(Y)=Y^m. It follows that Y is a summand of one of the finitely
many R(X_i). Thus A would be representation-finite. We may therefore assume
that both A and B are representation-infinite.

## The polynomial embedding and composition vectors

Bongartz gives a representation embedding

    H = P tensor_{L[t]} - : mod L[t] -> mod B,

where P is free of finite positive rank c as a right L[t]-module.
A representation embedding is exact, preserves indecomposability and
reflects isomorphism classes. We use the explicitly stated L-split version
of the theorem, not an unproved descent of a functor over an algebraic
closure.

There is a fixed nonzero positive vector v in G_0(B) such that

    [H(U)] = r v                                                   (2)

for every L[t]-module U of L-dimension r. To prove this, choose one primitive
idempotent e_j for each simple B-module. Each e_j P is a direct summand of
the finite free right L[t]-module P; since L[t] is a PID, e_j P is free of
some rank c_j. Hence dim_L e_j H(U)=c_j r. Because B is split, these are
exactly the simple composition multiplicities. This proves (2).
No exactness assertion about changing the simple polynomial f is needed.

Restriction is exact and gives a homomorphism G_0(B)->G_0(A). Put
gamma=R_*(v), a nonzero positive vector. Then

    [R H(U)] = r gamma.                                            (3)

For any pairwise nonisomorphic indecomposable L[t]-modules U in dimension
r, set X_U=H(U). The restriction lemma writes

    R(X_U) = Y_U^{a_U},       1 <= a_U <= m,

and (3) gives

    a_U [Y_U] = r gamma.                                           (4)

At most m of the X_U give the same Y_U. Within any fixed value of a_U,
equation (4) forces all the Y_U to have exactly the same composition
factors: G_0(A) is torsion-free.

It follows that a finite family of N distinct such U yields at least
ceil(N/m^2) distinct indecomposable A-modules having one common
composition-factor vector. All modules so obtained have dimension

    dim_k Y_U = mcr/a_U,

which lies in [cr,mcr].

## Finite fields and C4

Suppose k=F_q, so L=F_Q with Q=q^m. Take U_f=L[t]/(f) for the monic
irreducible degree-r polynomials f. These are distinct simple L[t]-modules
of L-dimension r. There are

    I_Q(r) = (1/r) sum_{d|r} mu(d) Q^{r/d}

of them. For the argument it suffices to take arbitrarily large prime r,
when I_Q(r)=(Q^r-Q)/r. This follows by partitioning the elements of F_{Q^r}
according to their minimal polynomials over F_Q: for prime r their degrees
are 1 or r. Thus I_Q(r) is unbounded.

If at most C indecomposable A-modules have any given composition-factor
vector, (4) and the fiber bound would force

    I_Q(r) <= C m^2

for every r, a contradiction. In particular C=1 is impossible in infinite
representation type. Conversely, representation-finite A has the required
uniform bound by its total number of indecomposable classes.

This is not the assertion that a finite field has infinitely many modules
in a fixed dimension. It has only finitely many; the sizes of the
composition-factor fibers become unbounded as dimensions grow.

## Infinite fields and ordinary Brauer--Thrall II

Suppose k, hence L, is infinite. For each positive r take

    U_{lambda,r} = L[t]/((t-lambda)^r),       lambda in L.

These are pairwise nonisomorphic indecomposables of dimension r.
The finitely many choices of a_U and the finite bound on fibers in the
restriction lemma imply that infinitely many distinct Y_U have one common
composition-factor vector. Their common dimension lies in [cr,mcr].

Choose positive integers r_j recursively with r_{j+1}>m r_j. These
dimension intervals are disjoint, proving that infinitely many dimensions
have the asserted infinite family. Equal composition factors also mean
equal composition length. Moreover the resulting lengths are unbounded:
for a finite-dimensional algebra, dimension is at most the largest simple
dimension times composition length. Hence infinitely many composition
lengths occur as required by the frozen Atlas FDA23-004 statement.

This proves the same uniform-fiber characterization and C4 for infinite k.

## Boundary checks and authoring-agent audit

The proof specifically checked the following load-bearing points.

- Only a finite Galois extension is used in (1); the inseparable case is not
  silently included. Perfectness is sufficient through separability of
  A/rad A, and is not needed elsewhere.
- The isotypic restriction lemma counts multiplicity. Replacing it by
  “restriction preserves indecomposability” would be false.
- Finite type reflects from B to A by the explicit restriction argument.
  No unproved converse or infinite scalar extension is needed.
- The common vector in (2) follows from the ranks of e_j P over L[t].
  Equal total dimensions alone would not justify (4).
- Tensoring with the free nonzero P preserves every nonzero map and
  preserves the dimensions stated above.
- The finite-field argument uses distinct irreducible polynomials of
  increasing degree; it does not use infinitely many scalars in F_q.
- C4 is an implication, not an equivalence between finite type and
  uniqueness. The radical-square-zero oriented two-cycle is
  representation-finite, but its two indecomposable projectives have
  equal composition factors and different tops. The stronger
  characterization proved here uses a uniform finite bound instead.

The accompanying [QPA verification](../../../results/auslander-reiten-smalo-book-problems/composition-factor-descent.md)
checks all 23 irreducible-polynomial Kronecker modules over F_2 in degrees
1 through 6, 56 pairwise nonisomorphism comparisons within these degrees,
and twelve F_4 Jordan modules with their displayed F_2 restrictions.
The latter realize both restriction multiplicity 2 and distinct Galois
conjugates becoming isomorphic after restriction. The two-cycle boundary
is also checked. These examples support the argument; the proof above
covers the unrestricted module dimensions and algebras in its stated scope.

## Sources and novelty boundary

- Klaus Bongartz, *Representation embeddings and the second Brauer--Thrall
  conjecture*, arXiv:1611.02017v5, 27 May 2023.
  Local source: references/items/arxiv/1611.02017v5/source/arxiv-source.tex,
  lines 21--22 (split statement in the abstract), 54--66 (conventions and
  definition), 754--763 (embedding and freeness), and 765--769 (split
  extension). [Versioned source](https://arxiv.org/abs/1611.02017v5).
  Its v5 was checked to remain current on 2026-09-06.
- Víctor Blasco, *On Artin algebras whose indecomposable modules are
  determined by composition factors*, arXiv:2504.18021v1, 25 April 2025;
  Communications in Algebra 54 (2026), 2796--2810,
  DOI 10.1080/00927872.2025.2585403.
  Local TeX lines 142--164 state the book conjecture and the commutative,
  hereditary and radical-square-zero scopes. The
  [published abstract](https://doi.org/10.1080/00927872.2025.2585403), posted
  online 16 March 2026, states the same scopes; the journal full text was
  not used as proof evidence. The arXiv page still lists only v1.
- R. Bautista, E. Pérez and L. Salmerón, *A representation embedding for
  algebras of infinite type*, arXiv:2406.03370v2; Journal of Pure and
  Applied Algebra 229 (2025), 107955.
  Source arxiv-source.tex lines 219--230 and 280--299 gives a perfect-field
  bounded-PID embedding and the fixed-endolength Brauer--Thrall statement.
  That result is adjacent literature, not the common composition-factor
  calculation used here. [Versioned source](https://arxiv.org/abs/2406.03370v2).
- Wen Chang and Quanyu Tang, arXiv:2607.24466v1,
  rep-inf-comp-inf.tex lines 163--168 and 193--210 concern AR components
  and explain their base-change method. No exact C4 conclusion was found
  in that source.

The internal C4 records contained no prior resolution. Current exact
statement, finite-field and perfect-field searches found no matching
general C4 theorem. Both enabled forward-citation providers resolved and
fully paginated Blasco's paper on 2026-09-06, returning zero citing works.
Bongartz's same-day completed audit had eight merged citing records;
the relevant Bautista--Pérez--Salmerón and Chang--Tang follow-ups were
checked. Zero citations and these scoped searches do not certify absence
of prior work.

The argument is an application of a deep classical representation
embedding with an explicit finite-Galois descent and a finite-field
count. It is stronger than the previously recorded C4 subclasses, but
neither that scope improvement nor lack of an exact earlier formulation
establishes standalone publication novelty.

## Canonical implications

- ARS C4 is proved/agent for every finite-dimensional algebra with
  separable semisimple quotient, in particular over every perfect field.
- FDA23-004 has an ordinary fixed-length proof in the same scope when
  k is infinite; the arbitrary-field statement remains separate.
- The restriction lemma also supplies the companion proof of FDA23-003
  in the bounded-endomorphism-rings thread.
