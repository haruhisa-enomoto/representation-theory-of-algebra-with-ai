# A structural criterion for the bimodule lifting step

Date: 2026-10-19T23:01:53+09:00
Agent: /root
Status: proved/agent for the factorization criterion and sufficient seed theorem below; not independently audited or owner-checked

The audience is assumed to know stable module categories, derived induction,
and the triangular-algebra comparison criterion. All algebras and modules
are finite-dimensional over a field k, modules are left modules, and
D=Hom_k(-,k). A perfect complex means a bounded complex of finite projectives.

This investigation reorganizes the existing construction into a general
seed theorem. It does not construct a new smaller counterexample. The
factorization calculation generalizes the trace tests already used in the
[proper-corner obstruction](2026-10-10-000739-proper-skew-seed-corner-obstruction.md),
Sections 2 and 4. The lifting mechanism is the derived-induction and stable
duality argument of OpenAI, Kitamura and Tang, not a new replacement for it.

## 1. A matrix criterion for perfect factorization

Let B be split basic and Iwanaga–Gorenstein. Fix primitive orthogonal
idempotents e_1,...,e_s and an automorphism theta fixing them individually.
Let chi_p:B→k be the character at e_p. Put

```text
T_theta[i,j] = tr_k(theta | e_i B e_j),
eta_theta:B→(DB)_theta,  b↦chi_p(b) chi_p.
```

The subscript denotes a right twist; the ordinary dual actions are
(a f)(x)=f(xa) and (f b)(x)=f(bx). Since theta fixes the primitive
idempotents, chi_p theta=chi_p and eta_theta is a bimodule map. Let u_p be
the row vector with entry one at p and zero elsewhere. Matrix row spaces
are taken over k, so traces are interpreted in the given characteristic.

**Proposition.** The following are equivalent:

1. eta_theta factors in D^b(B^e) through a perfect complex;
2. eta_theta factors by ordinary bimodule maps through add(DB tensor_k B);
3. u_p belongs to the row space of T_theta.

For 1⇒2 use the finite coinduction argument in Tang's Lemma
`lem:factor` (source locators below), replacing its bound four by any
finite common injective-dimension bound for B. Coinducing the left side
replaces each projective bimodule by a bounded complex in add(DB tensor B).
The vanishings

```text
Ext^i_(B^e)(B,DB tensor B)=0,
Ext^i_(B^e)(DB tensor B,(DB)_theta)=0       (i>0)
```

allow both derived arrows to be represented by maps between complexes
whose source and target are in degree zero. Their composite factors
through the degree-zero term. Conversely, DB has finite left projective
dimension, so DB tensor B is perfect over B^e. This proves 2⇒1.

Here is the full calculation for 2⇔3. Identify DB tensor B with Hom_k(B,B)
by f tensor c ↦ [x↦f(x)c]. Every map alpha:B→DB tensor B is determined by
a right B-linear operator, hence by left multiplication L_d for some d∈B.
For a basis (b_i) and its dual (b_i*) this gives

```text
alpha(1) = sum_i b_i* tensor d b_i.
```

Every map beta:DB tensor B→(DB)_theta has the form

```text
beta(f tensor c) = f b' theta(c)
```

for some b'∈B. Thus, with c=b' theta(d),

```text
(beta alpha)(1)(x) = tr_k(L_c theta R_x).
```

