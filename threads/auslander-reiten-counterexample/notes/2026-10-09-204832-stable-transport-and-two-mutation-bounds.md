# Stable transport of the triangular construction and two dimension bounds

Date: 2026-10-09T20:48:32+09:00
Agent: /root
Status: proved/agent; the specified finite mutation data are verified-computationally over Q

The best established ARC dimension remains 9688. Stable equivalence gives a
valid way to transport the connecting bimodule to a different selfinjective
core, even when the corresponding proposed tilting complex over the whole
triangular algebra fails. However, the two core mutations with the most
attractive earlier Euler totals do not themselves meet the target below 5000.
Their transported triangular algebras have dimensions at least 5152 and 9232,
respectively. These are bounds before any subsequent corner or relative
quotient; they are not lower bounds for all counterexamples or all mutations.

The proof and the new transport argument have constructing-agent provenance.
They have not been independently audited or owner-checked. The finite
[certificate](../../../results/auslander-reiten-counterexample/stable-transport-bounds.md)
contains the small modules, approximation maps and scalar inequalities used
below. It does not contain the final connecting bimodule or a new ARC pair.

## 1. Transport through a stable equivalence of Morita type

Here use left modules. Let A and B be finite-dimensional selfinjective
algebras. Suppose the bimodules P, of type B–A, and Q, of type A–B, are
projective separately on both sides and induce mutually inverse stable
equivalences. In particular assume

    Q tensor_B P = A direct-sum an A-bimodule projective,
    P tensor_A Q = B direct-sum a B-bimodule projective.

Let F be a side-projective A-bimodule and X a nonprojective A-module.
Suppose the triangular construction from v:X→F tensor_A X is an ARC
witness, using the pushout along an injection of X into an A-injective.
Put

    W=P tensor_A F tensor_A Q,       X'=P tensor_A X.

Remove projective bimodule summands from W and projective summands from X',
and transport v to a stable morphism X'→W tensor_B X'. Choose an actual
representative and form the same pushout construction over B. This again
gives a nonprojective Gorenstein-projective ARC module over the triangular
algebra with diagonal B and connecting bimodule W.

Indeed W remains projective on both sides. The stable equivalence identifies
W X' with P F X and respects suspension and composition. It therefore
identifies all the spaces and maps in the triangular comparison

    Delta^a : stableHom(X,X[a])² → stableHom(X,FX[a]).

The complete self-Ext comparison has the same kernels and cokernels. Its
positive-degree vanishing is unchanged. Side projectivity makes the
constructed complete resolution totally acyclic, so regular Ext vanishes
as well. The upper stable component X' is nonzero, proving nonprojectivity.
Removing projective bimodule summands has the same harmless effect on this
comparison as in the existing compression argument.

This constructs another triangular algebra; it does not assert a derived
equivalence between the two triangular algebras. Thus the shifted-Hom
obstruction in the
[earlier mutation test](2026-10-09-174708-arc-five-thousand-reduction-obstructions.md)
does not exclude this operation.

Derived equivalences of selfinjective algebras supply the required
bimodules. The source is Rickard, *Derived equivalences as derived functors*,
J. London Math. Soc. (2) 43 (1991), 37–48, Corollary 5.5, printed page 48;
the local checked derivative is
`references/derived/text/rickard-1991-derived-functors.txt`, lines 564–602.
Its truncated two-sided tilting complexes have side-projective remaining
terms, and their tensor products agree with the regular bimodules modulo
projective bimodules. The ARC preservation above is the present consequence
of that construction and the existing triangular comparison.

## 2. The two rational core mutations

The rest of the note uses right modules, matching QPA. Let E be the rational
200-dimensional core and V the kernel in

    0→V→F→U_2 direct-sum U_4→0,       dim V=10496.

Vertices are 0=ee, 1=ef, 2=fe, 3=ff. Write P_i=e_i E and S_i for the
projective and simple right modules. The known Cartan matrix is

    G=[[32,16,16,8],
       [16,16, 8,8],
       [16, 8,16,8],
       [ 8, 8, 8,8]].

For j=3 or j=0, let U be all vertices except j. Choose minimal left
add(P_j)-approximations f_i:P_i→P_j^m for i in U. The rational calculation
gives m=2 when j=3 and m=1 when j=0. Use the complex

    T_i=[P_i --f_i→ P_j^m] in cohomological degrees 0,1,
    T_j=P_j[-1],       T=direct-sum_i T_i.

