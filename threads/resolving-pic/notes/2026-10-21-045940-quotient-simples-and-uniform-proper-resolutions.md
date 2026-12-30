# Quotient simples and uniform proper resolutions for a fixed finite generator

Date: 2026-10-21T04:59:40+09:00
Agent: /root/tensor_goodness
Status: proved/agent; not independently audited or owner-checked.
Scope: arbitrary Artin algebras; no novelty claim.

## The fixed-generator equivalence

Let A be an Artin algebra, let C be a resolving subcategory of mod A,
and let E be a finite module in C with A in add E. Assume that there
is an integer d>=0 such that every X in C has an ordinary add E-resolution

    0 -> E_d -> ... -> E_0 -> X -> 0,

with every E_j in add E. Shorter resolutions are allowed. No exactness
after applying Hom_A(E,-) is assumed.

Choose E basic, put Gamma=End_A(E)^op, and let e be the sum of the
primitive idempotents corresponding to the ambient indecomposable
projectives. Write

    Sigma=Gamma/Gamma e Gamma,       H=Hom_A(E,-).

A proper add E-resolution is an ordinary resolution which remains
exact after applying H. The following conditions are equivalent:

1. Every simple Sigma-module has finite projective dimension over Gamma.
2. Every X in C has a finite proper add E-resolution.
3. There is a uniform finite bound on the lengths of proper add E-resolutions
   of all X in C.

The quantitative implications are as follows.

* If the Gamma-projective dimensions of the simple Sigma-modules are
  at most r, then every X in C has a proper add E-resolution of length
  at most r+d. If Sigma=0, one may set r=0.
* If all X in C have proper add E-resolution dimension at most q, then
  every simple Sigma-module has Gamma-projective dimension at most q+2.

The bound r+d is convenient and not claimed optimal. No complete pair,
relative injective generator, or AR conflations in C are needed for this
equivalence. [The Loewy-generator theorem](2026-10-21-043127-loewy-ordinary-resolution-generators.md)
supplies the required ordinary bound in the contravariantly finite resolving
setting; that existence theorem is used
as established input when applying the equivalence, without auditing it.

The equivalence concerns this particular E. It is not an assertion that
one can always choose an E satisfying these conditions.

## Projective dimension of H(X) equals proper E-resolution dimension

We first record the construction that permits passage back from
Gamma-modules to A-modules.

The functor H restricts to an equivalence

    add E -> proj Gamma.

For Y in add E and any A-module X, the usual representable-functor
identification gives

    Hom_Gamma(H(Y),H(X)) = Hom_A(Y,X).                    (1)

Moreover, H detects whether a map of A-modules is an isomorphism or
an epimorphism: since A belongs to add E, the corresponding assertion
can be tested after applying Hom_A(A,-).

In particular, if H(X) is Gamma-projective, then X belongs to add E.
Choose Y in add E and an isomorphism H(Y)->H(X). By (1) it is H(f)
for a map f:Y->X. Since H(f) is an isomorphism, f is an isomorphism.

Now take a projective cover Q_0->H(X). Write Q_0=H(E_0), with
E_0 in add E, and lift the map by (1) to p_0:E_0->X. Surjectivity
of H(p_0) implies that p_0 is an ambient epimorphism. If X belongs
to C, its kernel K_1 belongs to C because C is resolving. Left
exactness of H gives a short exact sequence

    0 -> H(K_1) -> H(E_0) -> H(X) -> 0.

Thus

    0 -> K_1 -> E_0 -> X -> 0

is a proper short exact sequence. Repeat with a projective cover of
H(K_1), and then of each successive kernel. This constructs the
projective resolution of H(X) by applying H to proper short exact
sequences in C. If pd_Gamma H(X)<=q, its q-th syzygy is projective;
the preceding paragraph identifies the corresponding A-module kernel
with an object of add E. Splicing gives a proper resolution of X
of length at most q. The case q=0 is the preceding paragraph itself.

Conversely, applying H to a proper resolution gives a projective
Gamma-resolution. Therefore, including infinity as a possible value,

    proper add E-resolution dimension of X
       = pd_Gamma H(X).                                  (2)

No termination of relative resolutions was assumed in constructing (2).
Termination follows exactly when the projective dimension on its right
is finite.

## The defects of ordinary short exact sequences are Sigma-modules

For an ambient short exact sequence

    0 -> K -> F -> X -> 0,

applying H gives

    0 -> H(K) -> H(F) -> H(X) -> D -> 0,                 (3)

where D denotes the indicated cokernel. Its restriction eD is zero:
on every ambient projective summand P of E, the map
Hom_A(P,F)->Hom_A(P,X) is surjective. Hence Gamma e Gamma annihilates
D, and D is a finite Sigma-module.

There are finitely many simple Sigma-modules. If each has Gamma-projective
dimension at most r, every finite Sigma-module has Gamma-projective
dimension at most r. This follows by induction on its Sigma-composition
length, using the fact that the class of Gamma-modules of projective
dimension at most r is closed under extensions. This argument uses
projective dimension over Gamma throughout; no projective-dimension
assertion over Sigma is being made.

