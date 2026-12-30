# Auslander-regular magnitude and monomial branching

Date: 2026-09-12T20:00:23+09:00
Agent: Codex (GPT-6)

The owner authorized exploration of the Auslander-regular algebra formulation
of the finite tau-category problem. This note proves a monomial equality
characterization, identifies the general proposed lower bound algebraically,
and refutes the earlier proposed thinness criterion. Status is proved/agent
except for the explicitly finite computations and open conjecture. No
independent audit or novelty certification is claimed.

## 1. Scope and the invariant

Let Gamma be a basic finite-dimensional algebra over an algebraically closed
field k, Auslander-regular with global dimension at most two. We use this
explicit condition throughout; no convention identifying it with a higher
Auslander algebra of dominant dimension at least three is intended.

Write chi(Gamma) for the magnitude of proj Gamma, equivalently the sum of
the inverse Cartan-matrix entries. This is the magnitude of the algebra
Gamma, not the magnitude of mod Gamma. In particular Gamma need not be
representation-finite. Write

    p(Gamma) = number of indecomposable projective-injective Gamma-modules.

The substantive monomial result is

    chi(Gamma) = p(Gamma) + d(Gamma),                    (1.1)

where d counts quiver vertices with two incoming and two outgoing arrows.
Consequently chi(Gamma)=p(Gamma) holds in the monomial class exactly when
Gamma is a Nakayama algebra, allowing a product of connected Nakayama algebras.
Section 3 proves this as a consequence of Iyama's radical-layer theorem and
Klász's classification of 2-Gorenstein monomial algebras.

## 2. The boundary count is the projective-injective count

Let C=proj Gamma. For an indecomposable projective P with top S, its sink
morphism in C is a projective cover of rad P followed by rad P->P. This
morphism fails to be an epimorphism in C if and only if Hom_Gamma(S,Gamma)
is nonzero: maps P->Gamma annihilating the sink are exactly maps S->Gamma.

Thus the relevant vertices are the simples of grade zero. A grade-zero
simple cannot have projective dimension two, by the strict tau-category
characterization, so all such P are indeed tau-projective.

Auslander regularity implies that I^0(Gamma) is projective. For each simple
S occurring in soc Gamma, I(S) is therefore projective-injective. Conversely
the simple socle of any indecomposable projective-injective occurs in
soc Gamma. This is a bijection. Consequently the previously proposed
boundary count b(C) is exactly p(Gamma).

The resulting general conjecture is

    chi(Gamma) >= p(Gamma).                             (2.1)

It is open in this thread outside the established classes. It specializes
to the original module-category inequality when Gamma is an Auslander
algebra: its projective-injectives correspond to the indecomposable
injectives of the original representation-finite algebra.

There is a useful formula in a faithful hereditary torsionfree realization.
Let Lambda be basic, (T,F) a hereditary torsion pair with Lambda in F, and
suppose F=add G is finite. Let S be the set of simple Lambda-modules in T.
Then

    p(End_Lambda(G)) = n(Lambda)-|S|.                   (2.2)

Indeed F is closed under injective envelopes. The indecomposable injectives
of Lambda belonging to F are exactly I_j with j outside S. Since every
P_j belongs to F,

    Hom_Lambda(G,I_j) = D Hom_Lambda(P_j,G)

identifies these modules with injective as well as projective modules over
End(G). Conversely, if Hom(G,X) is projective-injective, the embedding
X->I(X), with I(X) in F, induces a split embedding of Gamma-projectives.
The equivalence F -> proj Gamma reflects this splitting, so X is injective
over Lambda. This proves (2.2). Opposite endomorphism-ring conventions
transpose the Cartan matrix and give the same magnitude and count.

## 3. Proof of the monomial formula

Assume Gamma=kQ/I is monomial. First, its minimal monomial relations are
quadratic. To see this, apply Iyama's radical-layer exactness to a minimal
simple resolution

    0 -> P_2 --g--> P_1 -> P_0 -> S -> 0.

It gives g(P_2) intersect rad^2(P_1) = g(rad P_2). A monomial relation of
length at least three would give a top generator of a summand of P_2 whose
image under g lies in rad^2(P_1), contradicting this equality and injectivity
of g. The resolution of a monomial simple has one such generator per
minimal relation beginning at its vertex. Thus all minimal relations have
length two. This argument includes cyclic quivers.

Klász's characterization supplies the following restrictions:

