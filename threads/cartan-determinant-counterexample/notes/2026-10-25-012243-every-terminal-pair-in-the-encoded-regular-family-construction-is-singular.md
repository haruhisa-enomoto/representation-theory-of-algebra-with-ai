# A saturated terminal ideal forces an attached-row return

Date: 2026-10-25T01:22:43+09:00
Agent: /root/graded_realization
Recorded by: /root
Coauthor construction: /root proposed the projective terminal-ideal
boundary and the normalization of a nonzero augmentation; /root/field_reductions
constructed the complementary exact loop criterion. Status: proved/agent,
not independently audited or owner-checked. This is a new construction
from the supplied source and operator maps, not a review of the preceding
fixed-action proof. No computation is used.

The preceding fixed-action construction is
`2026-10-25-012243-the-idempotent-repair-returns-its-attached-augmentation-row.md`. The complementary exact criterion is
`2026-10-25-012243-a-proper-terminal-row-ideal-retains-the-evaluator-loop.md`, SHA256
`d6e5b6763ae40ff96f26a6bda27b849125fe2ec5397e5df3d4af389d17856e8b`.
The coefficient algebra, source conventions, and actual basicness are
those of the encoded regular-family source cited in these notes.

## 1. Scope and the normalized terminal

Keep the fixed split coefficient algebra T over Q, its augmentation
epsilon, I=ker epsilon, and the primitive augmentation idempotent f.
In particular fTf=kf and epsilon(f)=1. The diagonal generator x has
left annihilator fT. Allow arbitrary terminal coefficients u0,v0 in fT,
so xu0=xv0=0. The ordinary algebra R retains the same coefficient
Peirce spaces, the right c,d actions by x,y, and the cocycles
bc=z02(1), bd=z02(y); only the left c,d actions are changed to u0,v0.
Retain the regular-projective coefficient family and the inflated Z:

```text
G=R_inflated ⊕ direct sum_i E_(C_i) ⊕ Z,
H=Hom_B(G,-),   Lambda=End_B(G),
Z=(0,k,k; a'=1,c=d=0).
```

Here C_i range over the indecomposable right T-projectives. In particular
U_i=C_i tensor_T U is R-projective, and

```text
E_i/E_iM = X_i(first) ⊕ U_i(second),
X_i=(C_i I,C_i,C_i),
ann_M E_i=U_i(first) ⊕ K_i(second).
```

Assume for now that u0T+v0T=fT. By the supplied coefficient lemma,
at least one of u0,v0 has nonzero augmentation. Reorder the two terminal
generators of K_D=ker(P1→Z), and scale the first, so that their actions
are u and v with epsilon(u)=1. This is only a choice of basis in the
ordinary kernel module; it does not change the directed presentation of R.
Denote the resulting terminal generators by kappa and lambda. They satisfy

```text
kappa z2j(t)=u t,       lambda z2j(t)=v t.
```

Since u,v lie in fT and fTf=kf,

```text
uf=f,   u²=u,   uT=fT,   uI=fI,   uv=v.                 (1)
```

Indeed uf=epsilon(u)f=f, so fT is contained in uT and the reverse
inclusion is immediate. For every w in fT one has uw=ufw=fw=w.
This proves all the identities, including the one on I.

There is consequently an actual R-direct sum

```text
K_D=J_(1-u) ⊕ A,
A=J_f ⊕ k kappa ⊕ k lambda,
J_f=(fT,fT,fT).                                         (2)
```

Projection onto the first summand is left multiplication by 1-u on
the coefficient row and zero on the two terminal generators. Their
products are killed by that projection because (1-u)u=(1-u)v=0.

## 2. Full cover and actual kernel maps

Let nu:P0→J1 be the coefficient-row map taking e0 to 1. The ordinary
projective epimorphism

```text
q_A:P0 ⊕ P2_kappa ⊕ P2_lambda → A,
e0↦u,    e2_kappa↦kappa,    e2_lambda↦lambda              (3)
```