The construction is the mutation of Dugas, *Tilting mutation of weakly
symmetric algebras and stable equivalence*, arXiv:1110.1679v2, Section 2;
the checked local source is
`references/items/arxiv/1110.1679v2/source/arxiv-source.tex`, lines 138–175.
That paper assumes an algebraically closed field. The following direct
argument supplies the needed rational case rather than importing that
assumption silently.

The certificate verifies ker(f_i)e_j=0 and that im(f_i) is essential in
P_j^m. Since P_j is injective with simple socle S_j, every map P_i→P_j
kills ker(f_i) and extends from im(f_i); hence f_i is an approximation.
Essentiality makes it minimal. Positive shifted maps between the T_i are
null-homotopic by the approximation property. A negative shifted map has
components from add(P_j) into ker(f_i), which vanish because ker(f_i)e_j=0.
Larger shifts vanish by the two-term support. The triangles of the f_i and
the summand P_j[-1] generate every projective. Thus T is tilting over Q.
Minimality and the distinct degree-zero projectives make its four summands
pairwise nonisomorphic indecomposables. Their residue endomorphism fields
are Q. Since the Nakayama functor fixes the P_i and preserves minimal
approximations, it fixes each T_i. Consequently

    E'=End_(K^b(proj E))(T)

is split basic and weakly symmetric, with the same vertex labels.

Let M_j be the submodule of P_j generated by (rad P_j)e_j, and let
Q_j=P_j/M_j. The computed data are

| j | dimvec M_j | dimvec Q_j | dim E' | projective dimensions of E' |
|---|---|---|---:|---|
| 3 | (6,6,6,7) | (2,2,2,1) | 200 | (72,48,48,32) |
| 0 | (31,15,15,7) | (1,1,1,1) | 280 | (88,56,56,80) |

For each i in U, Hom_E(f_i,Q_j) is an isomorphism between m-dimensional
spaces, also checked by QPA. Since Q_j has only one composition factor
among the complementary vertices, the derived equivalence

    Psi=RHom_E(T,−):D^b(mod E)→D^b(mod E')

sends S_i to S'_i for i in U and sends Q_j[-1] to S'_j. Its inverse
therefore sends the simples stably to S_i (i in U) and M_j (i=j).
This recovers the relevant instance of Okuyama's description directly.

The Cartan matrix G' is obtained by the integral change of basis
[T_i]=[P_i]−m[P_j], [T_j]=−[P_j]. For j=3 it equals G. For j=0 it is

    G'=[[32,16,16,24],
        [16,16, 8,16],
        [16, 8,16,16],
        [24,16,16,24]].

These are dimensions of actual tilting endomorphism algebras. This does
not turn any earlier Euler calculation for F into its transported dimension.

## 3. A finite representative for the inverse stable functor

Let Y be an E-module with dimension vector d. The object Psi(Y) has
cohomology only in degrees −1 and 0. Its Euler dimension vector is

    chi_i=d_i−m d_j for i≠j,       chi_j=−d_j.

Put h=dim Hom_E(Q_j,Y). The socle of H^(-1)Psi(Y) consists of h copies
of S'_j and no other simples. To see this, maps from S'_i to that
cohomology are maps S'_i→Psi(Y)[−1] in the derived category. For i≠j
they identify with Hom_D(E)(S_i,Y[-1])=0. For i=j they identify with
Hom_D(E)(Q_j[-1],Y[-1])=Hom_E(Q_j,Y).

