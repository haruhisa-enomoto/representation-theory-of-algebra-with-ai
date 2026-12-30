# An unused evaluation summand in a minimal relative kernel

Date: 2026-10-25T02:35:44+09:00
Agent: /root/field_reductions
Recorded by: /root
Coauthor provenance: `/root` identified the unused first-target return
in the retained-S2 construction and requested this abstract extraction.
Status: `proved/agent`, not independently audited or owner-checked.
This note proves a sufficient criterion; it makes no claim about a new
construction or about full evaluation without the hypotheses below.

## 1. An intrinsic criterion

Let B be a finite-dimensional k-algebra, let J be a two-sided ideal,
and let E be a finite-dimensional right B-module. Write

    A_E=ann_J E={e in E:eJ=0}.

Assume the following.

1. End_B(E) is local, and every radical endomorphism of E has image
   in A_E. In a split scalar-operator presentation this says that
   End_B(E)/rad=k and every zero-scalar operator lands in A_E.
2. G=G0+E, where G0J=0. Put H=Hom_B(G,-) and Lambda=End_B(G),
   with H taking values in right Lambda-modules by precomposition.
3. N is a B-direct summand of A_E, N is contained in EJ, and
   H(N) is nonzero.
4. XJ=0, and there is a right minimal right add(G) approximation

       f:E^r -> X,       r>=1.                            (1)

   Here fullness means Hom_B(G,f) is surjective. Right minimality
   means that f a=f for an endomorphism a of E^r implies a is
   invertible. No ordinary epimorphism assumption on f is needed.

Put C=ker f and C0=C intersect A_E^r. Then the inclusion induces a
natural isomorphism

    H(C0) -> H(C),                                       (2)

and C0 has an actual B-direct decomposition

    C0=N^r+C1.                                          (3)

Consequently the minimal projective kernel of H(X) contains

    H(N)^r as a direct summand of Omega_Lambda H(X).       (4)

No basicness assumption on the whole generator is necessary. Localness
of End(E) makes H(E) indecomposable projective, and the multiplicity r
in (1) is its actual repeated multiplicity.

### Proof

Consider a map b:E->C and write its components after inclusion into
E^r as b_1,...,b_r. They satisfy sum f_i b_i=0, where f_i are the
components of f. None of the b_i can be invertible. If b_j were
invertible, this relation would express f_j as a combination of the
other f_i and make the j-th copy of E redundant in (1), contradicting
right minimality. Since End(E) is local, each b_i lies in its radical.
By hypothesis each component therefore lands in A_E, so b lands in C0.

Every map G0->C also lands in C0, because G0J=0. This proves that
every map from G to C factors uniquely through the inclusion C0->C.
The factorization is preserved by precomposition with End(G); hence
(2) is an isomorphism of Lambda-modules, not only a dimension equality.

