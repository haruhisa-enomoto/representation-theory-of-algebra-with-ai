# The active h2 top still returns the coefficient row

Date: 2026-10-24T20:16:39+09:00
Agent: /root/graded_realization
The general return criterion was co-developed with `/root`.
The actual projective-cover action nu1 and its incoming-map theorem
are the construction of `/root/geometric_orientation`.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or module search is used.

The new module is R-nonsplit over its h1 quotient and acts nontrivially
on the h2 top. The earlier split-chain proof does not apply. Its actual
corrected kernel nevertheless returns the full coefficient row.

## 1. Inputs and the two full covers

Use the fixed balanced B=R semidirect M, source G16, and inflated E in
[`2026-10-24-194142-a-nonsplit-extension-realizes-both-negative-unit-cartan-pairings.md`](2026-10-24-194142-a-nonsplit-extension-realizes-both-negative-unit-cartan-pairings.md).
Put Q=Qa, J1=(T,T,T), X=rad P2 and R0=rad P0. The projective cover is

```text
pi:P=P1_p direct_sum P1_q direct_sum P0_h -> E,
p |-> p, q |-> q, h |-> h2_0.
```

The map eta:E->R0 satisfies eta pi=(a,b,0). Write

```text
L=ker[(a,b):P1^2->R0]=J1 direct_sum S2_c direct_sum S2_d,
kappa(j)=(-xj,j),
kappa(c)=(-z_12(1),c),
kappa(d)=(-z_12(y),d).                           (1)
```

Under pi these parts map respectively to the augmentation h1 chain,
the terminal h2 vector, and zero.

The new B-module W has underlying R-module P and action

```text
w m=nu1(pi(w) tensor m),
WM=N=ker pi, W/WM=E.                            (2)
```

The actual surjection nu1:E tensor_R M->N and its inclusion into P
are supplied in [`2026-10-24-201639-a-compatible-evaluation-action-on-the-projective-cover-of-the-extension.md`](2026-10-24-201639-a-compatible-evaluation-action-on-the-projective-cover-of-the-extension.md).
The h1 image is zero. The h2 action is nonzero only at its vertex-0
top: the a,a' radical chain is annihilated. The same source proves

```text
ann_M W=R0_h direct_sum J1_p direct_sum J1_q
        direct_sum S2_(qc) direct_sum S2_(qd),    (3)
```

and that every G16->W map lands in this annihilator. W is a new
split indecomposable of dimension 51 and pair (alpha,beta)=(1,1).
Its adjunction therefore has determinant -1. These are constructing
inputs with their provenance, not independently audited here.

Set G=G16 direct_sum W, Gamma=End_B(G), H=Hom_B(G,-), and F=H(J1).
Every W map to an inflated target factors through E. All E->J1
maps factor through X; hence the old q_J:P0 direct_sum X->J1
remains full, giving

```text
0 -> H(R0) -> H(P0) direct_sum H(X) -> F -> 0.     (4)
```

Every E->R0 is alpha eta+a h with h:E->P1, by the complete source
calculation in
[`2026-10-24-194142-the-negative-unit-extension-has-a-two-copy-chain-return.md`](2026-10-24-194142-the-negative-unit-extension-has-a-two-copy-chain-return.md).
Old G16 maps lift through (a,b). Thus the actual map

```text
q=((a,b),eta pi):P1^2 direct_sum W -> R0          (5)
```

is a full right add(G)-approximation. Writing K=ker q gives

```text
0 -> H(K) -> H(P1)^2 direct_sum H(W)
  -> H(R0) -> 0.                                (6)
```

These Hom-exact sequences use actual source fullness.

## 2. The ordinary kernel and its annihilator

Distinguish the external P1^2 in (5). Since ker(eta pi)=kappa(L)
direct_sum P0_h, there is an explicit R-isomorphism

```text
K=P1_external^2 direct_sum L_internal direct_sum P0_h,
(t,l,h) |-> (t,-t+kappa(l)+h).                  (7)
```

Projection pr:K->W onto the second coordinate is a B-epimorphism.
Its kernel is the inflated L in the external P1^2. The restriction
pr:KM->N is an isomorphism: it is onto because pr is epic and WM=N,
and injective because every action value has zero external coordinate.

The internal L in (7) is M-annihilated: its pi-image is h1 together
with the terminal h2 vector. On the other coordinates the action is
the W action after the sign change (t,h)|->(-t,h). Thus (3) gives
the exact R-decomposition

