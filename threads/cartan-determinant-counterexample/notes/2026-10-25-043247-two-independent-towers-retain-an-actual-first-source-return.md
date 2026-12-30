# Two independent tower lengths and the new attached-row return

Date: 2026-10-25T04:32:47+09:00
Agent: `/root/geometric_orientation`.
The parent proposed replacing the identity second domain by W_l and
supplied the determinant specialization. `/root/graded_realization`
supplied the general degree criterion applied in Section 6. Status:
`proved/agent` over Q, not independently audited or owner-checked.
All calculations use literal maps; no computation is used.

## 1. The two-tower source

Fix arbitrary positive integers m,l. Retain the actual opposite-corner
pushout q_m:U_m->W_m with kernel K=B_b, but take

```text
D=W_l,       M=Hom_k(W_l,K),       B=R semidirect M,
E=U_m(first)+W_l(second),
(u,t)theta=(theta(t),0),
G=R+Z+S2+E,       H=Hom_B(G,-).
```

Thus EM=K(first), ann E=U_m(first), and E/EM=W_m+W_l. Neither
tower length is identified with the other.

The constructing inputs are the opposite-corner presentation and
ordinary map calculations in
[OPPOSITE-CORNER-ATTACHMENT-AND-TRANSFER-FACTORIZATION.md](2026-10-25-032359-the-opposite-corner-attachment-factors-all-evaluator-loops.md),
the first-source cover in
[EVALUATOR-SIMPLE-AND-FIRST-SOURCE-COVER.md](2026-10-25-032359-the-identity-domain-source-has-full-first-source-and-simple-covers.md),
and the actual first-component attached-row kernel in
[A-APPROXIMATION-AND-DEGREE-OBSTRUCTION.md](2026-10-25-032359-the-identity-domain-construction-has-incompatible-projective-dimension-bounds.md).
The new work is the unequal-length source lifting and its enlarged
A approximation. No singularity verdict is transported from the
old choice D=A_C.

## 2. Actual cross-tower projective factorizations

The target U_m has the literal relations

```text
D eta-C(h eta)-Y_m(f eta)=P0(r eta),
C J_(1-f)=0,
Y_i z=Y_(i-1)f,                         2<=i<=m,
```

and no relation killing Y_1z. The supplied target calculation proves
that every vector v in (U_m)_2 with vz=0 has directed part in

```text
P0 span(aa'-ac,ba',ad).                                  (1)
```

It has no C,D,Y_i head component. Its remaining output is a
coefficient-terminal vector. Each vector in (1) kills f. Its
literal old-projective lifts can be chosen to kill f as well:

```text
aa'-ac:  T_z -> P1, head |-> a'-c, then a:P1->P0;
ad:      T_z -> P1, head |-> d, then a;
ba':     T_z -> P1, head |-> a'-c, then b,
         plus the coefficient correction through P2.
```

