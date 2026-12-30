# The Abels compression source is not a derived localization of a smooth encoder

Date: 2026-10-10T09:03:14.241625+09:00
Agent: `/root/regular_ext_construction`.
Status: proved/agent, using the precise primary geometric input below. No
independent audit or owner check. This is a construction-level obstruction;
it does not question the exact ordinary compression adjunction.

## 1. Statement and scope

Let Gamma be the positive-diagonal Abels group

    Gamma = {upper triangular 4-by-4 matrices over Z[1/2]
             with diagonal (1,2^a,2^b,1)},

let z=I+E_14, let G=Gamma/<z>, and let R=QG. These are exactly the groups
and algebra in the root construction
`threads/gorenstein-symmetry-counterexample/notes/2026-10-10-085519-abels-finitely-presented-exact-compression.md`.

The trivial QG-module Q is not perfect. In particular R is not
homologically smooth over Q: its diagonal is not in Perf(R^e).
Consequently no derived Cohn localization of a homologically smooth
Q-dg algebra can be derived Morita equivalent to R. This includes every
finite-dimensional directed ordinary Q-algebra and, more generally,
every finite-dimensional Q-algebra of finite global dimension.

Thus an ordinary finite directed universal-localization encoder for R
cannot be homological. Its derived localization cannot be replaced by
its degree-zero ordinary localization: extra nonzero-degree homology
must remain. This rules out that particular upgrade of the source,
not arbitrary evaluation functors, individual object lifts, or a new
finite return with additional derived terms.

The proof is rational. It does not infer rational non-finiteness from
the integral statement that an Abels group is FP_2 but not FP_3. The
additional ingredient is that the relevant target homology groups in
the geometric filtration are torsion-free.

## 2. Exact geometric literature input

Stefan Witzel, *Abels's groups revisited*, arXiv:1206.0977v2,
Algebraic & Geometric Topology 13 (2013), 3447–3467,
DOI 10.2140/agt.2013.13.3447.

Versioned primary URL: <https://arxiv.org/abs/1206.0977v2>;
source URL: <https://arxiv.org/e-print/1206.0977v2>.

Primary source:
`references/items/arxiv/1206.0977v2/source/abels_revisited_arxiv.tex`.
This TeX file has SHA256
`35e4dfef8cabe4cc3b8ab446d09bc4bdc8ac8aedd23ba40f4d92741795f87936`.
The preserved downloaded source archive has SHA256
`68decd9596e842c009d7ff361fa2a0b1f107fcf5f6bb292f103640c136c01651`.

Relevant locators are:

- Lines 258–261 define the (n+1)-by-(n+1) Abels group and explicitly
  use integral FP_n. Here n=3.
- Lines 358–361 identify the ordinary Abels group as the relevant
  specialization of the paper's general groups.
- Lines 538–540 give cocompactness of the bounded strips.
- Lines 545–568 give the building-strip connectivity statement and
  its derivation from horosphere results of Bux–Wortman and Schulz.
- Lines 574–585, the theorem labelled
  `thm:classical_finiteness_length` and its proof, give a contractible
  union of these strips, cell stabilizers of type F_infinity, and
  explicitly assert that the directed system of integral H_(n-1)
  of the strips is not essentially trivial.

The paper's combined classical/Bredon main theorem is stated for odd
primes, but this restriction concerns Bredon fixed-point calculations:
lines 349–354 explain it. The separate classical theorem at 574–585
has no odd-prime restriction and applies at p=2. No Bredon theorem is
used here.

In the notation needed below, this input supplies a locally finite,
three-dimensional affine building X, a concave-normalized Busemann
function beta, and strips

    X_i = beta^(-1)([0,i]),      i=1,2,...,
    X_infinity = beta^(-1)([0,infinity)).

After the identification of the extended-building hyperplane with X,
these are Witzel's spaces Z_i and Z. The union is contractible. The
full Abels group, which permits signs on the two interior diagonal
entries, acts cocompactly on every X_i. Its subgroup Gamma has finite
index four, so its actions are also cocompact. The underlying spaces
and all homology transition maps are unchanged. The exact input about
those maps is

    there is i_0 such that for every j>=i_0,
    H_2(X_(i_0);Z) -> H_2(X_j;Z) is nonzero.             (1)

This is the negation of essential triviality as defined in the source
at line 376. Its attribution remains Witzel's geometric proof; the
rational and compactness arguments which follow are new agent
deductions from that input.

## 3. The surviving classes remain nonzero over Q

For completeness, every X_i deformation-retracts onto its terminal
horosphere beta^(-1)(i). Write rho_x for the geodesic ray from x to the
boundary point defining beta, parametrized so that

    beta(rho_x(t)) = beta(x)+t.

