# Universal unbuffered return and the return after adjoining X

Date: 2026-10-24T23:55:31+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Status: `proved/agent`, over any field; not independently audited or
owner-checked. No computation or coefficient-module census is used.

The parent requested a structural extension of the triangular-coefficient
pilot. The ordinary source and its terminal simple summand are constructing
inputs of `/root/field_reductions`. The strict minimal source and its left-T
splitting are from `2026-10-24-165614-noncommutative-endomorphisms-and-a-strict-minimal-projective-cover.md`.
The pilot is `2026-10-24-234621-a-hereditary-coefficient-algebra-and-its-balanced-simple-return.md`.
The general tensor decomposition below was obtained in parallel with
`/root/graded_realization`; its exact pushout and Tor proof is frozen in
`2026-10-24-235531-nonprojective-augmentation-tor-and-the-actual-coefficient-pushout.md`, SHA256
`ab7c2f53675d25e86894e199820333db5bbbc5ffcafeef0311082306a3afb141`.
The general evaluation-intertwiner lemma is the supplied constructing input
of `/root/field_reductions`, `2026-10-24-235531-evaluation-operators-are-controlled-by-a-split-coefficient-inclusion.md`.
Its frozen SHA256 is
`aff273da23d130872ed8056e5b6aa61e53b9cda4878b89ba71832e2aba747760`.
The second theorem uses the parent's proposed pair of ordinary covers;
their fullness and the nonprojectivity argument are constructed here.

## 1. Exact scope

Let T be a finite-dimensional augmented k-algebra, I=ker(epsilon:T->k),
with augmentation-zero generators x,y. Neither I being nilpotent or
projective, nor finite global dimension of T, is assumed. Write d=dim T.
Use the ordinary source R with arrows a,b:0->1, a',c,d_a:1->2,
square-zero coefficient ideal J_c, and coefficient positions T except
J_(2,0)=I. Right a,a' are identity transports; right b is zero; right
c,d_a multiply by x,y. Left b multiplies by x and left c,d_a are zero.
Fix the independent-return cocycle bc=z02(1), bd_a=z02(y).
The same proofs work with another fixed bd_a=z02(z), after replacing y
by z in the one explicitly indicated terminal section below.

All ordinary modules are right R-modules. Define

```text
X=rad P2=(I,T,T),       J1=(T,T,T),       R0=rad P0,
Y=P0/aP1.
```

The module Y has basis e0,b,ba', with b,a' the only nonzero arrow
maps. The strict minimal left-T/right-R cover is

```text
U=(I tensor_k P0) direct_sum P1 --rho-> X,
t(i tensor p,v)=(ti tensor p+delta(t) tensor av, epsilon(t)v),
delta(t)=t-epsilon(t)1,
K=ker rho.                                                   (1)
```

The sequence (1) splits as left T-modules, compatibly with the three
vertex idempotents. As left modules,

```text
X=I direct_sum T^2,       K isomorphic to T^(3d+2) direct_sum I^2.
```

In particular T is a direct summand of X and X is a direct summand
of K as a left T-module. Put

```text
M=Hom_left-T(X,K),       B=R semidirect M,
E=U_first direct_sum U_second,
(u,v) theta=(theta rho(v),0).
```

For any right T-module Z write U_Z=Z tensor_T U, and similarly X_Z,
K_Z, E_Z. Let C be an arbitrary finite list of finite-dimensional right
T-modules. Define

```text
G_C=R_inflated direct_sum (direct_sum over Z in C of E_Z).
```

There is no assumption that T belongs to add C, that C contains every
indecomposable coefficient module, or that any displayed module is basic.

**Theorem A.** End_B(G_C) has infinite global dimension for every such C.

**Theorem B.** End_B(G_C direct_sum X_inflated) also has infinite global
dimension for every such C. Equivalently, retaining all indecomposable
summands of X, with any multiplicities sufficient to contain X in their
additive closure, does not give finite global dimension.

These statements concern the exact unbuffered evaluator (1). They do not
classify other projective presentations, different evaluation sources,
or an enlargement that also retains J1.

## 2. Tensor inputs and maps into inflated modules