## From quotient simples to a uniform proper bound

Assume condition 1, and choose a common bound r for the Gamma-projective
dimensions of the simple Sigma-modules. Fix X in C and an ordinary
add E-resolution of length n<=d. Write it as short exact sequences

    0 -> K_(j+1) -> E_j -> K_j -> 0,       0<=j<n,
    K_0=X,       K_n in add E.

All K_j belong to C, by resolving closure. Applying (3) gives

    0 -> H(K_(j+1)) -> H(E_j) -> H(K_j) -> D_j -> 0,
    pd_Gamma D_j<=r.

Let L_j be the image of H(E_j)->H(K_j). The two short exact
sequences obtained by splitting this four-term sequence at L_j imply

    pd_Gamma L_j <= pd_Gamma H(K_(j+1))+1,

    pd_Gamma H(K_j)
       <= max{pd_Gamma H(K_(j+1))+1, r}.                  (4)

Here H(E_j) is projective. Start with H(K_n) projective and apply
(4) successively from j=n-1 down to j=0. The safe resulting bound is

    pd_Gamma H(X) <= r+n <= r+d.                         (5)

For n=0 the left side is zero, so (5) also holds. By the explicit
construction in (2), (5) produces a proper add E-resolution of X
with the same length bound. This proves 1=>3, and 3=>2 is immediate.

The original ordinary resolution need not itself be proper. It is
used to bound pd H(X); the projective-cover construction then supplies
a possibly different proper resolution.

## From finite proper resolutions to quotient-simple projective dimensions

Let Z be an indecomposable summand of E which is not ambient projective.
The Gamma-simple S_Z at that summand is a simple Sigma-module, and
every simple Sigma-module arises this way.

Take a projective cover of rad_Gamma H(Z), and compose with its inclusion
into H(Z). By the equivalence on add E this is H(a) for a map

    a:E_1->Z,       E_1 in add E,

with

    coker H(a)=S_Z.

Equivalently, a is the internal right almost-split map in the finite
additive category add E. Only this elementary finite additive construction
is needed; an AR conflation in C is not assumed.

The map a is an ambient epimorphism. Indeed, the ambient projective
cover P_Z->Z belongs to rad_(add E)(P_Z,Z): none of its components can
be a retraction, since Z is not projective. Consequently the induced
map H(P_Z)->H(Z) has image in rad_Gamma H(Z). Since H(P_Z) is projective,
it lifts through the chosen projective cover H(E_1)->rad_Gamma H(Z).
By (1), this gives a factorization P_Z->E_1->Z. Thus a is surjective.

Its kernel K_Z lies in C, and left exactness of H yields

    0 -> H(K_Z) -> H(E_1) -> H(Z) -> S_Z -> 0.            (6)

Assume condition 2. The module K_Z has a finite proper add E-resolution,
so (2) gives finite projective dimension for H(K_Z). Equation (6) then
gives finite projective dimension for S_Z. There are only finitely many
such Z, so all simple Sigma-modules have finite projective dimension.
This proves 2=>1.

If condition 3 holds with uniform proper bound q, then (2) and (6)
give the explicit estimate

    pd_Gamma S_Z <= q+2.

## Canonical implications

Once an E with the ordinary bound of claim 32 has been selected, the
quotient-simple sufficient condition for PIC is exactly the existence
of finite proper add E-resolutions of all C-objects. Objectwise finiteness
already implies a uniform bound, because there are only finitely many
quotient simples and the ordinary bound d is fixed.

This remains weaker than finite global dimension of Gamma in general:
the simples at ambient-projective vertices have not been controlled,
and kernels associated with those vertices need not belong to C.

For C=mod A the same argument does control all of mod A. More precisely,
(5) gives pd_Gamma H(X)<=r+d for every A-module X. Any finite Gamma-module
F has a projective presentation

    H(E_1) -> H(E_0) -> F -> 0.

Lift its first map to E_1->E_0 and let K be its ambient kernel. Then

    0 -> H(K) -> H(E_1) -> H(E_0) -> F -> 0

is exact, giving pd_Gamma F<=r+d+2. Thus, under the ordinary bound and
for C=mod A, condition 1 is equivalent to finite global dimension of
Gamma. This explains precisely why the fixed ADR counterexample also
has infinite endomorphism global dimension.

The theorem does not construct a finite enlargement satisfying the
equivalent conditions. It clarifies the fixed-E target; it is not a
resolution of PIC or an automatic properness statement.

## Provenance

The ordinary-resolution existence result of /root/nakayama_extension and
the explicit Loewy construction of /root/ar_boundary are used only as
sources of the stated hypothesis in applications. Their proofs were not
independently audited. The Hom-defect estimate, the resolution lifting,
and the fixed-generator equivalence above are the constructing argument
of /root/tensor_goodness.

The constructing agent wrote the scratch proof; /root promoted it without
an independent mathematical audit. No data/ outputs were produced.
