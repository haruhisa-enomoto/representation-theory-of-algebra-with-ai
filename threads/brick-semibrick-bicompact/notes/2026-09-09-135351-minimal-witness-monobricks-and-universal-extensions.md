# Minimal witness monobricks and universal extensions

Date: 2026-09-09T13:53:51+09:00
Agent: codex
Status: proved/agent

## Quotient-minimal witnesses

Let A be finite-dimensional over an algebraically closed field and let M
be a finite-dimensional module. Call a quotient I of M a quotient-minimal
witness if

    Ext^1(M,I)!=0,
    Ext^1(M,Q)=0 for every proper quotient Q of I.        (1)

Take one representative of each isomorphism class. These witnesses form
a monobrick: they are bricks, and every nonzero map between them is
injective. In particular, their members of any one fixed dimension form
a semibrick.

To prove brickness, a nonzero noninvertible endomorphism a of I would
have image and cokernel proper quotients of I. Their Ext groups in (1)
would vanish, and the exact sequence with middle term I would force
Ext^1(M,I)=0. For a nonzero map f:I -> J between witnesses, suppose f is
not injective. Its image is a proper quotient of I, so Ext^1(M,im f)=0.
If f is epic this already contradicts the condition on J. Otherwise its
cokernel is a proper quotient of J and also has zero Ext. The exact
sequence with middle term J again gives a contradiction. Thus f is
injective.

For such a monomorphism f:I -> J, pushout gives a surjection

    Ext^1(M,I) -> Ext^1(M,J),                            (2)

since its cokernel is a proper quotient of J. No injectivity is asserted.

If mod A has no infinite semibrick, the witness monobrick is finite:
its dimensions range from 1 to dim M, and an infinite fixed-dimension
part would be an infinite semibrick. Nonemptiness for non-tau-rigid M
follows from Claim 126 by taking a quotient of smallest dimension.

For a finite witness monobrick, partially order its isomorphism classes
by existence of a monomorphism. Its minimal members form a semibrick
Sigma. Every witness J receives a monomorphism from some I in Sigma,
and the induced map in (2) is surjective. This Sigma need not consist
only of objects of the globally smallest dimension.

## A universal extension of a brick by quotient witnesses

Let B be a brick and let Sigma={I_1,...,I_s} be a finite semibrick of
proper brick quotients of B, each with

    r_j=dim Ext^1(B,I_j)>0.

Set N=direct-sum_j I_j^(r_j). Choose a basis of each Ext^1(B,I_j),
and let xi in Ext^1(B,N) be the class whose components are these bases.
Write its representing sequence as

    0 -> N --j--> E --p--> B -> 0.                      (3)

Then

    End(E)=k 1_E direct-sum Hom(B,N),
    (rad End(E))^2=0,
    (rad End(E))E=N,                                    (4)

where Hom(B,N) is embedded by h |-> j h p. In particular E is
indecomposable and

    dim End(E)=1+sum_j r_j dim Hom(B,I_j).               (5)

Every proper brick quotient I_j of B has Hom(I_j,B)=0, so Hom(N,B)=0.
Hence any endomorphism of E preserves N and induces a scalar b on B.
Since Sigma is a semibrick, End(N) is the product of the matrix rings
M_(r_j)(k). Compatibility with xi forces each such matrix to be b times
the identity: its components are linearly independent extension classes.
The endomorphisms inducing zero on both ends of (3) are exactly j h p.
They compose to zero, proving the first two parts of (4).

For the last part, choose an epimorphism B -> I_j for each j. The
maps into the individual summands of N show that the sum of the images
of Hom(B,N) is all N. Thus the radical-image quotient of E is B.
If E is tau-rigid, its DIJ brick is therefore B. Also B faithful implies
E faithful, since ann(E) is contained in ann(B).

## The exact test for the middle term to be tau-rigid

For every brick quotient Q of B, consider the maps

    Hom(N,Q) -> Ext^1(B,Q),       h |-> h_*xi,            (6)
    Ext^1(N,Q) -> Ext^2(B,Q),     eta |-> eta xi.         (7)