Every c occurs (take b'=1 and d=theta^{-1}(c)). Finite sums of such
composites are still of this form; factorizations through summands are
included by inserting the summand inclusion and projection.

If c or x is radical, L_c theta R_x strictly raises the radical filtration
and has trace zero. Write c modulo the radical as sum_i c_i e_i. Then

```text
tr_k(L_c theta R_(e_j)) = sum_i c_i T_theta[i,j].
```

Both chi_p and these trace functionals vanish on rad B. Equality of the
functionals is therefore equivalent to (c_i) T_theta=u_p. Since a map
out of the regular bimodule is determined by its value at one, this proves
2⇔3.

This statement is stronger than requiring every corner trace to vanish.
A zero p-th column is already sufficient for nonfactorization; the exact
condition is failure of membership of u_p in the row space.

## 2. What stable duality does

Let E be symmetric and U an invertible E-bimodule with UX≅X. Suppose I is
a stable bimodule object represented by a module projective separately on
both E-sides. Put S=Hom_k(X,X) with its usual E-bimodule structure.
Suppose we have maps

```text
I --phi→ S --b→ U
```

whose composite is nonzero in the stable category of E^e. Since E^e is
symmetric, its Serre functor is [-1]. The transpose under Serre duality of

```text
phi_*: stable Hom_(E^e)(U[1],I) → stable Hom_(E^e)(U[1],S)
```

is

```text
stable Hom_(E^e)(S,U) → stable Hom_(E^e)(I,U),   b↦b phi.
```

Thus phi_* is nonzero. Choose beta:U[1]→I with phi beta nonzero.
Stable tensor–Hom adjunction identifies this composite with

```text
X[1] → IX → X.
```

Consequently beta[-1] evaluates to a nonzero map X→IX[-1]. This proves
the required lifting assertion without solving for the coefficients of
beta. Stable adjunction applies here because the source bimodules are
projective on both sides; it is not being asserted for arbitrary sources.

This is a general sufficient duality test. It is not a claim that every
map on X lifts, or that nonfactorization of a seed character is necessary
for every possible choice of lifting functor.

## 3. A sufficient seed theorem

Assume k contains an element of infinite multiplicative order. Let B be
split basic Iwanaga–Gorenstein, and X its one-dimensional simple at e_p.
Assume, for an integer r≥3,

```text
Ext_B^n(X,X)=0 for n>0,
Ext_B^n(X,B)=DX for n=r, and zero for all other n≥0,
```

where the second identification includes the right B-action. Suppose an
automorphism theta fixes the chosen primitive idempotents and

```text
u_p is not in row(T_theta).
```

**Theorem.** These data yield a finite-dimensional triangular ARC
counterexample with symmetric diagonal algebra E=B⋉DB. No tensor-product
hypothesis on B is required.

Here is the construction and proof. Inflate X along E→B. Dualizing the
regular-Ext calculation gives DB tensor_B^L X≅X[r]. The coefficient
sequence for E yields

```text
X[r] → J=E tensor_B^L X → X --t→ X[r+1].
```

Adjunction identifies Hom(J,X[n]) with Hom_(D(B))(X,X[n]), concentrated
in degree zero. Its long exact sequence gives Ext_E^*(X,X)=k[t],
|t|=d=r+1. In particular X is nonprojective.

Let I be the stable image of E tensor_B^L E in the singularity category
of E^e, and Y a finite separately projective representative of I[-1].
Such a representative exists: E restricts to finite-projective-dimension
modules on both B-sides; an induced bar complex has an eventually
separately projective cokernel, and finite bimodule cosyzygies realize
the required shift while preserving separate projectivity. Evaluation
gives YX≅J[-1] stably.

Put H^n=stable Hom_E(X,X[n]) and W^n=stable Hom_E(X,YX[n]). Symmetric
duality gives H^n=k in degrees dm and -dm-1 (m≥0) and zero otherwise.
Multiplication by t is an isomorphism along the positive and negative
strings away from their endpoints. The triangle therefore gives

```text
0 → coker(t:H^(n-2)→H^(n+d-2)) → W^n
  → ker(t:H^(n-1)→H^(n+d-1)) → 0,

W^n=k for n=2-d and n=0; W^n=0 otherwise.
```

Since d≥4, we have W^-1=0, W^0=k and W^n=0 for n>0. This is the precise
reason for the lower bound r≥3 in this theorem.

Extend theta to E by the contragredient action on DB. Let sigma_H fix B
and multiply DB by H∈k^×, and put U_H=E_(sigma_H theta). These twists
fix X. We put the common theta in the branch twists, as in Tang, rather
than in I as in Kitamura; this makes the following restriction literal.

The multiplication augmentation followed by the character defines
phi:I→S=Hom_k(X,X). The character chi_p, viewed as an element of DB⊂E,
defines the socle inclusion b:S→U_H. If b phi vanished stably, its
derived representative would factor through a perfect E^e-complex.
Restriction to B^e preserves perfect objects because E has finite
projective dimension on both B-sides. Include the outer B factors in the
induced bar complex and project Res(U_H) onto (DB)_theta. The resulting
composite is precisely eta_theta. Section 1 excludes its perfect
factorization. Thus b phi is nonzero for every H, and Section 2 produces
g_H:U_H→Y with nonzero stable evaluation on X.

The common automorphism theta acts on t by some scalar a∈k^×. Scaling
the dual ideal by H acts on t by H^{-1}, by naturality of the coefficient
triangle. Thus U_H acts on t by a H^{-1}. Choose H_1,H_2 whose ratio has
infinite multiplicative order. The two eigenvalues have distinct m-th
powers for every m>0.

Normalize the evaluations of g_1,g_2 to the same w∈W^0. Choose a finite
projective bimodule P surjecting onto Y and set

```text
F=ker(U_1⊕U_2⊕P --(g_1,-g_2,pi)→Y).
```

This sequence splits on each E-side, making F separately projective.
Its evaluation gives the stable triangle FX→X²→YX→FX[1]. The preceding
W groups imply stable Hom(X,FX)=kv, with v projecting to (1,1), and
stable Hom(X,FX[n])≅(H^n)² for n>0. Surjectivity of k²→W^0 handles
the n=1 boundary. In degree dm the triangular comparison matrix has
rows ((a H_1^{-1})^m,-1) and ((a H_2^{-1})^m,-1); it is invertible.
In other positive degrees its source and target vanish, and degree zero
is surjective. The triangular comparison theorem supplies a finite
nonprojective Gorenstein-projective module Z over [[E,0],[F,E]] with
Ext^n(Z,Z⊕Lambda)=0 for every n>0.

## 4. Interpretation for the existing example

For the ten-dimensional rational seed C, the sign involution beta has
equal +1 and -1 multiplicities on every corner e_i C e_j. Hence its
corner-trace matrix is zero. With B=C tensor C and theta=beta tensor beta,
T_theta is again zero. The tensor product raises the pure regular-Ext
degree from 2 to 4; the signed trace condition is already present before
tensoring. Therefore the 200-dimensional symmetric core satisfies the
theorem with r=4 and d=5.

The two requirements have separate functions:

- the pure regular-Ext degree gives the cohomological gap;
- the corner-trace obstruction forces the maps needed to realize that
  gap by a bimodule construction.

For theta=1 on C the corner matrix is [[4,2],[2,2]], invertible over Q.
Every vertex character then lies in its row space. This recovers the
explicit untwisted factorization from the signed-seed note, rather than
merely saying that its proof of nonfactorization fails. The sign twist
changes this obstruction while preserving the relevant evaluated object.

The theorem suggests searching directly for seeds of degree r≥3 with
the row-space obstruction. Tensoring is a sufficient way to obtain the
degree, not part of the theorem's intrinsic input. No such new seed or
improved final dimension is claimed here.

## 5. Other possible simplifications and their boundaries

One might try to lift t itself to a natural central operation and take
its cone directly on bimodules. In characteristic different from two,
this cannot work through ordinary HH^5(E): odd Hochschild classes have
square zero, whereas t^2≠0. More generally the same obstruction holds
for an ordinary degree-five graded-central transformation. A twisted
operation or an even power is not excluded, but their existence is not
established by the polynomial Yoneda algebra. The degree-three version
of this obstruction was already proved in the signed-seed note,
Section 3. Lowen's characteristic-morphism framework explains the
graded-center interpretation; this is not a claimed new literature result.

A genuinely different dg route exists in the prior
earlier noncanonical gluing note,
Section 3: a six-dimensional dg bimodule over the graded dual numbers
produces a selforthogonal glued dg object. Its provenance is retained;
it was not independently audited here. Its realization by an ordinary
finite-dimensional algebra with the required regular-target Ext
vanishing remains open. Thus it does not currently replace the theorem
above as an ordinary ARC existence proof.

The signed trace may be viewed as a superdimension when theta is an
involution and char k≠2. This is an interpretation of the verified trace
formula, not an appeal to a supercategory realization theorem. Nor is
the matrix test being identified without proof with a Higman-ideal
theorem for the generally nonsymmetric seed B. The literature item
Liu–Zhou–Zimmermann on Higman ideals concerns the different
Auslander–Reiten conjecture about stable equivalences and simple-module
counts; its title alone is not evidence for the self-orthogonality ARC.

## Sources and checkable locators

- Qiyue Tang, *A note on counterexamples to homological conjectures*,
  Hexagon 2610.00143v4 (2026-10-15), local source
  `references/items/papers/tang-counterexamples-homological-hexagon-2610.00143v4/source/A_note_of_self_orthogonal_modules.tex`:
  `lem:factor` and its proof, lines 524–572; `prop:obstruction`, lines
  574–593; `prop:lift`, lines 595–635; triangular construction from line 637.
  This is the previously pinned source, SHA256
  `6649ca01792aa83a36246c40ecead88365ed86d599b370463f36c1645457b07e`.
  The general row-space equivalence is the argument in Section 1 here;
  Tang uses the sufficient zero-corner-trace case.
- [Source comparison](2026-10-19-215738-conceptual-construction-source-comparison.md)
  records the exact OpenAI and Kitamura versions and the distinction
  between moving theta to induction and moving it to the branch twists.
- [Symmetric core and induction twists](2026-10-10-132151-symmetric-core-and-permuting-induction-twists.md),
  Section 2, supplies the one-generator 200-dimensional application.
- [Signed seed and lifting obstruction](2026-10-07-202606-signed-seed-and-lifting-obstruction.md),
  Sections 3–5, supplies the odd Hochschild obstruction and the actual
  untwisted character factorization.
- Wendy Lowen, *Hochschild cohomology, the characteristic morphism and
  derived deformations*, [arXiv:0707.2602](https://arxiv.org/abs/0707.2602).
  Public abstract checked for the characteristic morphism into the
  graded centre; no further theorem from that paper is used here.

## Canonical implications

The conceptual investigation now has a sufficient seed theorem with a
small corner-trace matrix condition in place of an unexplained bimodule
lifting hypothesis. This is a generalization and reorganization of the
existing proof, not a new counterexample, an owner check, or a new
dimension bound.
