# The exact cutoff and self-Ext of all higher translates

Date: 2026-09-10T19:12:01+09:00
Agent: /root/fresh_nakayama_route
Status: proved/agent, using the source-matched higher AR duality; all five sections independently audited in full by /root/fresh_arc_route
Scope: finite-dimensional algebras over any field; no finite self-injective-dimension assumption until Section 4

Let B be a nonzero finite LEFT module over A with

    Hom_A(B,A)=Ext_A^i(B,A)=0 for all i>0.

For the indecomposability statements assume further that
Delta=End_A(B) is a division ring. Fix a minimal left projective
resolution with terms P_j and put Y_j=Omega^j B. Its entire dual
complex is exact:

    0 -> P_0* -> P_1* -> P_2* -> ...,
    P*=Hom_A(P,A).

The previous transpose proof establishes that the actual right modules
Q_j=coker(P_j*->P_(j+1)*) are projective-free, have pd j+1, and satisfy
Omega Q_(j+1)=Q_j. Transposing their minimal presentations gives
Tr Q_j=Y_j as an actual module. Under the brick assumption they and
the Y_j are indecomposable. Use [the transpose proof](2026-09-10-174907-self-extensions-and-the-transpose-chain-of-an-orthogonal-brick.md),
Section 2, and [its ordinary AR refinement](2026-09-10-183117-ordinary-ar-constraints-of-the-orthogonal-transpose-chain.md),
Section 1.

## 1. All inverse higher translates and their exact domain cutoff

For n>=1 set

    Z_n=tau_n B=D Tr Omega^(n-1)B=DQ_(n-1).

Then Z_n has no injective summand and id_A Z_n=n. For every m>=1,
the ACTUAL inverse-translate calculation is

    tau_m^- Z_n = Y_(n-m)             if 1<=m<=n,
                = 0                  if m>n.             (1)

Indeed tau_m^- Z_n=Tr Omega^(m-1)Q_(n-1). The successive actual
syzygies are Q_(n-2),...,Q_0; the next one is the projective P_0*.
Its transpose is zero, and the later syzygies are zero. In particular
tau_n^-Z_n=B as an ordinary module, not just a stable representative.

Write

    X_r={X:Ext_A^i(X,A)=0 for 1<=i<=r},
    Ycat_r={Z:Ext_A^i(DA,Z)=0 for 1<=i<=r}.

The different symbol Ycat distinguishes this category from the actual
syzygy Y_j. Iyama's higher AR equivalences apply to B in X_(n-1)
and send it to Z_n in Ycat_(n-1). Section 2 shows that Z_n does
NOT belong to Ycat_n. Thus the zero in (1) for m>n is outside
the domain where the inverse equivalence could be used to recover B.

## 2. The actual injective resolution retains B in its top DA-Ext

Dualize the finite minimal projective resolution of Q_(n-1). With
nu P=D(P*) this gives the actual minimal LEFT injective resolution

    0 -> Z_n -> nu P_n -> nu P_(n-1) -> ... -> nu P_0 -> 0.
                                                               (2)

On finite injectives the inverse Nakayama equivalence is
Hom_A(DA,-), and Hom_A(DA,nu P_j)=P_j naturally. Applying it to
(2) gives the ACTUAL complex

    L_n=RHom_A(DA,Z_n)=[P_n -> P_(n-1) -> ... -> P_0],    (3)

in cohomological degrees 0 through n, with the original resolution
differentials. This identification respects the left A action from
the right A action on the source DA. One can check it directly by
dualizing a map DA->D(P_j*): the resulting map P_j*->A identifies
with an element of P_j, and precomposition with right multiplication
on DA becomes left multiplication on that regular target.

Consequently

    Hom_A(DA,Z_n)=Y_(n+1),
    Ext_A^n(DA,Z_n)=B,
    Ext_A^i(DA,Z_n)=0 for every positive i!=n.            (4)

The equality in degree n is an equality of the actual left A modules
with this source action. It proves the strict membership
Z_n in Ycat_(n-1) minus Ycat_n, without a finite-id assumption.
Under the brick assumption these are indecomposable noninjective
witnesses at every level, with costable endomorphism division ring
Delta. The strictness remains after quotienting maps through
injectives: positive Ext from DA annihilates that ideal and detects
the nonzero top in (4).

There is also a nonzero connecting class in the ordinary truncation
triangle of (3):

    Y_(n+1) -> L_n -> B[-n] -> Y_(n+1)[1].               (5)

Its last arrow is, up to the conventional sign, the Yoneda class of
the minimal resolution prefix

    0 -> Y_(n+1) -> P_n -> ... -> P_0 -> B -> 0.

Under dimension shifting it is the class of the minimal cover of
Y_n, hence the identity of Y_(n+1) in its stable endomorphism ring.
It is nonzero because Y_n is nonprojective. Thus L_n is not the
direct sum of its two cohomology modules. This is the actual
coherence retained by the entire inverse-translate calculation.

The exact sequences 0->Z_(n+1)->nu P_(n+1)->Z_n->0 give the
compatible triangles

    L_(n+1) -> P_(n+1) -> L_n -> L_(n+1)[1].

Their positive-cohomology connecting maps identify the copy of B
in degree n of L_n with the copy in degree n+1 of L_(n+1).
They move the same nonzero defect to the next degree; they do not
eliminate it.

## 3. The whole positive self-Ext profile and its top defect

Higher AR duality in its two directions, using tau_n^-Z_n=B, gives

    Ext_A^p(Z_n,Z_n)=Ext_A^p(B,B)       for 1<=p<n.       (6)