Embed H^(-1)Psi(Y) in its injective envelope (P'_j)^h. The extension
class describing the two cohomology groups then represents Psi(Y) by

    [(P'_j)^h → N_Y] in degrees −1,0,
    dimvec N_Y = chi + h G'_(j,−).                     (1)

Explicitly, pushing its degree-two extension class through the injective
envelope gives a module N_Y fitting a four-term exact sequence with
end terms H^(-1) and H^0. Since E' is selfinjective, N_Y represents the
stable image of Y. It may have projective summands. Equation (1) is an
actual dimension vector of a representative, not a declaration that the
representative is projective-free.

The projective-free image Y' has socle multiplicities

    dim stableHom_E(Phi(S'_l),Y),

where Phi is the inverse stable functor. Maps from a simple to a
projective-free module over a selfinjective algebra cannot factor
nontrivially through projectives: a map out of an indecomposable projective
that is nonzero on its essential socle would split off that projective.
Thus these stable Hom dimensions really give the ordinary socle of Y'.

## 4. Lower bounds for the transported connecting bimodule

Write G_i=S_i tensor_E V. Their certified dimensions and socles are

    dimvec G_0=(2,2,2,2),        soc G_0=(0,0,0,1),
    dimvec G_1=(16,14,16,14),    soc G_1=(0,0,1,2),
    dimvec G_2=(16,16,14,14),    soc G_2=(0,1,0,2),
    dimvec G_3=(48,32,32,18),    soc G_3=(1,2,2,0).

Only rows i in U are needed: their transformed kernel rows have stable
class Psi(G_i). Remove projective bimodule summands from the transported
kernel, obtaining V'. Its simple tensor rows are projective-free by the
existing projective-summand lemma. Apply (1) and subtract all arithmetically
possible projective dimension vectors, retaining the indicated socle lower
bounds. QPA supplies the Hom inputs; the remaining enumeration is exact
integer arithmetic.

| j | row i | h | dimvec N_(G_i) | socle lower bound | lower bound on dim(S'_i tensor V') |
|---|---:|---:|---|---|---:|
| 3 | 0 | 1 | (6,6,6,6) | (0,0,0,2) | 24 |
| 3 | 1 | 4 | (20,18,20,18) | (0,0,1,5) | 28 |
| 3 | 2 | 4 | (20,20,18,18) | (0,1,0,5) | 28 |
| 0 | 1 | 2 | (48,30,32,46) | (0,0,1,2) | 44 |
| 0 | 2 | 2 | (48,32,30,46) | (0,1,0,2) | 44 |
| 0 | 3 | 3 | (48,32,32,42) | (0,2,2,0) | 42 |

In the first three rows the last socle component uses the computed
stable Hom from M_3. In the last three rows the changed simple at vertex
zero is simply omitted, giving a weaker but sufficient lower bound.

The branch bimodules U_H also transport. Scaling the dual ideal fixes
each S_i and preserves M_j, so the transported stable autoequivalence
fixes all the new simples. Its projective-free side-projective bimodule
therefore has simple tensor rows S'_i. By the projective-summand lemma
these are actual simple rows, so the bimodule is left regular. Since G'
is invertible, its right projective multiplicity matrix is also the
identity. Its right action on a left regular module is thus faithful and
identifies it with an automorphism twist of E', fixing the simples.

Consequently the transported stable triangle can be represented by an
actual side-projective extension

    0→V'→F_0→U'_2 direct-sum U'_4→0,
    0→S'_i tensor V'→S'_i tensor F_0→(S'_i)^2→0.       (2)

For each row in the table, the socle of S'_i tensor V' has no S'_i:
i is an unchanged simple and soc G_i has zero i-component. A projective
summand of the middle term of (2) must map nontrivially to (S'_i)^2,
so must be P'_i. Its simple socle S'_i lies in its radical and would
embed in the kernel, a contradiction. Thus the middle row is already
projective-free, and its dimension is the kernel-row dimension plus two.
Removing projective bimodule summands from F_0 cannot change these rows.

Finally, for a left-projective E'-bimodule W,

    dim W=sum_i (dim E'e_i) dim(S'_i tensor W).

The Cartan matrices are symmetric, so the listed right projective
dimensions are also these left projective dimensions. Ignoring the remaining
nonnegative row gives

    j=3: dim Lambda' ≥ 400 + 72·26 + 48·30 + 48·30 = 5152,
    j=0: dim Lambda' ≥ 560 + 56·46 + 56·46 + 80·44 = 9232.

Both bounds hold for every normalized branch extension transported in
this way. Neither claims an exact transported dimension or a minimum
after further modifications.

## Canonical implications

Stable transport is a valid additional minimization mechanism; failure of
the proposed full triangular tilting complex does not invalidate it. The two
specified single-complement mutations nevertheless fail the raw triangular
target below 5000 by the new bounds. Other mutations, subsequent equivariant
corners, relative quotients, and other cores remain open. The standing
9688-dimensional ARC pair and its evidence level are unchanged.
