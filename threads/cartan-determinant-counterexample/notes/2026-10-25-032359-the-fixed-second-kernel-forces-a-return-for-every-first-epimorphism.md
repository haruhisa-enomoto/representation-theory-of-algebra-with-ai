# A fixed second kernel forces a return for every local first evaluator

Date: 2026-10-25T03:23:59+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Coauthor construction: `/root` identified the second X summand and
proposed selecting a minimal subcover without preserving the old
multiplicity. The ordinary directed maps are supplied by
`/root/field_reductions`; the full X cover and its split kernel are
supplied by `/root/graded_realization`. Status: `proved/agent` over Q,
not independently audited or owner-checked. No computation is used.

The result concerns every first epimorphism onto the fixed tower W_m,
provided its full evaluator is split indecomposable. The first source
need not contain any cut target, and its maps need not have ordinary
radical image. The second quotient and the retained ordinary modules
are essential hypotheses.

## 1. Exact scope

Keep the repaired R, the tower W_m for m>=1, and the second quotient

```text
pi:V=P0+T_z+P2 -> A_C=A/kz_2,
L=ker pi=R0+X+J_(1-f),
R0=rad P0,       R1=rad P1,       X=rad P2.
```

The decomposition of L includes its actual graph maps. In particular
the X inclusion is

```text
kappa_X(eta)=(0,-h eta,eta) in P0+T_z+P2.                 (1)
```

The coefficient identities used below are

```text
f h=h,       h^2=0.                                     (2)
```

These follow from the specified corner h in fTe_i with i!=f.

Let q:U->W_m be any ordinary R-module epimorphism with nonzero
kernel K. Form the actual full linear evaluator

```text
M=Hom_k(A_C,K),       B=R semidirect M,
E=U(first)+V(second),
(u,v)theta=(theta pi(v),0),
G=R+Z+S2+E,           H=Hom_B(G,-).
```

Assume End_B(E) is split local. This is an explicit hypothesis;
there is no asserted classification of first maps satisfying it.
The evaluation is nonzero, so E is distinct from the inflated
retained summands, and G is basic. Full evaluation gives

```text
EM=K(first),       ann_M E=U(first)+L(second),
E/EM=W_m(first)+V(second).                              (3)
```

Commutation with all rank-one evaluations supplies the scalar
homomorphism End_B(E)->k. Its kernel consists of

```text
[ alpha q    b     ]
[ gamma q    delta ],

alpha:W_m->U, b:V->U, gamma:W_m->L, delta:V->L.           (4)
```

By the localness hypothesis this scalar kernel is the Jacobson
radical. Every map in (4) lands in ann_M E. No ordinary-top
condition is needed for this last assertion.

## 2. A full family of maps into R1

The actual directed maps from W_m to R1 have basis

```text
ell_i: tower head i -> a'-c,       1<=i<=m,
d_i:   tower head i -> d,          1<=i<=m,
j_A:   W_m -> A -> R1.
```

The T_z summand of V supplies two more maps ell_* and d_* with
the same head images a'-c and d. These maps and the ordinary
factorization statements are constructing inputs from
`2026-10-25-023143-the-loopless-negative-unit-tower-retains-an-actual-cut-target-return.md`.

Compose the first maps with q on first U and keep the two second
maps. Their sum defines

```text
Theta_0:E^(2m+3) -> R1.                                 (5)
```

This map is full for the present G. The ordinary factorization of
P0+P2^3->R1 through the old directed maps uses only a lift of the
ordinary cover P_W->W_m into U. Such a lift exists because P_W
is projective and q is onto; it need not be an inclusion. Thus
the ordinary cover still factors (5). All maps from R,Z,S2 lift
that ordinary cover. Maps from E factor the quotient W_m+V in
(3); the displayed directed basis handles their directed parts,
while the other parts factor the retained ordinary sources.

Every component of (5) kills the second X summand in ann E.
The first components ignore all second V. On the C=T_z coordinate
of (1), the two remaining maps give respectively

```text
-(1-f)h eta=0,       -h^2 eta=0,                         (6)
```

by (2). In particular this vanishing is independent of q and U.

## 3. Selecting a minimal subcover preserves the second X

Put A_E=End_B(E), J=rad A_E and F=Hom_B(E,R1), regarded as a
right A_E-module by precomposition. Fullness of (5) means that its
2m+3 component maps generate F over A_E.

Choose component maps theta_1,...,theta_t whose residue classes
form a k-basis of F/FJ. Such a subset exists because the original
classes span that quotient; one could equivalently use k-linear
combinations. Nakayama's lemma implies that these maps generate F.
Each discarded component therefore factors their sum through an
actual matrix of E-endomorphisms. Consequently

```text
Theta:E^t -> R1,       1<=t<=2m+3,                        (7)
```

is still full on every retained source, not merely on E. It is
right minimal: if Theta psi=Theta, reduction modulo J makes the
scalar matrix of psi the identity, hence psi is invertible in
Mat_t(A_E). Applying H to (7) gives a projective cover of H(R1).