The deformation is

    h_u(x)=rho_x(u(i-beta(x))),       0<=u<=1.

It stays in X_i, fixes beta^(-1)(i), and is continuous by continuous
dependence of rays in a CAT(0) space. This agrees with the source's
concave convention, in which the superlevel horoball is convex.

On each full three-dimensional building chamber beta is affine with
nonzero gradient. Intersecting the chamber decomposition with the
level hyperplane and subdividing therefore makes beta^(-1)(i) a
CW complex of dimension at most two. Its second integral homology is
a subgroup of its free abelian cellular group C_2, since there are
no cells in dimension three. It is consequently free abelian, and
in particular torsion-free. Thus

    H_2(X_i;Z) -> H_2(X_i;Q)

is injective for every i. A nonzero image in (1) stays nonzero under
this injection. Naturality of rationalization now proves

    H_2(X_i;Q) is not an essentially trivial directed system.       (2)

This is the step missing from an argument based only on integral
non-FP_3. No claim concerning arbitrary mod-p coefficients follows.

## 4. Perfect stabilizer complexes

Use an equivariant subdivision of the building and strip boundaries
so the actions are cellular and cell stabilizers fix their cells
pointwise. There are finitely many Gamma-cell orbits in each X_i.
Every stabilizer K is a finitely generated torsion-free nilpotent
group; the following direct argument records the stronger property
needed here, rather than using F_infinity alone.

A point stabilizer in the reduced GL_4(Q_2) building is compact
modulo scalar matrices. An upper triangular element of Gamma which
fixes a point has all eigenvalues of the same 2-adic valuation. The
first and last eigenvalues are 1, so all valuations are zero and its
positive diagonal is the identity. Hence K lies in UT_4(Z[1/2]).
Within this unipotent subgroup the scalar ambiguity disappears,
and the stabilizer is contained in a compact subgroup of
UT_4(Q_2). Its six matrix entries have uniformly bounded dyadic
denominators, say at most 2^m.

For D=diag(1,2^m,2^(2m),2^(3m)), conjugation D^(-1) K D sends this
subgroup into UT_4(Z): the (i,j)-entry is multiplied by
2^((j-i)m). Subgroups of
the finitely generated nilpotent group UT_4(Z) are finitely
generated nilpotent; they are torsion-free. Such a group is poly-Z
and has a finite classifying space, or equivalently for present
purposes its trivial Q-module has a finite resolution by finitely
generated projective QK-modules. The standard poly-Z construction
can be seen inductively by realizing each extension by Z as a
mapping torus of a finite classifying space.

Induction along K<Gamma takes such a resolution to a finite
projective resolution of Q[Gamma/K]. Therefore Q[Gamma/K] is
perfect over QGamma.

Let C_i=C_*(X_i;Q), regarded as an object of D(QGamma). Its finitely
many cellular degrees are finite sums of modules Q[Gamma/K]. Thus
C_i is perfect. Its augmentation to Q is Gamma-equivariant. The
filtered homotopy colimit of the augmentations is a quasi-isomorphism

    hocolim_i C_i ~= C_*(X_infinity;Q) ~= Q.             (3)

Filtered colimits of module complexes are exact, which gives the
first comparison. The second uses contractibility from Section 2.

## 5. A compactness contradiction

Suppose the trivial QGamma-module Q were perfect. Then all objects

    D_i=Cone(C_i -> Q)

would be compact in D(QGamma), and (3) gives hocolim_i D_i=0.
For each fixed i, compactness gives

    colim_(j>=i) Hom(D_i,D_j)
       ~= Hom(D_i,hocolim_(j>=i) D_j) = 0.

The element represented by Id_(D_i) must therefore vanish at some
finite stage j. In particular the actual transition D_i->D_j is
zero in the derived category. On homology its degree-three map is
zero. The long exact sequence of C_i->Q->D_i naturally identifies

    H_3(D_i) ~= H_2(C_i) = H_2(X_i;Q),

because Q is concentrated in degree zero. Consequently every fixed
transition of H_2(X_i;Q) becomes zero at some later finite stage.
This contradicts (2).

We have proved

    Q is not perfect over QGamma.                       (4)

This proof does not need a separate rational-coefficient formulation
of Brown's FP_n criterion. It also does not assert a sharper rational
FP_n threshold than (4).

## 6. Passage to the central quotient and the diagonal

Put A=QGamma only in this section. The element z has infinite order
and is central. Choosing coset representatives for <z> in Gamma
makes A free over Q[z,z^-1]. It follows that right multiplication
by z-1 is injective and gives the exact sequence of left A-modules

    0 -> A --(z-1)--> A -> R -> 0.                       (5)