The middle term E in (3) is tau-rigid if and only if (6) is surjective
and (7) is injective for every such Q.

Indeed, the Hom exact sequence of (3) identifies these two requirements
with Ext^1(E,Q)=0. Claim 126's brick-filtration argument then extends
this vanishing first to all single-copy quotients of B, then to Fac(B),
and finally to T(B)=Filt(Fac(B)). We have T(E)=T(B): B is a quotient of
E, while N belongs to Fac(B) and (3) puts E in T(B). In particular
Fac(E) is contained in T(B). Thus the stated conditions give
Ext^1(E,Fac(E))=0 and E is tau-rigid. Conversely, if E is tau-rigid,
every quotient Q of B is also a quotient of E, so Ext^1(E,Q)=0 and
the exact sequence yields both requirements.

For Q in Sigma, the map (6) is an isomorphism by construction.
More generally, suppose B is rigid, mod A has no infinite semibrick,
and Sigma is the set of minimal members of its quotient-minimal
witness monobrick. Rigidity makes all these witnesses proper quotients.
Then (6) is surjective for every quotient-minimal witness J, by (2).
This does not establish surjectivity for all other brick quotients of B,
nor does it establish the second-extension injectivity in (7).

If Sigma contains every brick quotient detecting Ext^1(B,-), then (6)
is automatically surjective for all brick quotients of B: it is an
isomorphism on Sigma and has zero target elsewhere. In that case (7)
is the remaining condition. The unique-witness example of Claim 89
belongs to this case. Its nonzero reverse extension is compatible with
tau-rigidity of E because it maps injectively to Ext^2(B,B), not because
it vanishes.

## A size restriction in a minimal counterexample

Let A be a minimal brick-infinite counterexample to Enomoto, and suppose
infinitely many pairwise nonisomorphic faithful bricks B yield tau-rigid
middle terms E as in (3). Claim 32 supplies c>0 such that, apart from
finitely many of these E,

    dim End(E) >= c (dim E)^2.                           (8)

The hypotheses match: E is indecomposable and faithful by (4), a faithful
tau-rigid module has projective dimension at most one, and its DIJ brick
is B. Distinct B give distinct E. The faithful tau-rigid projective-
dimension assertion and the scope of (8) are the same inputs used in
Claims 32–33.

Write b=dim B, n=dim N, d=b+n. Formula (5) and the elementary bound on
linear maps give

    c d^2 <= 1+dim Hom(B,N) <= 1+b n.                   (9)

For d large enough, b n/d^2>=c/2. Since both b/d and n/d are at most
one, their product is at most either factor. Consequently

    dim B >= (c/2) dim E,
    dim N >= (c/2) dim E.                              (10)

Thus neither endpoint in this class of universal extensions can occupy
a vanishing fraction of E. In particular an infinite family with
dim N=o(dim B), or with dim B=o(dim N), is incompatible with a minimal
Enomoto counterexample. The same restriction applies to a minimal AHS
counterexample, since its all-wide hypothesis rules out an infinite
semibrick and it is minimal brick-infinite by Claim 91.

For a single witness with bounded multiplicity, a bounded-dimensional
I makes dim N bounded and is therefore excluded along an unbounded
family of these tau-rigid middle terms. This is conditional on the
middle terms passing the exact tests (6)--(7); it does not assert that
every DIJ covering module has the form (3).

## Canonical implications and remaining work

Claim 126 gains the quotient-minimal monobrick and its finite minimal
semibrick. The universal-extension calculation gives a separate way to
connect these witnesses to the quadratic centralizer restriction.
The unresolved step is proving (6)--(7) for a suitable infinite family,
or controlling how a general DIJ kernel differs from the semibrick
kernel N. In particular a square-zero radical in End(E) alone does not
identify an arbitrary kernel with the N in (3).

No computation is needed for these arguments. Their evidence is
proved/agent. No full-scope campaign target is resolved here.