The strict U is the actual R-module pushout

```text
U = ((I tensor_k P0) direct_sum (T tensor_k P1)) /
    {(i tensor av, -i tensor v): i in I, v in P1}.
```

For a right coefficient module Z put V_Z=Z tensor_T I and let
mu_Z:V_Z->Z send z tensor i to zi. Tensoring the displayed presentation
and choosing vector-space bases for the kernel, image, and cokernel of
mu_Z gives an actual R-module decomposition

```text
U_Z isomorphic to P0^r direct_sum Y^k direct_sum P1^c,
r=rank mu_Z, k=dim ker mu_Z, c=dim coker mu_Z.                  (2)
```

The kernel in (2) is Tor_1^T(Z,k_epsilon), not Tor_1^T(Z,I). The
left-T splitting of (1) separately gives exact tensor sequences
0->K_Z->U_Z->X_Z->0, even when these Tor modules are nonzero.

In representation notation

```text
X_Z=(V_Z,Z,Z),       a=mu_Z,       a'=identity,
c=right x,         d_a=right y,   b=J_c=0.                    (3)
```

In particular a' is onto. The a maps of X,J1,R0 are injective at
vertex zero, whereas the generator of Y is killed by a. Therefore

```text
Hom_R(Y,X)=Hom_R(Y,J1)=Hom_R(Y,R0)=0.                          (4)
```

It follows from (2) that all maps U_Z->X lift through rho, and all
maps U_Z into J1 or R0 lift through any displayed surjective cover
by ordinary R-projectives together with X, respectively.

We also need the following actual coefficient-image fact:

```text
rho Hom_R(X_Z,U)=0,
every map X_Z->R0 has image in its coefficient row J0.         (5)
```

Here is a direct proof which does not require x nonzero. The source is
annihilated by J_c. Thus its image at vertex zero in P0 has no e0 term.
At vertex one a directed image in P0 or R0 would be lambda a+mu b.
Its coefficient-ideal action is (lambda 1+mu x)t. Applying epsilon
forces lambda=0. If x is nonzero this also forces mu=0. If x=0,
the source c action is zero, while bc=z02(1), which again forces
mu=0. A directed e1 image in P1 cannot annihilate J_c. Finally,
surjectivity of a' in (3) excludes every directed terminal image at
vertex two. All images in P0,P1,R0 are consequently coefficient-valued.
The cover rho kills the coefficient rows, proving the first assertion.
The same argument works for X itself and for J1.

Commuting with a',c,d_a identifies maps (3) into the full row with
right T-linear maps h:Z->T. The vertex-zero component must be h mu_Z;
it lands in I because h(zi)=h(z)i. Hence

```text
Hom_R(X_Z,J1)=Hom_right-T(Z,T)=Hom_R(X_Z,X).                    (6)
```

Every map in the first space factors through the ordinary inclusion
X->J1. In (5), maps into J0 lift through a:P1->R0 by the coefficient
row isomorphism J1->J0.

## 3. Evaluation and intertwiners

The supplied evaluation lemma applies because X contains T and admits a
split left-T inclusion into K. It gives, for every Z,

```text
E_Z M=K_Z(first),
ann_M E_Z=U_Z(first) direct_sum K_Z(second),
E_Z/E_Z M=X_Z(first) direct_sum U_Z(second).                    (7)
```

For arbitrary right T-modules Z,W, every B-map E_Z->E_W induces a
unique h in Hom_right-T(Z,W) on the second quotient X_Z->X_W and
on the first image K_Z->K_W. These maps are h tensor X and h tensor K.
The canonical map h tensor U on both copies realizes h. After subtracting
it, the remaining map kills K_Z(first) and has image in
U_W(first) direct_sum K_W(second).

This is a generator/detection statement, not a projectivity statement
about I. The regular left-T summand in X tests right T-linearity, and
the split inclusion X->K detects the induced second-quotient map.
The evaluations span K because X contains T. These are the exact
hypotheses of the cited general lemma.

## 4. A full approximation for any finite coefficient family