1. Every vertex has at most two arrows in and at most two out.
2. Two arrows in occur exactly when two arrows out occur.
3. At such a vertex the arrows can be paired so that the two crossed
   compositions are zero and the two paired compositions are nonzero.

The paired compositions cannot occur inside any minimal relation. Therefore
every arrow has at most one permitted successor and at most one permitted
predecessor. Since Gamma is finite-dimensional and the relations are
quadratic, the directed graph of permitted arrow continuations has no cycle.
Its components are finite paths.

Put c=#isolated vertices, s=#nonisolated sources, t=#vertices with one arrow
in and one out, d=#vertices with two arrows in and two out. The number of
nonisolated sinks is also s, by summing indegrees and outdegrees. Put z for
the number of (1,1) vertices whose length-two composition is zero. If N,a,r
are the numbers of vertices, arrows and minimal relations, then

    N = c+2s+t+d,        a = s+t+2d,        r = z+2d.

The simple resolutions have length at most two, so the Cartan inverse gives

    chi(Gamma) = N-a+r = c+s+z+d.                       (3.1)

It remains to count projective-injectives. A maximal nonzero path begins
either at a source or immediately after a zero composition at a (1,1)
vertex. Conversely these possibilities each give one maximal path. Degree
four vertices cannot be beginnings or ends of a maximal path. Hence there
are s+z nontrivial maximal paths, together with c isolated trivial paths.

The module of each maximal path is both the projective at its beginning
and the injective at its end. Forward and backward extensions are unique
because permitted continuations are unique. Conversely a projective at a
degree-four vertex has two socle summands and is not indecomposable
injective; a projective whose defining path can be extended backwards is
a proper submodule of the corresponding injective. Thus all indecomposable
projective-injectives arise from these maximal paths, once each, and

    p(Gamma) = c+s+z.

Equation (1.1) follows. Finally d=0 means every vertex has at most one arrow
in and one out. A finite-dimensional monomial algebra with this quiver is
Nakayama. Conversely a Nakayama algebra has d=0. This proves the equality
characterization.

This is a new deduction in this thread from an existing classification;
the classification itself and its Nakayama cutting construction are due
to Klász, not this investigation.

## 4. A small counterexample to thinness as an equality criterion

Take the five-vertex quiver

    a --> c <-- b,       c --> d,       c --> e

and kill the paths a->c->e and b->c->d. All other paths allowed by the
quiver survive. The matrix whose rows are the dimensions of the right
projectives in the order a,b,c,d,e is

    C = [1 0 1 1 0]
        [0 1 1 0 1]
        [0 0 1 1 1]
        [0 0 0 1 0]
        [0 0 0 0 1].

The Hom matrix of the projectives is C^t. Its entries are all zero or one,
but chi=5-4+2=3 and p=2. This example refutes thinness of all projective
Hom functions as a sufficient condition for equality. The underlying quiver
is a tree, so passing to its ordinary universal covering quiver does not
remove the obstruction. The earlier equality idea must therefore account
for branching, even without any Hom multiplicity.

Here is a direct all-field verification of Auslander regularity. Denote the
right projectives by P_a,...,P_e and simples by S_a,...,S_e. The nontrivial
simple resolutions are

    0 -> P_e -> P_c -> P_a -> S_a -> 0,
    0 -> P_d -> P_c -> P_b -> S_b -> 0,
    0 -> P_d + P_e -> P_c -> S_c -> 0.

S_d and S_e are projective. Also I_d=P_a and I_e=P_b, and

    0 -> P_c -> P_a + P_b -> I_c -> 0

is exact. It shows pd I_c=1. Minimal injective coresolutions of the remaining
projectives have terms

    0 -> P_c -> I_d + I_e -> I_c -> 0,
    0 -> P_d -> I_d -> I_c -> I_b -> 0,
    0 -> P_e -> I_e -> I_c -> I_a -> 0.

Thus I^0(Gamma) is projective, pd I^1(Gamma)<=1, and global dimension is
two; the Auslander condition follows. The maps are the natural path maps,
with a sign in the difference at c when needed. This works in every field.

The example is also the endomorphism algebra, up to opposite convention,
of the five non-source-simple indecomposables in the A_3 module category
with orientation 1<-2->3. This is the faithful hereditary torsionfree class
whose complementary Serre class is add S_2. All its modules are thin, so
thinness in a faithful realization does not repair the proposed criterion.

Independent coefficient checks using QPA over Q and GF(2) verify the
displayed Hom matrix, simple projective dimensions, projective-injective
flags, and Auslander condition. The program uses QPA's injective-resolution
indexing: M in degree 0, I^j in degree -j-1.