The correction in the last line restores J02(1), since
b(a'-c)=ba'-J02(1). Coefficient outputs lift through coefficient
vectors in P2, followed by the corresponding projective-coordinate
map to U_m. All these lifts kill f before reaching U_m.

Now let Y_l->U_m have head images v_1,...,v_l. Its first relation
gives v_1z=0, so (1) implies v_1f=0. Inductively

```text
v_i z=v_(i-1)f=0
```

gives the same conclusion and the same lift for every source head.
The lifts just displayed therefore define an actual map from Y_l
to a sum of P1 and P2. They kill the two f-row components of the
pushout attachment defining W_l, so extend across W_l by zero on
Q_A. Subtracting this projective factorization from a map W_l->U_m
leaves a map through A.

The remaining target calculation Hom_R(A,U_m) is independent of
l. Its exact directed map is the scalar canonical map

```text
J_f -> P0(fT),       c -> P0 ac,       d -> P0 ad,          (2)
```

with arbitrary coefficient-terminal corrections on c,d. For
precision, the normal forms in the supplied proof have independent
P0,T; C,fT; and Y_i,T coefficient rows at vertex one, with C,fI
at vertex zero. The c product equation first excludes D and Y_i
heads; the requirement that the f row lift along a excludes the
C head because f is not in fI. The d equation then leaves exactly
(2). It factors A->P1->P0->U_m, and the corrections factor P2.

This proves the new cross-length statement by actual lifts:

```text
Hom_R(W_l,U_m)=[add R](W_l,U_m) for every l,m>0.           (3)
```

Every such map has ordinary radical image in U_m. In particular
(3) includes l=m, but its proof does not require this equality.

## 3. Evaluator localness and the determinant

The full k-linear evaluation identities give every endomorphism as

```text
lambda id_E + [ alpha q_m   beta ],
              [     0        0  ]
alpha:W_m->U_m,       beta:W_l->U_m.                     (4)
```

The scalar lambda is common to the action source and image, by
the rank-one evaluation maps. The scalar-zero ideal has ordinary
radical image by (3). Products raise the finite ordinary radical
filtration, so this ideal is nilpotent. Consequently End_B(E) is
split local with residue k. The nonzero M-action distinguishes E
from all retained inflated modules, giving an actual basic
six-object algebra.

Both blocks in (4) factor through inflated R by (3). The quotient
maps E->W_m and E->W_l and the annihilator inclusion U_m->E turn
the ordinary factorizations into B-factorizations. Therefore every
evaluator radical endomorphism factors through retained old
projectives; the evaluator vertex has no Gabriel loop.

Here is the determinant calculation with its actual scope. For an
inflated ordinary module F define

```text
beta(F)=h(F,Z)-h(F,R) C_R^(-1)(0,1,1)^tr,
gamma(F)=h(F,S2)-h(F,R) C_R^(-1)(0,0,1)^tr,
delta(U)=h(Z,U)-dim U_1+dim U_0.
```

Eliminating the old R block, the Z and retained S2 rows give

```text
det End_B(G)=delta(U_m) [beta(W_m+W_l)
                                  +(d-1)gamma(W_m+W_l)]. (5)
```

Indeed in the order Z,E,S2 the reduced matrix has first row
(0,delta(U_m),0), last row beginning (1-d,*,1), and middle
row beginning beta(W_m+W_l) and ending gamma(W_m+W_l).
Expansion and det C_R=-1 give (5), independently of End(E).

The supplied ordinary tower maps give, for any k>0,

```text
h(W_k,P0)=(k+2)d+3k+1,
h(W_k,P1)=(k+2)d+2k+1,
h(W_k,P2)=(k+2)d,
h(W_k,Z)=h(W_k,S2)=k+2.
```

Using C_R^(-1)(0,1,1)^tr=(2-d,d-3,2)^tr and
C_R^(-1)(0,0,1)^tr=(-1,2,-1)^tr gives

```text
beta(W_k)=k+3-2d,       gamma(W_k)=1.
```

The first pushout has delta(U_m)=-1. Therefore

```text
det End_B(G)=2d-m-l-4.                                  (6)
```

It is -1 when m+l=2d-3, for example m=d-2,l=d-1. This is an
actual basic determinant, not a matrix assigned to a decomposable
evaluator. Section 6 closes its global-dimension obligation.

## 4. All new second-domain maps to A, R0 and X

For maps W_l->A, a tower head can have directed image only in kd:
the first z relation forbids c, and each successive relation gives
the same conclusion. The d vector kills f, so these maps extend
by zero over Q_A. After subtracting them, the remaining map
factors A. Its directed part is scalar identity; the other
c,d outputs are arbitrary coefficient-terminal vectors. Thus
the complete independent directed classes are

```text
rho_l:W_l->A,
tau_i: tower head i |-> d,       1<=i<=l.                (7)
```

All remaining maps have terminal-coefficient image and factor S2.

Two additional full lifting statements will be needed. First,
every W_l->R0 lifts through (a,b):P1^2->R0. Its tower directed
choices are aa'-ac, ba', ad, with actual lifts

```text
(a'-c,0),       (J12(1),a'-c),       (d,0).              (8)
```

These kill f before projection, so they extend across W_l by
zero on Q_A. Coefficient outputs lift through the a copy. The
residual A map is its canonical inclusion through that P1_a
copy plus terminal coefficients, which lift there as well.

Second, every W_l->X factors through retained S2. For its tower
part, X is coefficient-ideal-annihilated, so the image of each
head is a coefficient-terminal vector and its coefficient radical
maps to zero. Such maps kill the f-row attachment and extend by
zero. For the residual A map, the c coefficient products generate
its entire vertex-one fT row; the target coefficient ideal acts
zero, forcing that row image to vanish. Injectivity of a and a'
in X forces the other row images to vanish too. Only the two
terminal c,d outputs remain. Thus

```text
Hom_R(W_l,R0) factors the displayed P1^2 cover,
Hom_R(W_l,X) factors retained S2.                       (9)
```

These are new-domain lifting statements. They do not assume that
the old relative covers remain full merely because the underlying
ordinary targets are unchanged.

## 5. The enlarged minimal A cover and the U return

Take m+1 first-family evaluator maps using W_m->A and its m
tower-to-d maps. Take l+1 second-family evaluator maps using
the projection E->W_l followed by the maps (7). Together they give

```text
Theta:E^(m+l+2)->A.                                    (10)
```

The ordinary Q_A->A factors the first-family canonical map, so
all old projective sources lift. Hom(Z,A)=0, and every S2 map
has coefficient-terminal image and lifts through the same first
cover. The complete W_m and W_l descriptions in (7) cover all
E maps; coefficient corrections factor the already covered S2.
Hence (10) is full.

It is minimal. The first and second families have independent
directed-head functionals on their respective W_m,W_l quotients.
Precomposition with (4) kills all these functionals: the second
row is zero, while both first-row blocks have ordinary radical
image by (3). Thus the scalar-residue matrix of an endomorphism
fixing (10) is the identity.

For a map E->ker Theta, apply these same independent functionals
to the scalar operators in its coordinate maps to E. Every scalar
is zero, so its image lies in U_m^(m+l+2). Inflated sources
already have annihilator-valued image. Therefore the inclusion
of the annihilator kernel induces a natural equality after H.

Let C_A,m be the ordinary kernel of the first-family map
U_m^(m+1)->A. The entire second family vanishes on ann E=U_m.
Consequently the annihilator kernel is the actual inflated sum

```text
C_A,m + U_m^(l+1).
```

We have constructed the exact minimal projective sequence

```text
0 -> H(C_A,m)+H(U_m)^(l+1)
  -> H(E)^(m+l+2) -> H(A) -> 0.                         (11)
```

This is a new return caused by the nonzero second-family maps.
No exactness of the earlier extension describing C_A,m is needed.

## 6. The completed degree obstruction

The following argument is the general criterion supplied by
`/root/graded_realization` in
[EVALUATOR-LOOPS-AND-SECOND-DOMAIN-RETURNS.md](2026-10-25-043247-second-domain-maps-give-exact-evaluator-loops-and-kernel-returns.md),
applied to the literal lifts above.

The ordinary projective cover of U_m is full for the new G:
all E maps factor W_m+W_l, and (3) factors both into U_m through
ordinary projectives. Its exact kernel is

```text
X+Jrest+S2^(m-1).
```

The old explicit full X map has projective source U_X+Z+S2^d
and kernel R1+R0+B01^(d-2)+S2. It remains full because both
W_m and W_l map into X through S2 by (9). Finally the ordinary
(a,b):P1^2->R0 remains full by (8), with kernel Jrest+A.

Suppose all relevant H modules had finite projective dimension,
and write a=pd H(A), r0=pd H(R0), x0=pd H(X), u0=pd H(U_m).
The minimal cover (11) has a nonzero kernel, so a>=1 and

```text
a>=u0+1.
```

The three full covers just described give successively

```text
r0>=a+1,       x0>=r0+1,       u0>=x0+1.
```

These are incompatible. Thus the algebra has infinite global
dimension for every pair m,l>0, including all negative-unit
choices in (6). The proof uses the actual new second-family
return (11), even though every evaluator loop factors through R.

## Provenance

Promoted by /root from the frozen constructing proof. Original SHA256: `5d39f56d81d2d18b0064ee232d116b90a9c9f686e9d4fd17e6428f91df0f93b6`. No independent mathematical audit was performed.