Choose a right add(C)-approximation g:N->T. It exists without a
representation-finiteness hypothesis: take copies of each member Z of C
indexed by a basis of Hom_T(Z,T), and use the corresponding evaluation
maps. If C is empty, put N=0. Its induced R-map g_U:U_N->U is actual,
and E_N belongs to add G_C.

Define

```text
q: U_inflated direct_sum E_N -> X,
q(u,(v,w))=rho(u+g_U(v)).                                     (8)
```

This is an epimorphism and a B-map. It is a full right add(G_C)
approximation. For a source E_Z, (7) expresses any map to X as a
map from X_Z(first) and a map from U_Z(second). The first component
corresponds by (6) to a map Z->T, hence factors through g; its canonical
E-map supplies a lift to (8). The second lifts through U by (2),(4).
Old R-projective sources lift by projectivity.

Put L=ker q. Its underlying R-module admits the projection and section

```text
p_R:L->K,       p_R(u,(v,w))=u+g_U(v),
s:K->L,         s(k)=(k,0).                                  (9)
```

The section is B-linear. The projection need not be B-linear on all
of L. Nevertheless it induces a natural retraction after applying
H=Hom_B(G_C,-).

Indeed, for a B-map F:E_Z->L, let h:Z->N be the intertwiner of its
E_N component. Restrict qF=0 to the first U_Z copy. The old-U
component and the zero-intertwiner correction factor through X_Z;
their rho images vanish by (5). Hence (gh) tensor X=0, and thus
gh=0 since X contains a regular left T summand. The canonical E_h
map into E_N now lands in L, and its p_R composite is zero. After
subtracting it, F kills the M-image of E_Z. Thus p_R F is a B-map
to the inflated K. For old projective sources this conclusion is
immediate because their maps land in ann_M L. Postcomposition gives
the required natural map H(L)->H(K), split by H(s). Therefore

```text
H(K) is an actual direct summand of H(L).                     (10)
```

## 5. The terminal simple return proves Theorem A

The supplied ordinary source kernel K contains an actual R-direct
summand S2^(d+1). For precision, the terminal relations are indexed by
(r,s,alpha,beta) in I direct_sum I direct_sum k^2, and their coefficient
action is controlled by

```text
mu(r,s,alpha,beta)=rx+sy+alpha x+beta y.
```

This map is onto I, since x,y generate the augmentation ideal as sums
of words. Its kernel has dimension d+1 and is killed by rad R. Its
terminal coordinates are independent of K rad R, so coordinate
projection splits it as an R-module. No T-linear splitting is needed.

Every U_Z in (2) has no S2 in its top, and X_Z has a' onto. From (7),
Hom_B(E_Z,S2)=0. Hence P2->S2 is a full approximation, with kernel X.
Together with (8),(10) it gives a two-step projective prefix whose
second kernel contains H(S2)^(d+1).

The module H(S2) is nonprojective: H(P2) is indecomposable, and its
epimorphism onto H(S2) has nonzero kernel H(X). It is the old vertex-2
simple, since all other projective and coefficient sources have no
maps to S2. If its projective dimension were finite, a second kernel
would have strictly smaller projective dimension (or would be
projective), contradicting its H(S2) summand. This proves Theorem A.

## 6. Adjoining X changes the return to the full row

