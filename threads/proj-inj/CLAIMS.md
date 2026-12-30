# Durable claims: Proj=Inj conjecture

### 1. Wakamatsu defect reversal and the one-sided form of PIC

Status: proved/agent

Statement: Let `A` be an Artin algebra, let `T_A` be a basic Wakamatsu
tilting module, and put `Gamma=End_A(T)`. Define the defect

```text
d_A(T)=|T_A|-|A|.
```

Regard the Wakamatsu dual `_Gamma T` as a right `Gamma^op`-module. Then

```text
d_(Gamma^op)(T)=-d_A(T).
```

Consequently the universal Proj=Inj conjecture is equivalent to either of
the following one-sided statements:

```text
every Wakamatsu tilting module has d >= 0;
every Wakamatsu tilting module has d <= 0.
```

In particular, any counterexample to `PIC_all` canonically gives a
rank-deficient counterexample after applying Wakamatsu duality if necessary.
This is a universal, algebra-changing reduction and supplies no analogous
fixed-algebra equivalence.

Evidence:
- [`2026-07-21-074555-defect-reduction-and-triangular-constructions.md`](notes/2026-07-21-074555-defect-reduction-and-triangular-constructions.md)

Dependencies: Enomoto's Wakamatsu duality, arXiv:2301.13498v2, TeX lines
452--455 and 1073--1078

### 2. Defect additivity for triangular Wakamatsu gluing

Status: proved/agent

Statement: Let `A` and `B` be Artin algebras, let `_B U_A` be a finitely
generated bimodule, and put

```text
R = [ A  0 ] .
    [ U  B ]
```

For basic finitely generated left modules `C1` over `A` and `C2` over `B`,
let

```text
p(C1,C2) = (C1, (U tensor_A C1) direct-sum C2)
```

with its standard left `R`-module structure. Then

```text
|p(C1,C2)|=|C1|+|C2|,
d_R(p(C1,C2))=d_A(C1)+d_B(C2).
```

If `C1` and `C2` are Wakamatsu tilting and `U` satisfies the weak
compatibility hypothesis of Bennis--El Maaouy--Garcia Rozas--Oyonarte,
then `p(C1,C2)` is Wakamatsu tilting. Hence this construction cannot produce
a PIC counterexample from two PIC-satisfying components; if its output has
negative defect, at least one component already has negative defect.

Evidence:
- [`2026-07-21-074555-defect-reduction-and-triangular-constructions.md`](notes/2026-07-21-074555-defect-reduction-and-triangular-constructions.md)

Dependencies: Bennis--El Maaouy--Garcia Rozas--Oyonarte,
arXiv:2106.10780v1, TeX lines 286--314, 385--395, 555--625, and 743--765

### 3. Higher kernels force Proj=Inj rank equality

Status: proved/agent

Statement: Let `E` be an idempotent-complete Hom-finite Krull--Schmidt exact
category over a commutative Artinian ring, with projective generator `P` and
injective cogenerator `I`. If `E` has a full additive subcategory containing
`add(P)` and having `(n-1)`-kernels for some finite `n>=0`, then

```text
|P|=|I|.
```

Consequently, if a Wakamatsu tilting module `T_A` violates PIC, its associated
exact category `X_T` has no such higher-kernel subcategory. Moreover, for
every `M in X_T` with `A in add(M)`,

```text
gl.dim End_A(M)=infinity.
```

Evidence:
- [`2026-07-21-075352-higher-kernel-obstruction.md`](notes/2026-07-21-075352-higher-kernel-obstruction.md)

Dependencies: Enomoto, arXiv:1610.07589v3, TeX lines 945--963,
979--1007, 1032--1073, and 1076--1105

### 4. Self-injective Proj=Inj is the second Tachikawa conjecture

Status: proved/agent

Statement: Let `A` be a self-injective Artin algebra. Then

```text
PIC(A) <=> TC2(A),
```

where `TC2(A)` says that every self-orthogonal finitely generated right
`A`-module is projective. More explicitly, a nonprojective self-orthogonal
module `M` gives the Wakamatsu tilting PIC witness `A direct-sum M`.
Conversely, under `TC2(A)`, a Wakamatsu tilting module is projective, and its
coresolution of the injective module `A` splits at the first step, forcing it
to have exactly the projective summands of `A`.

Evidence:
- [`2026-07-21-075707-self-injective-equivalence.md`](notes/2026-07-21-075707-self-injective-equivalence.md)