Both sides identify with D Ext_A^(n-p)(B,Z_n). Thus a self-extension
already present in B survives in every higher translate whose index
exceeds that degree.

At the top degree, the endpoint formula and Hom_A(B,A)=0 give

    Ext_A^n(Z_n,Z_n)
       =D Hom_A(B,Z_n)
       =Q_(n-1) tensor_A B
       =coker[Hom_A(P_(n-1),B) -> Hom_A(P_n,B)].          (7)

These are natural vector-space identities. The stable Hom in the
higher AR endpoint becomes ordinary Hom because every map from B
through a projective is zero. The last equality is the actual tensor
of the defining cokernel of Q_(n-1), using P_j* tensor B=Hom(P_j,B).
All self-Ext above n is zero by id_A Z_n=n.

In particular the top term in (7) is not generally Ext_A^n(B,B).
Restriction to Y_(n+1) inside P_n supplies the exact sequence

    0 -> Ext_A^n(B,B) -> Ext_A^n(Z_n,Z_n)
      -> Hom_A(Y_(n+1),B) -> Ext_A^(n+1)(B,B) -> 0.      (8)

Indeed the incoming maps in (7) restrict to zero; the kernel and
cokernel of the resulting restriction are precisely the two stated
Ext groups from the original projective resolution. If B happened
to be fully self-orthogonal, (8) would identify the remaining top
term with ORDINARY Hom_A(Y_(n+1),B). Its stable quotient would
vanish, but its projective-factor maps have not been proved zero.

There is a concrete necessary support condition for vanishing in
(7). Minimality sends each incoming map P_n->P_(n-1)->B into rad B.
Since P_n is projective, passing to the top gives an epimorphism

    Ext_A^n(Z_n,Z_n) -> Hom_A(P_n,B/rad B).              (9)

Therefore any overlap between the simple types in top P_n and
top B forces a nonzero top self-extension of Z_n. This bound is
valid over nonsplit fields as stated, without numerical assumptions
on the simple endomorphism division rings.

The full regular-orthogonality hypothesis has not been shown to
force such a support return for a specified n, or infinitely often.
Finite many simple types guarantees recurrence of some label in an
infinite resolution, but not its occurrence in the original top B.
No corner injective-dimension assertion or additional conjecture is
used to bridge that gap. Formulas (6)--(9) identify the exact failure
of assuming that finite-injective translates are automatically
self-orthogonal.

## 4. What a finite left injective-dimension bound actually changes

Now suppose id(_A A)=d<infinity, with no restriction to d<=2.
For every n>=d+1 the source category X_(n-1) has stabilized to

    P={X:Ext_A^i(X,A)=0 for all i>0}.

Nevertheless (4) forces the target filtration Ycat_0,Ycat_1,...
to be strictly descending at every level, even costably. The higher
AR equivalences identify the same stable category of P with each
costable Ycat_(n-1) once n>=d+1. This supplies equivalences with
nested proper subcategories, not equality of those subcategories.

Under these equivalences the inclusion of costable Ycat_n into
costable Ycat_(n-1) corresponds to syzygy on stable P, since
tau_(n+1)=tau_n Omega. The essential image of that syzygy functor
does not contain the nonzero B: a stable isomorphism to a syzygy
would make the projective-free B a summand of a module embedded in
a finite projective, contradicting Hom_A(B,A)=0. Thus the proper
inclusions are compatible with the actual non-surjectivity of
syzygy, not a categorical contradiction.

The middle modules in (2) are LEFT injectives nu P_j. The assumption
id(_A A)=d does not bound their left projective dimensions; that
would require the missing opposite self-injective-dimension input.
Nor does it bound the finite left injective dimensions n of the
Z_n. Consequently the finite-id hypothesis supplies no termination
of (2), no finite higher-translate orbit, and no vanishing in (7).

## 5. Sources, proof scope, and stopping point

The local catalog was checked by the versioned source identifier.
The exact primary source used is Osamu Iyama, *Higher-dimensional
Auslander--Reiten theory on maximal orthogonal subcategories*,
Advances in Mathematics 210 (2007), 22--50,
[arXiv:math/0407052v3](https://arxiv.org/abs/math/0407052v3).
I read the local source
`references/items/arxiv/math-0407052v3/source/arxiv-source.tex`,
lines 314--341 (categories and stable syzygy/transpose equivalences),
366--399 (Artin-algebra inverse equivalences), and 409--420
(higher AR duality). The exact left-module statements and second
proof at
`references/items/arxiv/1608.04179v2/source/arxiv-source.tex`,
lines 851--905, were also read. These source matches were already
established in the canonical higher-AR comparison; no acquisition
or new classification theorem is needed here.

The new output is the actual all-n inverse cutoff, the two-cohomology
DA-dual complex with its nonzero canonical connecting class, and the
full self-Ext profile (6)--(9). The ordinary cross-Ext matrices are
not being asserted as a new result. The argument proves no SNC,
GSC, FDC, or self-orthogonality conclusion for B.

The ARC agent independently read all five sections and requested no
correction. The lead proposed the top-self-Ext discriminator and
subsequently checked the complete proof, including the inverse cutoff,
the canonical source action and the nonzero connecting class.

## Canonical implications

This strengthens the all-degree description attached to claim 111.
Higher translates retain the original earlier self-Ext and have a
separate ordinary-Hom defect at the final injective degree. Stabilization
of the source perpendicular category does not stabilize its nested
higher-AR images. These identities supply no contradiction by themselves.
