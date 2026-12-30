# Canonical localization and the cosyzygy inverse limit

Date: 2026-09-09T19:25:36+09:00
Agent: /root/fresh_gsc_route, with the positive-degree sharpening by /root; finalized by /root
Status: proved/agent; independently audited by /root, /root/fresh_arc_route and /root/fresh_nakayama_route; no GSC resolution

Let A be a finite-dimensional algebra over an arbitrary field k. All modules
in the construction are right A-modules. Put D=Hom_k(-,k) and

    T=DA,  n=pd(T_A)=id(_A A)<infinity,
    F=- tensor_A^L T,  G=RHom_A(T,-).

The canonical left A-action on T identifies A with End_A(T). This is the
action used in F and on the right A-complex G(X): a acts on a map by
precomposition with left multiplication by a on T. In particular these
functors are adjoint endofunctors of D(Mod-A), not functors with an
unspecified derived-equivalent coefficient algebra.

## 1. Localization and exact scope of extended Serre duality

The right module T is a compact exceptional object. The unit of F dashv G
is an isomorphism on A, by the canonical End_A(T)=A action and the
injectivity of T. Both GF and the identity preserve coproducts (G does so
because T is compact), so the unit is an isomorphism on all D(Mod-A).
Thus F is fully faithful, and its image is Loc(T).

Define L by the counit triangle

    FG(A) --> A --> L --> FG(A)[1].                       (1)

Then G(L)=0. Write K=ker G=T^perp; this is RIGHT orthogonality,
Hom(T,L[i])=0 in every degree. Every object of Loc(T) is left orthogonal
to every object of K, including all shifts.

For a perfect right complex P and an arbitrary, possibly unbounded right
complex W there is a natural isomorphism of k-complexes

    RHom_A(W,F(P)) = D RHom_A(P,W).                       (2)

To justify the unbounded scope, choose a bounded complex of finite
projectives representing P. Then F(P) is represented by the bounded
complex of finite injectives D Hom_A(P,A). It is K-injective. The ordinary
tensor-Hom identity proves (2) degree by degree; the boundedness of P
makes all relevant sums finite. No finite-dimensionality of W, exchange
of an infinite direct sum and product, or compactness of W is required.
The dual D reverses cohomological degrees.

In particular, if W belongs to K and I is a finite injective right module,
then I is perfect because I belongs to add(T), and (2) gives

    RHom_A(W,F(I))=0.                                    (3)

## 2. The actual inverse system

Let C_0=A and choose the minimal right injective coresolution

    0 --> C_j --> I_j --> C_(j+1) --> 0.

Each C_j is finite and perfect. Rotating and shifting its exact triangle
gives

    C_(j+1)[-j-1] --> C_j[-j] --> I_j[-j] --> ... .

Applying F defines an INVERSE system

    Y_j=F(C_j)[-j],
    Y_(j+1) --> Y_j --> F(I_j)[-j] --> ... .              (4)

There is no direct-system argument here. F is not assumed to commute
with homotopy inverse limits.

Since pd I_j<=n, the last term in (4) has cohomology only in

    [j-n,j].                                             (5)

For every fixed integer d, the transition maps on H^d(Y_j) therefore
are isomorphisms once j>d+n. The spaces are finite-dimensional. Define

    Y=holim_j Y_j.

The Milnor exact sequence and eventual constancy identify

    H^d(Y)=the eventual value of H^d(Y_j),                 (6)

so all these cohomology spaces are finite-dimensional. Products of
modules are exact, as used in the usual Milnor sequence here.

Because G is a right adjoint it preserves homotopy inverse limits, and
the natural identity GF=Id identifies

    G(Y)=holim_j C_j[-j]=0.                               (7)

Indeed C_j[-j] has cohomology only in degree j, so the inverse systems of
its fixed-degree cohomology are eventually zero, as are their lim-one
terms. Thus Y belongs to K.

## 3. Identification with the k-dual of the localization

Let W be any object of K. Equations (3)--(4) show that every transition

    RHom_A(W,Y_(j+1)) --> RHom_A(W,Y_j)

is an isomorphism. RHom_A(W,-) preserves products and homotopy inverse
limits, without any compactness assumption on W. Since Y_0=F(A)=T,
one obtains naturally

    RHom_A(W,Y)=RHom_A(W,T).                             (8)

Now set W=L. Applying RHom_A(-,Y) to (1), and using Y in K and FG(A)
in Loc(T), gives

    RHom_A(L,Y)=RHom_A(A,Y).

The latter is the underlying k-complex of Y. On the other hand, (2)
with P=A gives RHom_A(L,T)=D RHom_A(A,L). Therefore (8) proves

    underlying_k Y = D(underlying_k L).                  (9)

This is an isomorphism of k-complexes. It is not asserted to identify
right A-module structures: the ordinary vector-space dual of a right
A-module is a LEFT A-module.

Combining (2), (6), and (9), for every integer q and every sufficiently
large j one obtains a natural vector-space identification

    H^q(L) = Ext_A^(j+q)(C_j,A).                         (10)

More precisely, (10) uses the stabilized Ext group under the connecting
isomorphisms induced by the injective coresolution. Double k-duality
is harmless because each stabilized group is finite-dimensional.
For j+q>n the usual long exact sequence already makes these Ext maps
isomorphisms. Formula (10) does not assert vanishing when j+q is large:
the modules C_j change with j and their projective dimensions can grow.

There is a uniform finite threshold for the entire positive part. If
q>0 and j>=n, the cone in (4) belongs to D^(>=0), so its cohomology
vanishes in both degrees -q-1 and -q. Thus every transition is already
an isomorphism in degree -q starting at j=n. Consequently

    H^q(L) = Ext_A^(n+q)(C_n,A)   for every q>0.          (10a)