is full for the actual generator G. To see this, a map X_i→A has
coefficient-row image because a':(X_i)1→(X_i)2 is onto. Thus terminal
heads in A2 cannot occur in the image. This argument also applies to Z,
and does not require u,v to be linearly independent. The coefficient maps
are precisely

```text
Hom_R(X_i,J_f)=Hom_T(C_i,fT).
```

For any such map, include its fT-valued coefficient parameter in T to
obtain X_i→X⊂P2_kappa. Its composite with (3) is the required map,
because left multiplication by u fixes fT. The same factorization
works for every Z→J_f, using its augmentation-socle parameter. Finally,
maps from U_i and from old R-projectives lift because these sources
are R-projective. These factorizations are B-linear through the two
quotient components of E_i, so they prove fullness, not just an
ordinary R-cover statement.

The terminal-head coordinates in ker q_A vanish. Its equation is

```text
u nu(p)+u xi+v eta=0,
(p,xi,eta) in P0 ⊕ X ⊕ X.                              (4)
```

Use the R-linear shear xi'=xi+v eta. Since uv=v, (4) becomes
u nu(p)+u xi'=0. The quotient J_f/uX is the vertex-zero augmentation
simple: uX=(fI,fT,fT). Hence p belongs to R0=rad P0. Conversely
u nu(R0) is contained in uX. The mutually inverse R-linear maps are

```text
R0 ⊕ X ⊕ (1-u)X → ker q_A,
(r,eta,z) ↦ (r, -u nu(r)+z-v eta, eta),

ker q_A → R0 ⊕ X ⊕ (1-u)X,
(p,xi,eta) ↦ (p,eta,(1-u)(xi+v eta)).                    (5)
```

All modules in (5) are inflated, so these are also B-linear maps.
Fullness of (3) gives the exact projective presentation

```text
0 → H(R0) ⊕ H(X) ⊕ H((1-u)X)
  → H(P0) ⊕ H(P2)^2 → H(A) → 0.                        (6)
```

## 3. The reverse return and nonprojectivity

For the original, unnormalized c,d basis, the full ordinary cover
(a,b):P1²→R0 has kernel K_D through the maps

```text
j ↦ (-xj,j),
c ↦ (-z12(1),c),
d ↦ (-z12(y),d).                                       (7)
```

The coefficient products in (7) are exactly u0,v0 because xu0=xv0=0.
This identification is therefore valid for every current pair, including
dependent or zero terminal coefficients. Its fullness follows directly:
the coefficient-annihilated sources X_i,Z can have no directed a,b
component at vertex one because 1,x are independent; their a' maps
are onto; their coefficient-row maps lift through a:J1→J0. The
second U_i components and old projective sources lift by projectivity.
Thus

```text
0 → H(K_D) → H(P1)^2 → H(R0) → 0                       (8)
```

is exact, and its kernel contains H(A) as an actual summand by (2).

The module A contains no nonzero R-projective submodule. A map from P0
or P1 into A kills a nonzero coefficient row because A0,A1 are killed
by the coefficient ideal. A map P2→A takes the generator to a coefficient
vector plus a linear combination of kappa,lambda. Its action on the
coefficient copy J21=T is left multiplication by a member of fT. The
image is contained in the proper subspace fT, so this map cannot be
injective. Properness follows also from x≠0 and xf=0.

Use the supplied split-basic source list. If H(A) were projective,
evaluation at the inflated regular R would express A as a sum of the
annihilator modules of indecomposable source summands. An old Pi gives
an R-projective submodule, and every ann E_i contains its nonzero
R-projective U_i(first), both impossible. A sum of Z copies has zero
vertex-zero component, whereas A0=fT≠0. Thus H(A) is nonprojective.

If pd H(A)=m<infinity, then m≥1. From (6), pd H(R0)≤m-1. From (8),
pd H(K_D)≤max(m-2,0). Since H(A) is a summand of H(K_D), this is a
contradiction. Consequently