```text
ann_M K=J1_external^2 direct_sum S2_(q_ext c,q_ext d)^2
        direct_sum J1_internal direct_sum S2_internal^2
        direct_sum R0_h
       =J1^3 direct_sum S2^4 direct_sum R0.       (8)
```

Every summand is inflated, so this is a B-decomposition of the
annihilator. The dimensions are dim K=65 and dim ann K=58.

Intrinsically, pr is R-split because W_R=P is projective. Any
R-section restricts to a B-section on ann_M W: its action maps
to zero under pr, and pr is injective on KM. Hence

```text
ann_M K is isomorphic to L direct_sum ann_M W.   (9)
```

This is a splitting of the annihilator, not of the whole B-extension.

## 3. All source maps into K land in its annihilator

For a G16 map f into K, pr f lands in ann_M W by the supplied source
theorem. Then pr(f(v)m)=0 for every v,m. Injectivity of pr on KM
implies f(v)m=0, proving the assertion for all old source summands.

For the new source, f:W->K induces on M-quotients an R-map

```text
E -> K/KM=P1_external^2 direct_sum Q_h1 direct_sum Q_h2.       (10)
```

The identification follows from (7) and (ker(eta pi))/N=ker eta.
Every E->P1 has coefficient-row image. Indeed applying E's coefficient
relations at x,y to the proposed P1-top images of p,q forces both
top coefficients to vanish. Every E->Q has radical-chain image:
the coefficient relations kill h1, the c relation kills h2, and
only the images of p,q at vertex 1 remain. These are also the exact
source formulas in the linked E-return proof.

Thus (10) lands in the external coefficient rows and radical Q
chains. External coefficient rows act as zero since Jc M=0; h1
acts as zero, and the h2 radical acts as zero by nu1. Action depends
only on K/KM because M^2=0. Therefore f lands in ann_M K.

The resulting factorizations commute with source precomposition.
Inclusion gives the natural identity of ordinary Gamma-modules

```text
H(K)=H(ann_M K)=F^3 direct_sum H(R0) direct_sum H(S2)^4.        (11)
```

H(S2) is projective, since S2 is a source summand.

## 4. The recurrence and its explicit continuation

Equations (4),(6),(11) imply

```text
Omega_Gamma^2 F is stably isomorphic to
F^3 direct_sum Omega_Gamma F.                   (12)
```

F is nonprojective. Restriction to the inflated R summand sends it
to the indecomposable twelve-dimensional row J1. Each F_i-projective
restricts to its larger annihilator; the W-projective restricts to
(3), of dimension 44. None of the other inflated sources is J1;
the adjoined J has dimension eight. Krull--Schmidt excludes a
projective decomposition. The F^3 summand of its second syzygy is
incompatible with finite positive projective dimension. Consequently

```text
pd_Gamma H(J1)=infinity,
gldim Gamma=infinity.                           (13)
```

There is an actual next full approximation of K: use q_J on the
three row summands of (8), the corrected map (5) on R0, and identities
on S2^4, then include the annihilator into K. Section 3 proves fullness.
Its ordinary kernel is R0^3 direct_sum K. This map need not be B-epic
onto K; its represented Hom map is epic by the established factorization.

## 5. A limited criterion for this projective cover

Keep P->E and G16. Suppose an arbitrary B-action W on the underlying
R-module P has WM=ker pi and quotient E. Assume that the radical
chain of h2 is M-annihilated, and that every G16->W map has image
in ann_M W. Then End_B(G16 direct_sum W) has infinite global dimension.

Indeed the covers (4),(5) depend only on the quotient E and remain
full. The projection pr of their kernel is R-split, injective on
the action image, and gives (9). The two source arguments in Section 3
use precisely the stated assumptions and the fixed E-map formulas.
Hence

```text
H(K)=H(J1) direct_sum H(S2)^2 direct_sum H(ann_M W),
```

so H(J1) returns in its second syzygy. It is nonprojective: ann_M W
contains P Jc of dimension 36, and all other exclusions are unchanged.
W is indecomposable since W/WM=E is indecomposable and M^2=0.
The same finite-pd contradiction proves the criterion.

There is no determinant hypothesis. The criterion does not cover
actions nonzero on the h2 radical or sources admitting nonzero
incoming evaluation operators. No further operation is asserted here.