These are natural identifications of underlying k-vector spaces. The
formula holds under finite pd(T_A)=n, without assuming a counterexample.
It identifies all positive cohomology from one fixed finite cosyzygy,
and not just its highest nonzero degree. Dimension shifting in the
second variable along the injective coresolution also identifies its
right-hand side with Ext_A^q(C_n,C_n) for q>0.

The threshold (10a) was supplied by /root and independently checked by
/root/fresh_gsc_route and /root/fresh_nakayama_route from the two adjacent
degrees in the long exact cohomology sequence. No homotopy-limit
interchange is added to the argument.

## 4. The exact top degree in a hypothetical GSC counterexample

The canonical staircase theorem, GSC claim 13 and the note
`threads/gorenstein-symmetry-proof/notes/2026-09-09-020650-canonical-tilting-completion-excludes-the-equality-staircase.md`,
Sections 1--2, says that if id(A_A) is infinite then n>=2 and a fixed
c in {1,...,n-1} satisfies

    pd C_j=j+c   for every j>=n.                         (11)

This uses a genuine canonical tilting completion to exclude c<=0;
it does not rely on a generic full-rank presilting argument.

For such j, extended Serre duality shows

    supp H*(Y_j) is contained in [-c,j],
    H^(-c)(Y_j)=D Ext_A^(j+c)(C_j,A) !=0.

The nonvanishing is the standard top-Ext detection of the projective
dimension of a nonzero finite module of finite projective dimension.
The lowest group is already unchanged by all transitions with j>=n,
by (5), since c>=1. Equations (6) and (9) therefore prove the exact formula

    inf H*(Y)=-c,       sup H*(L)=c.                     (12)

Conversely, if id(A_A) is finite, the two finite injective dimensions
agree and the coresolution terminates. Thus Y=0 and (9) gives L=0.
Equivalently, the finite coresolution puts A in thick(T), so F is dense.

Combining (10a) with the following equivalences also shows that C_n is
self-orthogonal exactly when the right self-injective dimension is finite.
In a counterexample its greatest nonzero positive self-Ext degree is
pd C_n-n=c. Consequently, under finite id(_A A),

    id(A_A)<infinity
        iff L=0
        iff H^q(L)=0 for every q>0.                      (13)

For n=0 or 1 symmetry is already known by the canonical staircase
argument (and the elementary n=0 self-injectivity argument). The last
equivalence is asserted for these cases as well, since L=0 there.

## 5. Comparison with the prior degree-two tensor criterion

The complex G(A) has cohomology in degrees 0,...,n. The left-derived
tensor F is right t-exact, so FG(A) belongs to D^(<=n), and (1) gives
L in D^(<=n-1) for n>=1. This is only an upper bound: the left A-module
T may have infinite projective dimension, so tensoring can give a
negative cohomology tail of unbounded length.

At n=2, (12) forces sup L=1 in every hypothetical counterexample. The
top cohomology of the derived tensor is

    H^1(L)=H^2(FG(A))=Ext_A^2(T,A) tensor_A T,             (14)

where Ext carries its SOURCE right A-action and T carries its canonical
left A-action. Equation (14) and (13) recover the exact tensor criterion
already proved in Section 3 of the cited 02:06 canonical note. That
criterion is NOT a new claim of this note.

The new identified structure is the inverse-limit realization (9)--(10)
and its all-n exact top degree (12). It places the numerical staircase
inside the actual canonical localization. It supplies no proof that the
positive cohomology vanishes.

## 6. The amplitude obstruction remains

In a counterexample Y is a nonzero object of K intersect D^+(A), with
finite-dimensional cohomology and inf=-c. This is compatible with
Rickard's criterion that K intersect D^+(A)=0 is equivalent to the big
finitistic dimension conjecture for right A. The inverse limit exhibits
the obstruction explicitly; it does not remove it.

The exact source is Jeremy Rickard, *Unbounded derived categories and
the finitistic dimension conjecture*, arXiv:1804.09801v1, local
`references/items/arxiv/1804.09801v1/source/injgen.tex`, lines 561--577;
the right-module convention is used throughout that source. The current
agent directly rechecked the definition and theorem, as well as the
proof through line 625.

The localization L is bounded above but has not been shown bounded
below. Dually Y is bounded below but has not been shown bounded above.
Neither F commuting with all products nor truncation closure of per(A)
has been used or established. Such an extra assertion would address the
missing opposite-side projective dimension, rather than follow from
the finite projective dimension already assumed.

No source novelty, no GSC counterexample, and no full conjecture
resolution is asserted. All constructions work over every field, so
finite-field arithmetic does not add a step to this proof.

## 7. Independent audit scope

/root/fresh_arc_route read the complete frozen Sections 1--5 and checked
the unbounded Serre identity, coproduct argument for GF=Id, all support
and shift formulas, the absence of a lim-one defect, preservation of
homotopy inverse limits by G and RHom, finite-dimensional double
duality, and the source action in (14). No correction was requested.
The external Rickard statement in Section 6 was not part of that source
audit and is not used in proving the new formulas.

/root/fresh_nakayama_route independently audited the complete final argument,
including (10a), the dimension shift to Ext^q(C_n,C_n), both n=0 and n=1
boundary cases, and the Rickard source through line 625. Root checked the
full proof and the module-side and shift conventions. No correction was
needed in those audits.

## Canonical implications

GSC claim 13 is strengthened by the all-degree localization identity and its
exact positive top degree. The canonical staircase, the actual dual module,
and the derived counit now describe the same surviving defect. Its vanishing
has not been proved. The general Gorenstein symmetry conjecture and the
classical campaign remain open at their stated scopes.