```text
pd H(A)=pd H(K_D)=infinity,
gldim Lambda=infinity.                                  (9)
```

There is also an ordinary source consequence. Before applying H, the
same two projective sequences have kernels R0⊕X⊕(1-u)X and K_D,
respectively, with A a summand of K_D. Since A is a nonzero module
containing no nonzero R-projective submodule, A is not R-projective.
The identical finite-projective-dimension contradiction gives

```text
pd_R A=pd_R K_D=infinity,     gldim R=infinity.            (10)
```

This uses the literal ordinary sequences and requires neither the
evaluator basicness input nor a restriction argument from Lambda.
It is a further source-level obstruction for every saturated pair.

## 4. The precise projective-ideal hypothesis behind the maps

There is a slightly broader sufficient condition that explains the
mechanism without fixing a cyclic generator. Suppose, in the same
source and regular-family construction, that the terminal right ideal

```text
P=uT+vT=eT
```

is a direct summand of T for an idempotent e with epsilon(e)=1. Assume
the actual source/operator/basicness inputs above, and xu=xv=0 with
x≠0. Then e≠1. The right-T epimorphism

```text
theta:T²→eT,       (r,s)↦ur+vs
```

has a right-T section sigma. It restricts to an R-linear section
sigma_X:X_e→X²: at vertex zero, sigma(eI) lies in I⊕I, and at vertices
one and two it commutes with the right actions of x,y. The attached
module A_P=J_e+c+d is a direct summand of K_D. Its full cover
P0⊕P2²→A_P takes e0 to e and the terminal projective tops to c,d.
Fullness follows by lifting coefficient maps through theta and sigma.

The kernel equation is e nu(p)+theta_X(xi,eta)=0. Again p lies in R0,
and the actual graph section

```text
r ↦ (r,-sigma_X(e nu(r)))
```

splits its projection onto R0. More precisely the kernel is
R0⊕ker theta_X. The nonprojectivity and two projective-sequence
argument of Section 3 apply verbatim, with eT in place of fT, both
before and after applying H. In particular this sufficient condition
also forces the ordinary source R to have infinite global dimension.

The split inclusion P→T is a real hypothesis here. Projectivity of P
as an abstract right T-module gives a section of theta but does not
give an R-projection K_D→A_P. A projective right ideal can be embedded
nonsplit in T: in the upper triangular two-by-two algebra, the arrow
ideal kE12 is isomorphic to the projective E22T but contains no nonzero
idempotent and is not a summand of T. Thus this note does not claim a
return merely from projectivity of uT+vT.

In the fixed encoded source this distinction disappears in the saturated
case: P=fT, and the normalized element u supplies the actual idempotent
projection used in (5).

## 5. The complete terminal-pair boundary for this fixed source

The constructing field-agent criterion cited at the start proves that
for arbitrary u0,v0∈fT, the E_f vertex has a literal Gabriel loop exactly
when both augmentations vanish, equivalently when u0T+v0T is proper in
fT. That criterion uses actual reverse-map multiplication and the full
old-projective/Z factorization ideal; it is not a numerical loop test.

The remaining case is exactly the saturated case proved in Sections
1–3. Therefore every choice u0,v0∈fT in this fixed encoded source,
with this unchanged full regular-projective evaluator family and retained
R,Z, has infinite global dimension: either the exact loop remains or
the attached-row return (6)–(8) remains.

This conclusion is confined to the stated source and generator. It does
not cover arbitrary finite-global-dimension coefficient algebras,
arbitrary projective right ideals, different evaluator families, or
additional/deleted source objects. Within this construction, changing
only the two left terminal coefficients cannot repair the source.

Source provenance: frozen scratch SHA256 `eb4a71425bd0f4449c5d2394711ef9eb8e7f6f4f99d1d9dcd2cc2ab08b2a1f9b` before date, link, and record normalization.