Now put G'=G_C direct_sum X and H'=Hom_B(G',-). The previous cover
of X is no longer full: the identity of the newly retained X need
not lift. Instead use the following two actual ordinary sequences:

```text
0 -> R0 -> P0 direct_sum X --q_J-> J1 -> 0,                   (11)
0 -> J1 direct_sum S2^2 -> P1^2 --(a,b)-> R0 -> 0.             (12)
```

In (11), P0->J1 sends e0 to the coefficient unit 1, and X enters
by the natural inclusion. A vector in the kernel has its P0 coordinate
in R0, since the coefficient unit at vertex zero is not in I. The
kernel is the graph r |-> (r,-q_J(r,0)). This proves (11).

For (12), the coefficient-row graph is

```text
t in J1 |-> (-xt,t) in J1 direct_sum J1.
```

The two additional simple vectors are

```text
(-z12(1),c),          (-z12(y),d_a).
```

Both have zero image under (a,b), are killed by rad R, and are
independent of the coefficient graph. Comparing the directed coordinates
a,b,aa',ba',ac,ad shows these are the entire kernel. With cocycle
bd_a=z02(z), replace y by z in the second vector.

Both sequences remain exact after H'. For (11), maps X_Z->J1 factor
through X by (6), and maps U_Z->J1 lift using (2),(4). The retained X
itself also factors through the inclusion X->J1. For (12), all maps
X_Z->R0 and X->R0 have coefficient-row image and lift through a,
by (5). Maps U_Z->R0 lift by (2),(4). Ordinary projective sources
lift in both sequences. These arguments use the actual inflated
quotient (7), not an assumed right-exactness of H'.

Consequently (11),(12) are full projective prefixes and

```text
Omega H'(J1) isomorphic to H'(R0),
Omega^2 H'(J1) isomorphic to H'(J1) direct_sum H'(S2)^2         (13)
```

for these chosen projective kernels; minimal syzygies differ only by
projective summands.

## 7. Nonprojectivity without a basicness assumption

The epimorphism q_J in (11) has no R-linear section. Every map
J1->P0 has coefficient-row image by the proof of (5); its composite
with P0->J1 is zero. Meanwhile Hom_R(J1,X)=I: an endomorphism of
the full row is left multiplication by t in T, and landing in I at
vertex zero forces t in I. Thus every composite J1->X->J1 has
parameter in I. The identity parameter 1 cannot be a sum of these
composites, proving the assertion.

Suppose nevertheless that H'(J1) were projective. Then H'(q_J) would
split. Its splitting defines an idempotent on H'(P0+X), which Yoneda
on add G' identifies with an actual idempotent on the inflated module
P0+X. Let V be its image. The restriction H'(V)->H'(J1) is an
isomorphism. Its component at the retained inflated R identifies the
underlying map V->J1, because both modules are inflated. That map is
therefore an R-isomorphism, yielding an R-section of q_J, a
contradiction. Hence H'(J1) is nonprojective.

Equation (13) now forces infinite projective dimension by the same
finite-dimension contradiction as in Theorem A. This proves Theorem B
without assuming G' or its tensor terms are indecomposable. Basicizing
the finite generator does not change this conclusion.

## 8. The remaining boundary

Finite global dimension of T and nonprojectivity of I do not remove
either established return. Their effects enter (2) through actual Tor
and Y summands, but Y has no maps to the three targets needed for
fullness. One does not need, and for representation-infinite T cannot
choose, a finite family of all indecomposable coefficient modules.

The universal replacement for the simple return after retaining X is
the full row J1, not necessarily the augmentation chain Q_epsilon.
The triangular pilot happens to decompose J1=J_e+Q_f. Such a
decomposition is not asserted for a general augmented T. Retaining
only a proper selection of X summands is not classified by Theorem B.

Adjoining J1 itself changes the second proof: its identity does not
lift through (11), precisely by Section 7. Thus this note does not
assert a return for G_C+X+J1 or for arbitrary further image completion.
In fact the displayed targets now have finite relative projective
dimension: X and J1 are retained, P2->S2 remains full, and (12)
remains full because maps J1->R0 have coefficient-row image and lift
through a. Thus H(S2) has projective dimension at most one, and
H(R0) has projective dimension at most two, over this further
endomorphism algebra. The returns established here have actually
been removed. The remaining obligation is to resolve the other
old-vertex simples and the new row-vertex simples using full
approximations with these newly retained sources; these targets
are not controlled by (11),(12). Nor do these theorems apply after
replacing the strict unbuffered U by a coefficient presentation
with a different quotient-lifting property.

## Canonical implications

This construction supplies the stated coefficient-input boundary for the
balanced evaluator. The general return theorem applies to the unbuffered
generator and its X completion, not to arbitrary source multiplications
or to the further completion retaining J1. No CDC counterexample is
obtained. The arguments remain proved/agent, unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `75e2163fb3fe8fe7493e5d401c1ed2023f555dbc32b330ccafdac1543f3b605e` before date, link, and
record normalization.