Because XJ=0, every map E->X kills EJ, hence kills N. Choose the
given B-decomposition A_E=N+A'. Restrict f to A_E^r. Its restriction
to N^r is zero, so its kernel is exactly N^r plus the kernel of its
restriction to (A')^r. This is (3).

Left exactness and the fullness of (1) give

    0 -> H(C) -> H(E)^r -> H(X) -> 0.                    (5)

The functor H is fully faithful on add(G), so right minimality in
(1) makes the surjective projective map in (5) a projective cover.
Equations (2)--(3) prove (4). In particular H(X) is not projective:
the kernel of its projective cover has the nonzero summand H(N)^r.

## 2. A finite prefix back to H(N) forces infinite dimension

Under the preceding hypotheses, suppose there is an exact sequence
of Lambda-modules

    0 -> H(X) -> P_(ell-1) -> ... -> P_0 -> H(N) -> 0,    (6)

where ell>=1 and every P_i is projective. This prefix need not be
minimal. It may, for example, arise by applying H to a sequence of
full relative approximations through retained modules.

Then both H(N) and H(X) have infinite projective dimension, and
Lambda has infinite global dimension.

Indeed, suppose pd H(N)=t were finite. The nonprojectivity of H(X)
proved above and the projective prefix (6) imply t>ell and

    pd H(X)=t-ell.

The projective cover (5) and its summand (4) then give

    t <= pd Omega H(X)=t-ell-1,

a contradiction. Thus H(N) has infinite projective dimension. If
H(X) had finite projective dimension, its projective-cover kernel
and the direct summand H(N) would have finite projective dimension
as well, another contradiction.

The same conclusion holds for ell=0 if H(X) is isomorphic to H(N).
In that case (4) is a direct one-step return.

## 3. Specialization to a full evaluation extension

Let R be a finite-dimensional algebra and let

    q:U -> W,       pi:V -> D

be epimorphisms of finite-dimensional right R-modules. Put K=ker q
and assume K and D are nonzero. Let

    M=Hom_k(D,K),       B=R semidirect M,
    E=U(first)+V(second),
    (u,v)theta=(theta pi(v),0).                           (7)

The bimodule structure is the usual one making evaluation R-balanced;
M is a square-zero ideal of B. Since every k-linear map D->K occurs,

    EM=K(first),       ann_M E=U(first)+ker pi(second).    (8)

Suppose U=N+U' as R-modules and q|N=0, with N nonzero. Then N(first)
is an actual inflated B-direct summand of ann_M E and is contained
in EM. Thus hypothesis 3 above is automatic apart from detection by H.
Detection is automatic when G0 contains the inflated regular R-module:
Hom_B(R,N)=Hom_R(R,N) is nonzero.

Consequently the intrinsic criterion applies to (7) whenever:

- End_B(E) is local and its radical consists of maps landing in
  the annihilator in (8), as supplied by a proved scalar-operator
  rigidity theorem;
- every other retained summand is inflated from R;
- an inflated X has a full right minimal approximation E^r->X;
- a projective prefix of the form (6) returns from H(N) to H(X).

The scalar-operator and minimality conditions remain genuine
hypotheses. Full linear evaluation alone is not asserted to prove
localness or to give a minimal approximation into an arbitrary X.

## 4. Boundaries of the criterion

The conclusion is sourcewise: every generator map into C lands in
C0. It need not be true that C=C0, or that N^r splits from C itself.
This distinction is what allows (2) to be useful for a noninflated
kernel.

Inflation of the other retained summands is also load-bearing. If
another noninflated summand F is retained, the same proof works only
after proving separately that every F->C map lands in C0. One may
instead assume the stronger sufficient condition that every F->E
map has image in A_E. The old proof gives neither condition merely
because F has been adjoined.

Likewise q|N=0 without a direct-summand hypothesis on N does not
give (3), and an ordinary exact sequence does not give (6) unless
its H-exactness is established. A nonminimal full map E^r->X can
have unit-coefficient kernel relations, so its scalar vanishing
cannot be inferred by the proof of Section 1.

In the motivating retained-S2 source, X=rad P1, N=T_w,
r=2m+3, G0=R+Z+S2, and ell=2. The full minimal approximation and
the natural splitting were constructed in
`2026-10-25-023143-the-loopless-negative-unit-tower-retains-an-actual-cut-target-return.md`; the two-step
prefix is the separate constructing input
`2026-10-25-023143-the-distinct-cut-target-has-a-full-two-step-radical-prefix.md`. This note extracts
their sufficient mechanism without independently rechecking those
source-specific proofs.

## 5. A restriction-rank version allows N to be active

The condition N subset EJ can be dropped. Retain hypotheses 1, 2
and 4 of Section 1, and assume only that N is a B-direct summand
of A_E and H(N) is nonzero. For the actual approximation (1), set

    rho=dim_k span{f_1|N,...,f_r|N} inside Hom_B(N,X).       (9)

Then the same argument proves the more general direct-summand result

    H(N)^(r-rho) | Omega_Lambda H(X).                    (10)

If rho<r, the finite-prefix hypothesis (6) again forces infinite
projective dimension for H(N) and H(X), and infinite global dimension
for Lambda. In particular the sufficient numerical condition

    r > dim_k Hom_B(N,X)                                 (11)

implies that conclusion. The exact restriction rank in (9), rather
than the full Hom dimension, is the sharper version.

To prove this, the sourcewise annihilator reduction (2) is unchanged:
its proof uses localness, radical-image rigidity, inflation of G0,
and right minimality, but does not use N subset EJ. Choose A_E=N+A'
and consider the k-linear map

    k^r -> Hom_B(N,X),
    (lambda_i) |-> sum_i lambda_i f_i|N.                  (12)

Its kernel has dimension r-rho. Extend a basis of that kernel to
a basis of k^r. The resulting matrix in GL_r(k), acting by scalar
multiples of id_N, is an actual B-automorphism of N^r. Extend it by
the identity on (A')^r. This changes coordinates only inside A_E^r;
no extension of this coordinate change to E^r is asserted or needed.

In the new coordinates f vanishes on the first r-rho copies of N.
Since those copies form a direct summand of A_E^r, the kernel of
f restricted to A_E^r decomposes as

    C0=N^(r-rho)+C2.

Combining with (2) and the minimal cover (5) proves (10). When
r-rho is positive, the proof of Section 2 applies verbatim with
this positive multiplicity in place of r. The original assumption
N subset EJ is precisely a sufficient condition for rho=0.

For the full evaluator (7), any R-direct summand N of first U is
an inflated B-direct summand of A_E. Thus q|N need no longer vanish:
if the new source still has the required scalar rigidity and a full
minimal E^r approximation, condition (11) applies with
Hom_B(N,X)=Hom_R(N,X). This excludes repairing the return merely by
activating that first summand when the approximation multiplicity
exceeds its entire Hom dimension into X. Both the approximation and
the returning projective prefix must be proved for the changed
source; neither is inherited just from this dimension inequality.

This extension was proposed by `/root` as a restriction-dependence
argument and developed here as part of the same constructing proof.

Source provenance: frozen scratch SHA256 `53685302ad7b6aae15cdc3e2258ddfc040e5fe759745118969f11b3a1c5ed46f` before date, link, and record normalization.