The value t can depend on the first epimorphism q. This argument
does not claim that all 2m+3 original generators remain minimal.
What it preserves is (6), because each chosen component still
kills the second X.

Let C=ker Theta and C_ann=C intersect (ann E)^t. Every map from
an inflated retained source to C lands in C_ann. For a map E->C,
write its coordinate maps as lambda_j id_E plus a map in J.
Composing with Theta gives

```text
sum_j lambda_j theta_j + sum_j theta_j r_j=0,    r_j in J.
```

Reduction in F/FJ forces every lambda_j=0. Formula (4) then shows
that this map also lands in C_ann. Thus inclusion gives a natural
isomorphism of represented modules

```text
H(C_ann) = H(C).                                        (8)
```

Since L=X+(R0+J_(1-f)) as actual inflated modules and (6) kills
each X coordinate, the annihilator kernel literally splits as

```text
C_ann=X^t+C_rest.
```

We have therefore constructed

```text
H(X)^t | Omega H(R1).                                   (9)
```

In particular the projective cover (7) has nonzero kernel, because
the retained R detects the nonzero module X. Hence H(R1) is not
projective.

## 4. The full X cover returns R1 for the same arbitrary first map

Use the ordinary cover

```text
rho:U_X=(I tensor_k P0)+P1 -> X,
rho(i tensor e0)=i,       rho(e1)=1,
```

and append the actual socle maps:

```text
q_X:U_X+Z+S2^d -> X,
q_X(u,z,t)=rho(u)+j_zeta(z)+t.                           (10)
```

The complete ordinary maps and kernel are supplied by
`2026-10-25-023143-the-retained-simple-and-coefficient-row-have-explicit-projective-kernels.md`,
Sections 2--3. They give

```text
ker q_X = R1+R0+B01^(d-2)+S2,
B01=ker[P0 -> (k,k,0; a=1,b=0)].                         (11)
```

For example the R1 section in that proof is the P1-coordinate
graph `v -> (v,0,-rho(v)_2)`. All modules and maps in (10)--(11)
are inflated, so this is a B-linear direct summand for every q.

Fullness of (10) also holds for the present generator. Maps from
R lift rho, all maps from Z are multiples of j_zeta, and S2 maps
are the appended terminal coefficients. For E use exactly the
quotient W_m+V in (3). The supplied maps W_m->X factor through
old projectives and S2. The projective summands of V lift rho;
its T_z summand factors through P1 by a'-c and the invertibility
of 1-x. These factorizations depend on the ordinary quotient
W_m+V and not on U or q. Thus H applied to (10) is exact, with
projective middle term, and its kernel contains H(R1) by (11).

## 5. The uniform obstruction

If H(R1) had finite projective dimension a, then a>=1 by Section 3.
Equation (9) would give finite projective dimension b=pd H(X)
with b<=a-1. The exact presentation (10), whose kernel contains
H(R1), gives

```text
a <= max{b-1,0}.
```

This contradicts a>=1 and b<=a-1. Therefore H(R1) and H(X) have
infinite projective dimension, and End_B(G) has infinite global
dimension.

This theorem holds for every first epimorphism q:U->W_m satisfying
the stated localness and nonzero-kernel hypotheses. No dimension,
ordinary-projectivity, split-target, activation-rank, or first-Hom
factorization assumption is imposed on U. It is not a theorem
about other second sources: deleting or changing L can remove the
specific summand (1) on which the argument rests.

## 6. The opposite-corner twist as an exact specialization

The r-twisted pushout source is constructed in
`2026-10-25-032359-an-opposite-corner-pushout-reverses-the-incoming-hom-defect.md`.
It has kernel B_b and defining relation

```text
D eta-C(h eta)-Y_m(f eta)=P0(r eta).
```

The source and Z-boundary proof gives delta(U_r)=-1. The supplied
Hom theorem
`2026-10-25-032359-the-opposite-corner-attachment-factors-all-evaluator-loops.md`
proves

```text
Hom(W_m,U_r)=[add R](W_m,U_r),
Hom(T_z,U_r)=[add R](T_z,U_r),
```

with ordinary radical image, split localness of its evaluator,
and actual factorization of every evaluator radical endomorphism
through R+S2. These are constructing inputs, not rechecked here.

For this particular source the independent directed-head functionals
kill radical precomposition, by those radical-image statements and
L subset rad V. Thus all 2m+3 maps in (5) remain minimal, so
t=2m+3 in (7)--(9). Its actual kernel is ker Theta with sourcewise
annihilator reduction (8), and that reduction contains the literal
second X^(2m+3). The uniform proof closes this source even though
its evaluator-loop space is zero.

The general determinant formula of
`2026-10-25-032359-full-evaluation-has-an-exact-two-quotient-determinant-formula.md` gives

```text
det C(End_B(R+Z+S2+E_r))=-(m+3-d).
```

At m=d-2 it is -1, but the construction above proves infinite
global dimension. This is a new fixed-second-kernel return, not
an inherited verdict from an earlier first evaluator.

Source provenance: frozen scratch SHA256 `c84521210645b9ec826137920cdf6a74468912c895d45818aee60d3883ce9254` before date, link, and current-status normalization.