## 5. Further evidence and limitations

### A finite hereditary torsionfree census

The QPA computation covers all orientations of A_4,D_4,D_5,D_6,E_6 over
GF(2). For each orientation it enumerates all indecomposables by AR knitting,
checks the Dynkin positive-root count, computes all Hom spaces and socles,
and considers every Serre class avoiding soc Lambda. These are exactly the
faithful hereditary torsion pairs for that ambient algebra. Each F is selected
by requiring its socle to avoid S. Exact rational inversion computes chi(F).

| Type | Orientations | Torsionfree classes | Equality chi=p | Largest chi-p |
|---|---:|---:|---:|---:|
| A_4 | 8 | 48 | 40 | 1 |
| D_4 | 8 | 46 | 12 | 3 |
| D_5 | 16 | 156 | 24 | 4 |
| D_6 | 32 | 532 | 60 | 6 |
| E_6 | 32 | 528 | 45 | 7 |

All 1,310 cases satisfy (2.1). In 51 cases all modules in F are thin but
chi>p; no case with chi=p and a nonthin module occurred. These are finite
GF(2) observations, not a general theorem or an algebraically closed-field
census. The first ordinary-module magnitude check in every orientation
agrees with the known value h-1.

### Nonmonomial equality examples

For the incidence algebra of any finite distributive lattice of order
dimension at most two, Iyama--Marczinzik's theorem gives Auslander regularity
and global dimension at most two. Its magnitude is one: the zeta matrix has
a weighting supported at the maximum and a coweighting supported at the
minimum. It has exactly one indecomposable projective-injective, namely the
projective at the minimum, which is the injective at the maximum. Every
projective has socle supported at the maximum, so no other one is injective.

These give chi=p=1, including commutative rectangular grids. Consequently
the monomial equality characterization by Nakayama algebras cannot be used
unchanged for nonmonomial algebras.

### Dimension two matters

For the radical-square-zero line algebra k(1->2->3->4)/rad^2, global and
dominant dimension are both three. Its first three injective terms are
projective, followed by I_1=S_1 of projective dimension three; hence it is
Auslander-regular. Its Cartan matrix is I+J with J the upper shift matrix,
so chi=4-3+2-1=2, whereas it has three indecomposable projective-injectives.
Thus (2.1) does not extend to arbitrary Auslander-regular global dimension.

## 6. Sources and evidence files

- Osamu Iyama, *The relationship between homological properties and
  representation theoretic realization of artin algebras*,
  [math/0307392v1](https://arxiv.org/abs/math/0307392v1), local
  `references/items/arxiv/math0307392v1/source/TAU4new.tex`:
  lines 341–349 (Auslander condition), 409–410 (strict characterization),
  568–569 (radical-layer exactness), 575–589 (hereditary torsionfree
  realization), 883–901 (additive functions and the distinguished boundary).
- Viktória Klász, *The Auslander-Gorenstein condition for monomial algebras*,
  [2508.06957v1](https://arxiv.org/abs/2508.06957v1), local
  `references/items/arxiv/2508.06957v1/source/main.tex`, lines 835–871:
  the monomial 2-Gorenstein classification. We read this original source,
  not just its restatement in the later acyclic classification paper.
- Osamu Iyama and René Marczinzik, *Distributive lattices and Auslander
  regular algebras*, [2009.07170v2](https://arxiv.org/abs/2009.07170v2),
  local `references/items/arxiv/2009.07170v2/source/arxiv-source.tex`,
  lines 181–197: Auslander regularity and global dimension of lattice
  incidence algebras.
- [Census program](../../../experiments/magnitude-module-categories/auslander_regular_torsionfree.py)
  and [computation summary](../../../results/magnitude-module-categories/auslander-regular-torsionfree.md).
  Output: `data/magnitude-module-categories/auslander-regular-torsionfree.json`.
- [Counterexample verifier](../../../experiments/magnitude-module-categories/verify_auslander_regular_branch.py).
  Certificate: `data/magnitude-module-categories/auslander-regular-branch-certificate.json`.

## Canonical implications

The proposed lower bound is now stated intrinsically for Gamma using its
projective-injectives. The monomial case is proved with an exact branching
formula and a Nakayama equality characterization. Thinness alone is refuted
as the general equality criterion, including after an ordinary universal
cover in the displayed tree example. The full nonmonomial inequality and
its equality characterization remain open. F1 and the paper are unchanged.