Dependencies: [`homological-implications:11`](../homological-implications/CLAIMS.md#11-fixed-algebra-tachikawa-relations)

### 5. Two-sided tau-rigidity forces Proj=Inj rank equality

Status: proved/agent

Statement: Let `T_A` be a basic Wakamatsu tilting module, put
`Gamma=End_A(T)`, and regard the Wakamatsu dual `_Gamma T` as a right
`B=Gamma^op`-module. Then

```text
T_A is tau-rigid <=> pd_A(T)<=1,
T_B is tau-rigid <=> pd_B(T)<=1.
```

If both sides are tau-rigid, then `|T_A|=|A|`. More sharply, positive defect
`d_A(T)>0` forces `T_A` not to be tau-rigid and `pd_A(T)>1`, while negative
defect forces the Wakamatsu dual `T_B` not to be tau-rigid and `pd_B(T)>1`.

Evidence:
- [`2026-07-21-080817-two-sided-tau-rigidity-filter.md`](notes/2026-07-21-080817-two-sided-tau-rigidity-filter.md)

Dependencies: `proj-inj:1`; Chen--Li--Zhang--Zhao,
arXiv:2501.02466v1, TeX lines 150--225 and 395--401

### 6. Cartan nonsingularity gives the one-sided rank bound for good Wakamatsu modules

Status: proved/agent

Statement: Let `T_A` be a basic good Wakamatsu tilting module over an Artin
algebra and put `Gamma=End_A(T)`. If the Cartan matrix of `A` is nonsingular,
then

```text
|A| <= |Gamma|=|T|.
```

If the Cartan matrix of `Gamma` is nonsingular, then `|T|<=|A|`. Hence PIC
holds for `T` if both Cartan matrices are nonsingular, and every
negative-defect good Wakamatsu witness has a Cartan-singular base algebra.

The proof presents the shift-equivariant stable Grothendieck module of the
repetitive algebra as

```text
coker_(Z[t,t^{-1}])(C_A^P+t C_A^I)
```

and applies the invariant zeroth Fitting ideal under the repetitive triangle
equivalence induced by a good Wakamatsu bimodule.

Evidence:
- [`2026-07-21-081621-repetitive-k0-cartan-obstruction.md`](notes/2026-07-21-081621-repetitive-k0-cartan-obstruction.md)

Dependencies: Wei, arXiv:1601.01390v1, TeX lines 571--637, 699--726,
1081--1164, and 2843--2854; Chen--Wei, arXiv:1610.09649v1, TeX lines
419--441

### 7. Regular Cartan pencils force even defect, but repetitive K0 does not determine rank

Status: proved/agent

Statement: In the setting of `proj-inj:6`, put

```text
q_A(t)=det(C_A^P+t C_A^I).
```

If `q_A(t)` is nonzero, then every good Wakamatsu tilting module `T_A` has
even defect `|T|-|A|`. On the other hand, the full shift-equivariant stable
Grothendieck module of the repetitive algebra does not determine `|A|` in the
Cartan-singular case: there are algebras with `2r` simples for every `r>=1`
whose such Grothendieck module is zero. Hence higher Fitting ideals of this
module cannot by themselves remove the singular-Cartan hypothesis from
`proj-inj:6`.

Evidence:
- [`2026-07-21-082019-cartan-pencil-parity-and-k0-limit.md`](notes/2026-07-21-082019-cartan-pencil-parity-and-k0-limit.md)

Dependencies: `proj-inj:6`

### 8. Stable-equivalence AR implies PIC for good Wakamatsu modules

Status: proved/agent

Statement: Let `T_A` be a basic good Wakamatsu tilting module and put
`Gamma=End_A(T)`. Wakamatsu's triangle equivalence stably equates the trivial
extensions of `A` and `Gamma`. These trivial extensions have respectively
`|A|` and `|Gamma|=|T|` simple modules, all nonprojective. Consequently the
Auslander--Reiten conjecture that stable equivalences preserve the number of
nonprojective simple modules implies `|T|=|A|`.

Evidence:
- [`2026-07-21-082345-good-wakamatsu-stable-ar-reduction.md`](notes/2026-07-21-082345-good-wakamatsu-stable-ar-reduction.md)

Dependencies: Chen--Wei, arXiv:1610.09649v1, TeX lines 419--441;
Xi--Zhang, arXiv:2207.10848v4, TeX lines 136--144

### 9. Local radical-square-zero algebras satisfy PIC

Status: proved/agent

Statement: Let `A` be a local Artin algebra with `rad(A)^2=0`. Every
self-orthogonal finitely generated right `A`-module is either projective or
injective. Hence every basic self-orthogonal module has at most one
indecomposable summand and every basic Wakamatsu tilting module has exactly
one. In particular `PIC(A)` and the stronger boundedness conjecture hold.

Evidence:
- [`2026-07-21-083637-local-radical-square-zero-pic.md`](notes/2026-07-21-083637-local-radical-square-zero-pic.md)

Dependencies: none

### 10. Split local algebras of length at most four satisfy PIC

Status: proved/agent

Statement: Let `k` be a field and let `A` be a finite-dimensional local
`k`-algebra with `A/rad(A)=k` and `dim_k(A)<=4`. Every self-orthogonal
finite-dimensional right `A`-module is either projective or injective. Hence
every basic self-orthogonal module has at most one indecomposable summand, and
the boundedness conjecture and `PIC(A)` hold. In particular, a split local
side of a `3`-versus-`1` Wakamatsu witness must have composition length at
least five.

Evidence:
- [`2026-07-21-084631-split-local-length-four-pic.md`](notes/2026-07-21-084631-split-local-length-four-pic.md)

Dependencies: `proj-inj:9`; Mitsuo Hoshino, *Modules without self-extensions
and Nakayama's conjecture*, Archiv der Mathematik 43 (1984), Theorem 3.4

### 11. Self-injective radical-cube-zero algebras satisfy PIC

Status: proved/literature

Statement: Let `k` be algebraically closed and let `A` be a basic connected
finite-dimensional self-injective `k`-algebra with `rad(A)^3=0`. Every
self-orthogonal finite-dimensional right `A`-module is projective. Hence the
boundedness conjecture and `PIC(A)` hold.

Evidence:
- [`2026-07-21-085341-self-injective-radical-cube-zero-pic.md`](notes/2026-07-21-085341-self-injective-radical-cube-zero-pic.md)

Dependencies: Mitsuo Hoshino, *On algebras with radical cube zero*, Archiv
der Mathematik 52 (1989), Theorem 3.3; `proj-inj:4` for the PIC/TC2
interpretation