Thus R is perfect as an A-module. Restriction D(R)->D(A) takes
Perf(R) to Perf(A): every finite projective R-module is a summand
of a finite sum of copies of R, and restriction preserves finite
cones and summands. If the trivial QG-module Q were perfect, its
restriction would contradict (4). Therefore

    Q is not perfect over R.                            (6)

If R were homologically smooth, tensoring a finite perfect diagonal
model over the right R-action with its one-dimensional augmentation
module Q would prove that Q is perfect over R. Indeed an elementary
free bimodule R tensor_Q R becomes R tensor_Q Q ~= R, and the same
argument preserves finite cones and retracts. This contradicts (6),
so

    Delta_R is not perfect over R^e.                    (7)

## 7. Derived-localization consequence

For a dg algebra map B->L which is a homological epimorphism,

    L tensor_B^L L ~= L.

If Delta_B is perfect, extension of scalars on both sides gives

    Delta_L ~= L tensor_B^L Delta_B tensor_B^L L

perfect over L^e. Each finite free B-bimodule extends to a finite
free L-bimodule. Hence homological epimorphisms preserve smoothness
of the source.

The exact literature input that derived Cohn localizations are
homological epimorphisms is Christopher Braun, Joseph Chuang and
Andrey Lazarev, *Derived localisation of algebras and modules*,
arXiv:1505.01146v3, primary source
`references/items/arxiv/1505.01146v3/source/localisation.tex`,
lines 1060–1077, especially the theorem at 1070–1077. Lines 858–865
distinguish homological epimorphisms/stable flatness from ordinary
localization.
The versioned primary URL is <https://arxiv.org/abs/1505.01146v3>
and the source URL is <https://arxiv.org/e-print/1505.01146v3>.
The cited TeX file has SHA256
`36c0e039332223606b7f37e268f5b52ce866aa16dc541faffcc45981db4a6d43`.

Over the perfect field Q, a finite-dimensional algebra of finite
global dimension is smooth; in particular every finite-dimensional
directed algebra is smooth. Smoothness is preserved by derived
Morita equivalence. Equation (7) therefore rules out a derived
Cohn localization of any such finite encoder being derived Morita
equivalent to R or R^op.

More precisely, if an ordinary universal localization B_S is
Morita equivalent to R, B->B_S is not a homological epimorphism.
Thus Tor_i^B(B_S,B_S) is nonzero for some i>0. If one additionally
uses the standard Tor_1-vanishing theorem for ordinary universal
localizations and gldim(B)<=2, this would locate the failure in
Tor_2; that sharpening is not needed or claimed as separately
source-checked here. The source-independent conclusion is the
failure of homological localization and the unavoidable extra
derived homology.

## 8. Consequences and surviving interfaces

Tensoring with a nonzero proper dg coefficient does not remove this
smoothness obstruction. Indeed let E be a dg Q-algebra with nonzero
finite-dimensional total cohomology. If R tensor E were smooth,
restrict its perfect diagonal along

    R^e -> (R tensor E)^e.

Restriction preserves perfects because a free module over the latter
algebra becomes R^e tensor E^e, perfect over R^e by properness of E.
The restricted diagonal is Delta_R tensor E. Over Q the underlying
complex E is a finite direct sum of shifts of Q in the derived
category, with at least one nonzero summand. Thus a shift of Delta_R
is a retract of Delta_R tensor E, proving smoothness of R, contrary
to (7). In particular a nonzero smooth proper universal phantom
coefficient does not make R tensor E a possible smooth localization
target. Its zero K_0 does not affect this diagonal argument.

The exact ordinary H dashv J compression and HJ=Id from the root
source note remain intact on Perf(R). Their one-sided projectivity
does not assert smoothness of R or perfectness of their bimodules.
In particular a finite-dimensional host may still evaluate compact
objects to the Rq_n witnesses without being a derived localization.

A finite quasi-free dg presentation of R may retain a dg lift of
psi, but its nonzero derived presentation homology cannot simply be
discarded. No eventual counit for such a derived lift is proved here.
This note also does not obstruct an encoder with a singular base,
an individual undoubled phantom witness lift, or a return defined
only on an appropriate proper subcategory. It closes the precise
route which replaces the whole smooth encoder localization by the
ordinary Abels group algebra.

No QPA calculations, expanded finite algebra, canonical edits, or
data outputs were made for this proof.

## Canonical implications

Claim73 now records rational nonsmoothness, including persistence under a nonzero proper dg coefficient. The ordinary source cannot replace the entire dg localization of a smooth finite encoder. The [fixed-host individual lifts](2026-10-10-090314-abels-fixed-host-compact-witness-lifts-and-orbit-remainders.md) and the [one-sided return](2026-10-10-090314-abels-one-sided-finite-return-and-retained-tor.md) retain separate, valid interfaces.
