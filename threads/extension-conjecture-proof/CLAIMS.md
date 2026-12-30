# Durable claims: proof of the Extension Conjecture

### 1. Perfect-residue derived-quotient reformulation

Status: proved/agent

Statement: Let `A` be a finite-dimensional basic algebra over an
algebraically closed field, let `S_x` be a vertex simple, put `e=1-e_x`, and
let `Q=A /^L AeA`. Then

```text
Ext_A^*(S_x,S_x) is finite-dimensional
    iff S_x is perfect as a Q-module.
```

Also, `Ext_A^1(S_x,S_x)!=0` if and only if the local algebra
`H^0(Q)=A/AeA` is nonsemisimple. Consequently the Extension Conjecture in
this field scope is equivalent to saying that the residue field of every
such nonsemisimple local idempotent derived quotient is nonperfect. If
`dim Ext_A^1(S_x,S_x)=1`, then necessarily
`H^0(Q)~=k[z]/(z^d)` for some `d>=2`.

Evidence:
- [`2026-08-07-233240-perfect-residue-derived-quotient-reduction.md`](notes/2026-08-07-233240-perfect-residue-derived-quotient-reduction.md)

Dependencies: Booth's derived-quotient embedding and Koszul-dual
identification, arXiv:2009.01590v2, `part1.tex` lines 1570--1604; Booth's
pro-Artinian derived-quotient structure, arXiv:1810.10060v3, `dqdefm.tex`
lines 151--153 and 903--929

### 2. Perfect derived intersection

Status: proved/agent

Statement: In Claim 1's setting, put `B=A/AeA` and `C=B tensor_A^L B`.
Then total self-Ext of the marked simple is finite-dimensional if and only
if `C` is perfect over `B^e`. Its minimal `B^e`-projective model has rank
`dim_k Ext_A^n(S_x,S_x)` in degree `n`. The object `C` is naturally a
derived `B`-coring, not in general a dg algebra.

Evidence:
- [Derived-intersection proof](notes/2026-08-07-235358-derived-intersection-coring-and-euler-obstruction.md), through the perfectness equivalence
- [2026-09-05 correction and signed normal form](notes/2026-09-05-091800-noncentral-derived-loop-actions-and-terminal-parity.md), excluding the subsequent unsupported Euler argument

Dependencies: claim 1; the standard minimal bimodule resolution of a split
basic algebra

### 3. Square-zero loop propagation

Status: proved/agent

Statement: Let `A` be a finite-dimensional split basic algebra, let `S` be
the simple at a primitive idempotent `p`, and let `J=rad(A)`. If a nonzero
loop class has a representative

```text
x in pJp,       x notin pJ^2p,       x^2=0,
```

then `Ext_A^n(S,S) != 0` for every `n>=1`. Consequently any
Extension-Conjecture counterexample has no square-zero representative in any
nonzero loop direction. If its local vertex quotient is `k[z]/(z^2)`, the
square of every lift of `z` is a nonzero element factoring through the
complementary idempotent.

Evidence:
- [`2026-08-08-011232-square-zero-loop-propagation.md`](notes/2026-08-08-011232-square-zero-loop-propagation.md)

Dependencies: none

### 4. A loop forces a second self-extension

Status: proved/agent

Statement: Let `A` be a finite-dimensional split basic algebra and let `S`
be the simple at a primitive idempotent `p`. Then

```text
Ext_A^1(S,S) != 0  =>  Ext_A^2(S,S) != 0.
```

More precisely, every loop arrow occurs with nonzero pure-loop coefficient
in a minimal relation from `p` to `p`. If there is one loop and
`A/A(1-p)A ~= k[x]/(x^d)`, then tensoring the minimal resolution of `S`
with this local quotient gives the initial rank-one string

```text
B --x^(d-1)--> B --x--> B.
```

Thus the first possible permanent escape from the marked vertex is the
degree-three overlap of the marked relation, not the relation itself.

Evidence:
- [`2026-08-08-081029-loop-forces-second-self-extension.md`](notes/2026-08-08-081029-loop-forces-second-self-extension.md)

Dependencies: the standard arrow-and-minimal-relation description of the
first two terms of a simple's minimal projective resolution

### 5. Golod--Shafarevich relation pressure

Status: proved/agent

Statement: Let `A` be a finite-dimensional split basic algebra and `S` a
vertex simple. If `m=dim_k Ext_A^1(S,S)>0` and
`r=dim_k Ext_A^2(S,S)`, then `r>m^2/4`.

Evidence:
- [Relation-pressure proof](notes/2026-08-08-084031-golod-shafarevich-relation-pressure.md), the Golod--Shafarevich part
- [2026-09-05 correction and signed normal form](notes/2026-09-05-091800-noncentral-derived-loop-actions-and-terminal-parity.md), excluding the unsupported Euler-dependent consequences

Dependencies: the complete filtered Golod--Shafarevich inequality
(Ershov, arXiv:1206.0490v1, source lines 827--888)

### 6. The final return leaves a Tor-orthogonal induced corner tail

Status: proved/agent

Statement: Let `A` be a finite-dimensional basic algebra, let `p` be a
primitive idempotent, put `f=1-p` and `Gamma=fAf`, and let `S` be the simple
left module at `p`. Suppose `Ext_A^1(S,S)!=0` but total self-Ext is finite.
If `N` is the last index for which `Ap` occurs in the minimal projective
resolution of `S`, put `K=Omega_A^(N+1)(S)` and `X=fK`. Then `fP_i`, for
`i>N`, is the minimal `Gamma`-projective resolution of `X`, and

```text
pd_Gamma(X)=infinity  iff  pd_A(S)=infinity,
Af tensor_Gamma X ~= K,
Tor_i^Gamma(pAf,X)=0                         for every i>0.
```

If `Ap` has multiplicity `m` in `P_N`, there is moreover a
`Gamma`-embedding

```text
X -> (fAp)^m direct-sum F
```

with `F` projective. The infinite-pd condition holds in particular if S is one-dimensional over the ground field.

Evidence:
- [`2026-08-08-091456-final-return-tor-orthogonal-corner-tail.md`](notes/2026-08-08-091456-final-return-tor-orthogonal-corner-tail.md)
- [Scope correction and counterexample to unconditional infinite pd](../fd-atlas-problem-resolution/notes/2026-12-13-081238-tang-no-loop-audit.md#canonical-implications)

Dependencies: none within this catalog.

### 7. The last class forces an incoming-bridge defect

Status: proved/agent

Statement: In the setting of claim 6, assume `A` is split basic and let
`N=max{n:Ext_A^n(S,S)!=0}`. Put `B=A/AfA` and `I=AfAp`. Then `N>=2`, and
restriction along a simple submodule `S -> B` and dimension shifting give

```text
Ext_A^N(B,S) ->> Ext_A^N(S,S),
Ext_A^(N-1)(I,S) ~= Ext_A^N(B,S) != 0.
```

Consequently derived multiplication

```text
Af tensor_(fAf)^L fAp -> AfAp
```

is not a quasi-isomorphism. Equivalently, ordinary multiplication has a
nonzero kernel or `Tor_i^(fAf)(pAf,fAp)!=0` for some `i>0`. Thus claim 6's
final corner module is derived-exact under induction even though the
incoming bridge containing it is necessarily derived-defective.

Evidence:
- [`2026-08-08-093202-last-class-forces-incoming-bridge-defect.md`](notes/2026-08-08-093202-last-class-forces-incoming-bridge-defect.md)

Dependencies: claims 4 and 6; composition-series induction; dimension
shifting

### 8. The two-bridge package does not detect syzygy ancestry

Status: proved/agent

Statement: Over every field there is a seven-dimensional split basic
two-vertex algebra `A`, a marked primitive idempotent `p`, and a module `L`
whose minimal projective resolution has the form

```text
... -> Af -> Af -> Ap direct-sum Af -> L -> 0,       f=1-p.
```

The restricted infinite tail has all of the properties in claims 6--7: it
is induced without higher Tor from an infinite-pd `fAf`-module, embeds in
`fAp` plus a projective, remains injective after the outgoing-bridge
pairing, and the full incoming bridge has a nonzero multiplication defect.
Nevertheless `p` has a strict square-zero loop, so
`Ext_A^n(S_p,S_p)!=0` for every `n>=1`, while
`Ext_A^i(L,S_p)=0` for every `i>=1`. Thus `L` is not a syzygy of `S_p`.
The two-bridge tail package alone cannot prove Extension; the finite prefix
certifying syzygy ancestry is load-bearing.

Evidence:
- [`2026-08-08-093546-two-bridge-package-does-not-detect-syzygy-ancestry.md`](notes/2026-08-08-093546-two-bridge-package-does-not-detect-syzygy-ancestry.md)

Dependencies: claim 3; elementary Morita-context multiplication and minimal
projective resolutions

### 9. A loop power ideal has infinitely many marked returns

Status: proved/agent

Statement: Let `A` be a finite-dimensional split basic algebra, let `p` be
primitive, let `S` be the simple left module at `p`, and let

```text
a in p rad(A) p,             a notin p rad(A)^2 p
```

represent a loop. If `a^r=0`, then for some `1<=i<r`,

```text
Ext_A^n(Aa^i,S)!=0
```

for infinitely many `n`. Thus a loop-generated submodule of
`Omega_A(S)=rad(Ap)` already has infinitely many marked returns. If total
self-Ext of `S` is bounded, the long exact sequence shows that these returns
are cancelled, degree by degree in the eventual range, by
`Omega_A(S)/Aa^i`.

Evidence:
- [`2026-08-08-094151-loop-power-ideal-has-infinite-marked-return.md`](notes/2026-08-08-094151-loop-power-ideal-has-infinite-marked-return.md)

Dependencies: Igusa--Liu--Paquette's localized Hattori--Stallings trace and
additivity, arXiv:1103.5361v1, TeX lines 217--324 and 336--419; long exact
Ext sequences

### 10. A bounded pattern forces a mixed-simple escape

Status: proved/agent

Statement: If a simple `S` over a finite-dimensional split basic algebra
has a loop but finite-dimensional total self-Ext, then there is a different
simple `T` such that

```text
T is a composition factor of Omega_A(S),
Ext_A^n(T,S)!=0 for infinitely many n.
```

More precisely, claim 9 supplies a loop power `u` for which `U=Au` has
infinitely many marked extensions. The module `U` is both a submodule of
`Omega_A(S)` and a cyclic module with `top(U)~=S`; eventual self-Ext
vanishing transfers the infinite recurrence to `rad(U)`, whose finite
composition series supplies `T`. Thus a counterexample cannot eliminate
the marked recurrence; it must move it to a different simple inside the
first syzygy and make every mixed Yoneda return to `S` vanish.

Evidence:
- [`2026-08-08-094846-bounded-pattern-forces-mixed-simple-escape.md`](notes/2026-08-08-094846-bounded-pattern-forces-mixed-simple-escape.md)

Dependencies: claim 9; projective covers and finite composition-series
induction

### 11. A terminal loop-power layer carries the recurrence

Status: proved/agent

Statement: For a loop representative `a` with `a^r=0`, put `U_i=Aa^i`.
There is a maximal `j`, `1<=j<r`, for which `U_j` has nonzero marked Ext
in infinitely many degrees. Then `U_(j+1)` is eventually marked-orthogonal,
whereas

```text
W=U_j/U_(j+1)
```

has simple top `S` and `Ext_A^n(W,S)!=0` for infinitely many `n`; right
multiplication by `a` induces zero on `W`. If self-Ext of `S` is bounded,
the different simple `T` from claim 10 can be chosen in `rad(W)`. Thus the
mixed escape is concentrated in one terminal layer of the finite
loop-power filtration and cannot be deferred indefinitely to deeper powers.

Evidence:
- [`2026-08-08-095748-terminal-loop-power-layer-carries-recurrence.md`](notes/2026-08-08-095748-terminal-loop-power-layer-carries-recurrence.md)

Dependencies: claims 9--10; closure of eventual Ext-orthogonality under
extensions

### 12. A bounded counterexample lies beyond the pure-power and special-biserial cases

Status: proved/literature

Statement: Let `A=kQ/I` be a finite-dimensional split basic algebra, let
`S` be the simple at a vertex `p`, and let `alpha` be a loop at `p`. If
`Ext_A^n(S,S)=0` for all sufficiently large `n`, then:

```text
alpha^m in I  =>  alpha^m in I Q_+ + Q_+ I       for every m>=2;
```

some power of `alpha` is a component of a polynomial relation; and the
convex support of `S` is not special biserial. Equivalently, an isolated
minimal pure-loop relation or special-biserial convex support makes
`Ext_A^n(S,S)` nonzero for every `n>=1`. Thus the remaining universal case
necessarily has genuine polynomial branching at the marked relation.

Evidence:
- [`2026-08-08-100455-liu-morin-polynomial-branching-boundary.md`](notes/2026-08-08-100455-liu-morin-polynomial-branching-boundary.md)

Dependencies: Liu--Morin, *Proc. Amer. Math. Soc.* 132 (2004), Proposition
1.2, Corollary 1.3, and Theorem 2.7 (prepared derivative lines 90--168 and
657--677); passage to the opposite algebra for the left-module convention

### 13. The terminal layer retains the original loop prefix

Status: proved/agent

Statement: In claim 11, let `W=Aa^j/Aa^(j+1)` and put
`L_j={x in Ap:x a^j=0}`. The projective cover of `W` has kernel

```text
Omega_A(W)=Aa+L_j subseteq rad(A)p,
```

and the original loop generator `a` is a top element of this kernel. Hence
the natural top quotient `q:W->S` pulls the degree-one self-extension dual
to `a` back nontrivially:

```text
q^*:Ext_A^1(S,S) -> Ext_A^1(W,S),       q^*([a]^vee)!=0.
```

Equivalently, the minimal resolutions of `W` and `S` share the marked
projective and loop entry through degrees zero and one. Thus the recurrent
terminal layer is canonically attached to the original loop prefix; a
bounded counterexample must make this marked comparison disappear only at
later polynomially branched relations.

Evidence:
- [`2026-08-08-101252-terminal-layer-retains-loop-prefix.md`](notes/2026-08-08-101252-terminal-layer-retains-loop-prefix.md)

Dependencies: claim 11; elementary projective covers and minimal Ext

### 14. The one-loop terminal layer differs from the simple only in higher Tor

Status: proved/agent

Statement: Put `B=A/A(1-p)A`. For every finite-dimensional `A`-module `M`,

```text
B tensor_A^L M is perfect over B
    iff Ext_A^n(M,S)=0 for all sufficiently large n.
```

If there is one loop and `W=Aa^j/Aa^(j+1)` is claim 11's terminal layer,
then `B~=k[z]/(z^d)` and the canonical map `q:W->S` becomes an isomorphism
after ordinary base change:

```text
B tensor_A W -> B tensor_A S=S.
```

Under bounded self-Ext, however, `B tensor_A^L S` is perfect while
`B tensor_A^L W` is nonperfect. Hence the derived cone of `q` is
nonperfect although its degree-zero homology vanishes. The entire remaining
one-loop obstruction is a higher-Tor excess occurring after the shared loop
prefix from claim 13.

Evidence:
- [`2026-08-08-101555-one-loop-terminal-localization-cone.md`](notes/2026-08-08-101555-one-loop-terminal-localization-cone.md)

Dependencies: claims 11 and 13; minimal projective resolutions over a split
basic algebra and over the local algebra `B`

### 15. The one-loop terminal radical is a pure derived corner defect

Status: proved/agent

Statement: In claim 14's one-loop setting, put `R=rad(W)` and `f=1-p`.
Then

```text
Tor_1^A(B,S)=0,
B tensor_A R=0,
R=AfR.
```

Thus `R` has no marked simple in its top and is an ordinary quotient of
`Af tensor_(fAf) fR`. If self-Ext of `S` is bounded, the derived induction
counit

```text
Af tensor_(fAf)^L fR -> R
```

has a cone whose `B`-localization is nonperfect; up to shift it localizes to
`B tensor_A^L R`. Hence all infinite marked recurrence in the terminal
radical is a derived failure of complementary-corner induction, despite
ordinary corner generation.

Evidence:
- [`2026-08-08-102101-terminal-radical-is-pure-derived-corner-defect.md`](notes/2026-08-08-102101-terminal-radical-is-pure-derived-corner-defect.md)

Dependencies: claims 4 and 14; the long exact Tor sequence; derived
associativity for the corner bimodule `Af`

### 16. A bounded one-loop pattern forces infinite bridge-Tor amplitude

Status: proved/agent

Statement: Under the bounded-self-Ext hypothesis in claim 15, put
`Gamma=fAf`, `R=rad(W)`, and `M=fR`. Then

```text
Tor_i^Gamma(pAf,M)!=0
```

for infinitely many `i>0`. The ordinary kernel of
`Af tensor_Gamma M -> R` and every higher Tor module above are annihilated
by `AfA`, hence are finite modules over `B=A/AfA`. Each one is individually
eventually marked-orthogonal because it has a finite filtration by `S`.
If only finitely many higher Tor modules were nonzero, the derived induction
defect would become perfect after `B`-localization, contradicting claim 15.

Evidence:
- [`2026-08-08-102308-corner-defect-has-infinite-tor-amplitude.md`](notes/2026-08-08-102308-corner-defect-has-infinite-tor-amplitude.md)

Dependencies: claims 14--15; idempotent decomposition
`Af=Gamma direct-sum pAf`; finite Postnikov and composition-series
inductions

### 17. The final tail has a signed Euler class

Status: proved/agent

Statement: For a split basic algebra under the bounded-loop hypothesis, let
`b_i=dim Ext_A^i(S,S)`, let `M` be the last nonzero degree, and put
`Gamma=fAf`, `V=fAp`. Claim 6's final left corner tail `X` admits an exact
sequence `0->X->C_M->...->C_0->0` with
`C_i=V^(b_i) direct-sum (Gamma-projective)`. Consequently

```text
[X]=(-1)^M (sum_i (-1)^i b_i)[V] in K_0(D_sg(Gamma)).
```

The right side is not asserted to vanish. The module `X` has infinite
projective dimension and belongs to `thick(V)` in the singularity category.

Evidence:
- [Final-tail construction](notes/2026-08-08-103330-final-tail-has-zero-singular-grothendieck-class.md), before substituting zero for the Euler characteristic
- [2026-09-05 correction and signed normal form](notes/2026-09-05-091800-noncentral-derived-loop-actions-and-terminal-parity.md)

Dependencies: claim 6; exact idempotent restriction and additivity in the
singular Grothendieck group

### 18. The Pagoda complex already has a square-zero balancing homotopy

Status: proved/agent

Statement: For `B=k[z]/(z^d)`, put `R=B^e`,
`delta=z_l-z_r`, and
`N=sum_(i=0)^(d-1) z_l^(d-1-i)z_r^i`. The four-term minimal complex

```text
0 -> R --delta--> R --N--> R --delta--> R -> 0
```

has rank vector `(1,1,1,1)`, homology `H_0~=B`, zero middle homology, and
nonzero top homology `(N)`. Multiplication by `delta` is null-homotopic via
a homotopy which is the identity from degrees `0` to `1` and `2` to `3`,
zero elsewhere, and whose square is zero. Hence the perfect bimodule
complex, the initial matrix-factorization maps, and a coherent square-zero
balancing homotopy still realize the bounded zero-Euler Pagoda obstruction.
Consequently, these data alone cannot exclude the Pagoda pattern; a proof on
this route must use stronger derived-coring/descent or ordinary-idempotent
realization information.

Evidence:
- [`2026-08-08-104506-pagoda-complex-has-square-zero-balancing-homotopy.md`](notes/2026-08-08-104506-pagoda-complex-has-square-zero-balancing-homotopy.md)

Dependencies: elementary annihilator calculations in
`k[x,y]/(x^d,y^d)`

### 19. The Pagoda NCCR realizes the full derived-coring packet

Status: proved/agent (Pagoda input proved/literature)

Statement: Over an algebraically closed field of characteristic zero,
Booth's `n`-Pagoda NCCR `Lambda` and its marked simple `S` satisfy

```text
dim Ext_Lambda^i(S,S)=1 for 0<=i<=3 and 0 for i>3,
B=Lambda/Lambda e Lambda ~= k[xi]/(xi^n).
```

Consequently `S` is perfect over the actual idempotent derived quotient
`Q=Lambda /^L Lambda e Lambda`, while
`C=B tensor_Lambda^L B` is an actual perfect counital derived `B`-coring
with minimal `B^e`-free ranks `(1,1,1,1)`. The sole missing
Extension-Conjecture hypothesis is that `Lambda` is not finite-dimensional
over `k`: it is module-finite over a three-dimensional hypersurface.
Therefore the dg quotient, the full derived-coring structure, the local
quotient, and the Pagoda ranks together do not exclude bounded self-Ext;
an Extension proof must use ordinary finite-dimensional realization data.

Evidence:
- [`2026-08-08-110140-pagoda-realizes-the-full-derived-coring-packet.md`](notes/2026-08-08-110140-pagoda-realizes-the-full-derived-coring-packet.md)
- [`phantom-counterexample:21`](../phantom-counterexample/CLAIMS.md#21-pagoda-finite-h0-gate-and-central-slice-tail)

Dependencies: claims 1--2; Booth, arXiv:1911.09626, TeX lines 3262--3287
and 3366--3378

### 20. Periodic cyclic homology forgets the derived-quotient tail

Status: proved/agent (Goodwillie input proved/literature)

Statement: Let `k` have characteristic zero and let `Q` be a nonpositive
unital dg `k`-algebra whose `H^0` is finite-dimensional split local. Then

```text
HP_*(Q) ~= HP_*(H^0(Q)) ~= HP_*(k),
HP_even(Q) ~= k,                 HP_odd(Q)=0.
```

The first isomorphism follows because `Q->H^0(Q)` is one-connected in the
nonnegative chain convention; the second is nilpotent invariance applied to
the radical of `H^0(Q)`. Consequently periodic cyclic homology sees neither
the negative cohomology of a local idempotent derived quotient nor the
perfectness of its residue field. It cannot distinguish a
finite-dimensional realization from claim 19's Pagoda NCCR.

Evidence:
- [`2026-08-08-112558-periodic-cyclic-homology-forgets-the-derived-tail.md`](notes/2026-08-08-112558-periodic-cyclic-homology-forgets-the-derived-tail.md)

Dependencies: Goodwillie, *Topology* 24 (1985), Theorems II.5.1 and
IV.2.1 (printed pp. 197 and 204)

### 21. Artinian bridge duality gives one finite Ext test module

Status: proved/agent

Statement: Under the bounded one-loop hypotheses of claims 6 and 16, put
`Gamma=fAf`, `U=pAf`, let `X` be the final corner tail, and let
`M=f rad(Aa^j/Aa^(j+1))`.  Ambient finite dimensionality makes
`T=D(U)` a finite left `Gamma`-module, and tensor--Hom duality gives

```text
Ext_Gamma^i(X,T)=0                    for every i>0,
Ext_Gamma^i(M,T)!=0                   for infinitely many i>0.
```

Also `D(Af)=D(Gamma) direct-sum T`, so the same assertions hold with
`D(Af)` as target.  Both modules are selected from the incoming bridge
`V=fAp`: `X` embeds in finite copies of `V` up to a projective summand,
whereas `M=V/(fAa+fL_j)`.  This finite dual bifurcation is unavailable in
the infinite-dimensional Pagoda NCCR, but it is not by itself a
contradiction: `T` has no established finite injective dimension, and
Ext-orthogonality is not subquotient-closed.

Evidence:
- [`2026-08-08-125503-artinian-bridge-duality-bifurcation.md`](notes/2026-08-08-125503-artinian-bridge-duality-bifurcation.md)

Dependencies: claims 6 and 16; finite-dimensional tensor--Hom duality

### 22. A bounded loop forces infinite Rouquier dimension

Status: proved/agent (categorical finiteness inputs proved/literature)

Statement: Let `A` be a finite-dimensional algebra over an algebraically
closed field, and let `S` be a simple module such that

```text
Ext_A^1(S,S)!=0,
dim_k Ext_A^*(S,S)<infinity.
```

Then `thick_(D^b(A))(S)` has no strong generator, equivalently it has
infinite Rouquier dimension. Indeed, if `E=RHom_A(S,S)` were regular, then
regularity and properness would put the residue `k` in `perf(E)`; the local
one-sided amplitude inequality would force `E~=k`, contradicting
`H^1(E)!=0`. Thus a hypothetical Extension counterexample cannot be
resolved by strong generation, saturation, or automatic admissibility of
its simple-support subcategory.

Evidence:
- [`2026-08-08-133728-bounded-loop-forces-infinite-rouquier-dimension.md`](notes/2026-08-08-133728-bounded-loop-forces-infinite-rouquier-dimension.md)

Dependencies: Efimov--Orlov, *Russian Math. Surveys* 80 (2025), 723--725,
opening paragraph on p. 723; Raedschelders--Stevenson,
arXiv:1903.02849v2, TeX lines 712--725; Jorgensen,
arXiv:math/0601416v1, TeX lines 535--570 and 741--769

### 23. The bounded derived quotient has finite dg global dimension but is nonproper

Status: proved/agent (dg-global-dimension input proved/literature)

Statement: In claim 1's setting, suppose

```text
Ext_A^i(S,S)=0 for i>N,       Ext_A^N(S,S)!=0,
Ext_A^1(S,S)!=0.
```

Then the connective local derived quotient `Q=A /^L AfA` satisfies

```text
gldim_dg(Q)=pd_Q(S)=N<infinity,
sum_i dim_k H^i(Q)=infinity.
```

Every individual `H^i(Q)` is finite-dimensional, so `H^i(Q)!=0` for
infinitely many negative `i`. The nonproperness conclusion also holds for
finite-dimensional split basic algebras over every field.

Evidence:
- [`2026-08-08-142426-derived-quotient-finite-global-dimension-nonproper.md`](notes/2026-08-08-142426-derived-quotient-finite-global-dimension-nonproper.md)
- [Corrected nonproperness proof and characteristic-independent scope](notes/2026-10-08-000430-regular-bridges-and-the-proper-quotient-obstruction.md)

Dependencies: claim 1; Kostas, arXiv:2604.13698v1,
`main__1_.tex` lines 616--642; Braun--Chuang--Lazarev,
arXiv:1505.01146v3, `localisation.tex` lines 1555--1565;
Raedschelders--Stevenson, arXiv:1903.02849v4, motive theorem;
zeroth Hochschild homology of a connective dg algebra

### 24. Opposite final tails form a Tor-independent infinite-pd pair

Status: proved/agent

Statement: For a split basic algebra under the bounded-loop hypothesis, put `Gamma=fAf`, `U=pAf`,
and `V=fAp`. Let `X` be the final left `Gamma`-tail for `S`, and let `Y`
be the final right `Gamma`-tail obtained by applying the same construction
to `D(S)` over `A^op`. Then

```text
pd_Gamma(X)=pd_(Gamma^op)(Y)=infinity,
Tor_i^Gamma(U,X)=Tor_i^Gamma(Y,V)=Tor_i^Gamma(Y,X)=0
                                                for every i>0.
```

If `b_i=dim Ext_A^i(S,S)` and `N` is the last nonzero degree, there are
finite exact sequences

```text
0 -> X -> (V^(b_N)+proj) -> ... -> (V^(b_0)+proj) -> 0,
0 -> Y -> (U^(b_N)+proj) -> ... -> (U^(b_0)+proj) -> 0.
```

The last Tor vanishing follows by dimension shifting through the second
sequence, since every term is `X`-acyclic. Hence a bounded loop forces a
two-sided Tor-independent pair of infinite-projective-dimension modules,
with both finite bridge coresolutions controlled by the actual self-Ext
prefix.

Evidence:
- [`2026-08-08-142426-opposite-tail-mutually-tor-independent-pair.md`](notes/2026-08-08-142426-opposite-tail-mutually-tor-independent-pair.md)

Dependencies: claims 6 and 17 applied to `A` and `A^op`; exact
finite-dimensional duality; long exact Tor sequences

### 25. Bridge hyper-Tor starts with the Pagoda matrix factorization

Status: proved/agent

Statement: In the bounded one-loop setting, put
`T_q=Tor_q^Gamma(U,M)`, with `U=pAf` and `M` claim 16's terminal quotient.
Tensor claim 24's finite `U`-coresolution of the opposite final tail `Y`
with `M`. In every positive Tor row the resulting hyper-Tor spectral
sequence ends

```text
... -> T_q^(b_2) --[z^(d-1),0,...]--> T_q --z--> T_q,
E_2^(0,q)~=T_q/zT_q.
```

Thus claim 16 supplies nonzero right-edge `E_2` terms in infinitely many
degrees. They can be killed only by higher differentials arriving from the
later finite-prefix columns. In particular, if `T_q!=0` but
`T_(q-1)=...=T_(q-N+1)=0`, the edge term survives and gives nonzero
`Tor^Gamma(Y,M)`. Hence either `Tor_i^Gamma(Y,M)` is nonzero infinitely
often or the infinite support of the bridge-Tor sequence is eventually
syndetic with gaps at most `N-1`.

Evidence:
- [`2026-08-08-144630-bridge-hypertor-pagoda-differentials.md`](notes/2026-08-08-144630-bridge-hypertor-pagoda-differentials.md)

Dependencies: claims 4, 16, and 24; factorization of the excursion part
`pAfAp` through projective right `Gamma`-modules; the standard bounded
hyper-Tor spectral sequence

### 26. The full bridge Tor tail carries forced two-sided Pagoda ladders

Status: proved/agent

Statement: Under the bounded one-loop hypothesis, put

```text
Gamma=fAf,       U=pAf,       V=fAp,
T_q=Tor_q^Gamma(U,V),       B=A/AfA~=k[z]/(z^d).
```

Then `T_q!=0` for infinitely many `q`. Indeed, Booth's derived-quotient
triangle identifies

```text
H^(-n)(A /^L AfA)~=T_(n-1)                 for n>=2,
```

and claim 23 makes the left side nonzero in infinitely many degrees. Each
positive `T_q` is a finite `B`-bimodule. Tensoring claim 24's two bridge
coresolutions with `V` and `U` gives positive hyper-Tor rows ending

```text
... -> T_q^(b_2) --z_l^(d-1)--> T_q --z_l--> T_q,
... -> T_q^(b_2) --z_r^(d-1)--> T_q --z_r--> T_q.
```

Their abutments are respectively `Tor_>0^Gamma(Y,V)=0` and
`Tor_>0^Gamma(U,X)=0`. Thus every sufficiently high nonzero edge quotient
`T_q/z_lT_q` and `T_q/T_qz_r` must be hit from a later prefix column.
Higher prefix differentials are nonzero in infinitely many bidegrees on
both sides, and the support of `T_q` is eventually syndetic with gaps at
most `N-1`. Equivalently, finite duality gives

```text
Ext_Gamma^q(V,D(U))!=0 infinitely often,
Ext_Gamma^q(X,D(U))=0 for q>0,
Ext_(Gamma^op)^q(U,D(V))!=0 infinitely often,
Ext_(Gamma^op)^q(Y,D(V))=0 for q>0.
```

Evidence:
- [`2026-08-08-150355-full-bridge-tor-two-sided-pagoda-ladders.md`](notes/2026-08-08-150355-full-bridge-tor-two-sided-pagoda-ladders.md)

Dependencies: claims 23--25; Booth, arXiv:1810.10060v3,
`dqdefm.tex` lines 800--818; projective factorization of the ideal
`pAfAp`; bounded hyper-Tor; finite-dimensional tensor--Hom duality

### 27. Finite-dimensional realization gives a degreewise-nilpotent strict dg model

Status: proved/agent

Statement: Let `A` be finite-dimensional split basic, let `p` be primitive,
put `f=1-p`, and let `Q=A /^L AfA`. There is a strict augmented dg model
`C` of `Q` with

```text
C^0=pAp,
C^(-n)=pAf tensor_k (fAf)^(tensor_k(n-1)) tensor_k fAp       (n>=1).
```

If `I=ker(C->k)` and `rad(A)^ell=0`, then

```text
I^r intersect C^(-n)=0          for r>(n+1)(ell-1).
```

Hence a bounded Extension counterexample would give a connective dg algebra
of finite dg global dimension whose `H^0` is finite-dimensional local and
nonsemisimple, but whose augmentation ideal is nilpotent in every fixed
chain degree. The displayed chain spaces retain the multiplication and
differential induced by the actual finite-dimensional Morita context.

Evidence:
- [`2026-08-08-154824-degreewise-nilpotent-strict-derived-quotient-model.md`](notes/2026-08-08-154824-degreewise-nilpotent-strict-derived-quotient-model.md)

Dependencies: claim 23; Braun--Chuang--Lazarev,
arXiv:1505.01146v3, `localisation.tex` lines 1555--1565; Booth,
arXiv:1810.10060v3, `dqdefm.tex` lines 792--818; Booth,
arXiv:1911.09626, `thesis.tex` lines 3366--3389

### 28. Cohomological local finiteness does not imply a dg no-loop theorem

Status: proved/agent

Statement: Over any field, the augmented connective dg algebra

```text
R=k<x,y>,       |x|=0,       |y|=-1,       d(y)=x^2
```

has

```text
H^0(R)=k[x]/(x^2),
dim_k H^(-n)(R)=2                         for every n>=1,
k in perf(R).
```

The augmentation ideal `I` is a two-cell semifree right module, since every
nonempty word begins uniquely in `x` or `y`; the augmentation triangle gives
a three-cell resolution of `k`. The cohomology calculation follows by
identifying `R` with the cobar algebra of the graded dual of
`k[a]/(a^3)`, `|a|=1`, and using its alternating `a,a^2` resolution.
Consequently finite dg global dimension, local nonsemisimple `H^0`, and
cohomological local finiteness still do not force `H^0` to be semisimple.
The model evades claim 27 exactly because every `x^r` is nonzero in chain
degree zero, so its strict augmentation ideal is not degreewise nilpotent.

Evidence:
- [`2026-08-08-163345-locally-finite-smooth-dg-boundary.md`](notes/2026-08-08-163345-locally-finite-smooth-dg-boundary.md)

Dependencies: elementary bar--cobar duality and the displayed minimal
resolution; Kostas, arXiv:2604.13698v1, `main__1_.tex` lines 743--748

### 29. The zero-Euler Koszul model still misses strict Artinianity

Status: proved/agent

Statement: Over any field, the augmented connective dg algebra

```text
R_4=k<x,y,z>,       |x|=0, |y|=-1, |z|=-2,
d(y)=x^2,           d(z)=xy-yx
```

has `H^0(R_4)=k[x]/(x^2)`, cohomology of dimension two in degree zero and
in every negative even degree, and zero cohomology in negative odd degrees.
Its residue is perfect with minimal four-cell self-Ext vector
`(1,1,1,1)`, hence Euler characteristic zero. The augmentation ideal is
free as a graded right module on `x,y,z`, with differential matrix
`d(v)=ux`, `d(w)=uy-vx`; the augmentation triangle gives the four-cell
resolution. The cohomology calculation follows from the cobar duality with
`k[a]/(a^4)`, `|a|=1`, whose minimal resolution alternates `a,a^3`.

Thus finite dg global dimension, local nonsemisimple `H^0`, cohomological
local finiteness, and the characteristic-zero zero-Euler condition still do
not force semisimplicity. The model avoids claim 27 because every `x^r`
remains nonzero in chain degree zero. General double-Koszul and Postnikov
strictification theorems work up to quasi-isomorphism or through a
pro-Artinian system and do not supply claim 27's strict degreewise-nilpotent
model.

Evidence:
- [`2026-08-08-173222-zero-euler-koszul-postnikov-boundary.md`](notes/2026-08-08-173222-zero-euler-koszul-postnikov-boundary.md)

Dependencies: claim 23 and claim 27; elementary bar--cobar duality; Booth,
arXiv:1810.10060v3, `dqdefm.tex` lines 343--368 and 468--483; Fushimi's
Koszul correspondence as quoted in arXiv:2603.03122v2, `main.tex` lines
1160--1197 and 1220--1253

### 30. Normalized radical weight and the graded complementary-Cartan obstruction

Status: proved/agent

Statement: In the setting of claim 27, the strict idempotent-corner model
has a normalized relative-bar form

```text
C^0=pAp,
C^(-n)=pAf tensor_(K_f) (f rad(A) f)^(tensor_(K_f)(n-1))
             tensor_(K_f) fAp.
```

It has a multiplicative radical-weight filtration `F` for which every
fixed-weight associated-graded slice has finite total dimension and every
quotient `C/F^w` is a finite-dimensional total dg algebra. If `k` is
perfect over `C`, a finite minimal semifree residue resolution has a
compatible cell-plus-radical filtration strongly converging to `k`; the
finite quotients acquire bottom homology which can disappear only through
cancellations arbitrarily far out in radical weight. The filtration bounds
do not give a uniform collapse page.

If moreover `A` is radical graded, split basic, and of characteristic zero,
and the marked simple `S` has one loop and finite total self-Ext **with
integer Euler characteristic zero as an additional hypothesis**, then

```text
det C((1-p)A(1-p))=0.
```

Evidence:
- [`2026-08-08-182219-normalized-radical-weight-and-graded-cartan-obstruction.md`](notes/2026-08-08-182219-normalized-radical-weight-and-graded-cartan-obstruction.md)
- [2026-09-05 correction and signed normal form](notes/2026-09-05-091800-noncentral-derived-loop-actions-and-terminal-parity.md)

Dependencies: claim 27; the explicit zero-Euler hypothesis; normalized
relative bar resolutions; minimal
graded projective resolutions and the matrix Hilbert-series Euler identity

### 31. Finite-type loop ideals in Koszul duals force all-degree recurrence

Status: proved/agent (local and graded criteria); proved/literature (ungraded coherent special case)

Statement: Let `A` be a finite-dimensional split basic Koszul algebra, let
`S_p` be the simple at p, and put `E=A^!`. For a loop sigma at p, let
`u=sigma^! in pE_1p`. If every cyclic graded left ideal `Eu^i` is of graded
type `FP_infinity`, then u is nonnilpotent and
`Ext_A^n(S_p,S_p)!=0` for every n>=1. In particular the recurrence conclusion
holds if E is left graded coherent, or right graded coherent by passing to
the opposite algebra. These finiteness conditions are hypotheses, not automatic
properties of Koszul duals. In particular, either left or right coherence
in the ungraded sense suffices; this special case also has literature support.

Evidence:
- [Original local criterion and trace proof](notes/2026-08-08-205555-coherent-koszul-dual-loop-recurrence.md)
- [Kaufman source audit](notes/2026-09-16-171555-kaufman-dissertation-integration.md), Theorem 3.6 and Remark 3.7, printed p. 34

Dependencies: Igusa–Liu–Paquette, arXiv:1103.5361, source lines 251–419;
Bouhada–Huang–Lin–Liu, arXiv:2411.15449v1, source lines 1068–1137 and
1360–1380; graded coherence; Kaufman (2026) for the literature corollary

### 32. A bounded loop forces unbounded strict augmentation depth

Status: proved/agent

Statement: In claim 27's strict augmented model `C` of the idempotent derived
quotient of a hypothetical bounded one-loop Extension counterexample, put
`I=ker(C->k)` and assume `rad(A)^ell=0`. Then

```text
I^r != 0                                                    for every r>=1.
```

Together with claim 27, this implies that for every `r` some
`I^r intersect C^(-n)` is nonzero with
`n>=ceil(r/(ell-1))-1`. Indeed, uniform nilpotence would filter `C` by
complexes whose action factors through `k`; since `k` is perfect, compactness
would then put `C` in `thick_C(k)` and make `C` proper, contradicting claim
23. Thus every bounded counterexample requires arbitrarily long strict
augmentation products moving linearly down the negative tail.

Evidence:
- [`2026-08-09-101501-cartier-boundary-and-unbounded-augmentation-depth.md`](notes/2026-08-09-101501-cartier-boundary-and-unbounded-augmentation-depth.md)

Dependencies: claims 23 and 27; compact generation of `Loc_C(k)` by the
perfect residue

### 33. A bounded loop forces a cyclic complementary bridge edge

Status: proved/agent

Statement: Let `A` be finite-dimensional split basic over an algebraically
closed field of characteristic zero, let `p` be primitive, put `f=1-p`, and
define a directed graph on the complementary primitive idempotents by

```text
x -> y       iff e_x f rad(A) f e_y != 0.
```

Mark an edge when `e_x A p A e_y!=0`. If the marked simple `S_p` has a loop
but finite total self-Ext, then some marked edge lies on a directed cycle.
Consequently Extension holds at `p` whenever every bridge-marked edge goes
strictly between strongly connected components of the complementary
radical-support graph, in particular whenever that graph is acyclic.

Evidence:
- [`2026-08-09-103219-cyclic-bridge-edge-is-forced.md`](notes/2026-08-09-103219-cyclic-bridge-edge-is-forced.md)

Dependencies: claims 23, 30, and 32; multiplication in the normalized
relative-bar model and the condensation of a finite directed graph

### 34. A bounded loop forces one repeatable negative bar element

Status: proved/agent

Statement: In claim 30's normalized strict derived-quotient model, the
following are equivalent:

```text
some bridge-marked complementary edge lies on a directed cycle;
there is homogeneous w in C^(<0) with w^q!=0 for every q>=1.
```

Indeed, split a marked edge as a nonzero product through `p` and place a
complementary return path between its two factors; the resulting negative
bar word repeats without any tensor cancellation. Conversely, powers of a
negative element give walks with arbitrarily many marked junctions, so the
finite condensation DAG forces one marked junction inside a strongly
connected component. Consequently every bounded one-loop counterexample
contains a single homogeneous negative element of infinite strict
multiplicative order. No claim is made that this element or its powers are
cycles.

Evidence:
- [`2026-08-09-111923-a-repeatable-negative-bar-element-is-forced.md`](notes/2026-08-09-111923-a-repeatable-negative-bar-element-is-forced.md)

Dependencies: claims 30 and 33; multiplication in the normalized relative
bar model

### 35. A repeatable negative word alone need not survive homologically

Status: proved/agent

Statement: For every field `k` and integer `m>=2`, the augmented dg algebra

```text
D_m=T_k(w,z),       |w|=-m,       |z|=1-m,       d(w)=z,       d(z)=0
```

has `D_m^0=k`, finite-dimensional chain groups, a degreewise nilpotent
augmentation ideal, and nonzero strict powers `w^q` for every `q>=1`.
Nevertheless `D_m->k` is a quasi-isomorphism, so its residue is perfect and
all negative cohomology vanishes. Hence claim 34's repeatable strict word,
even with the stated finiteness and nilpotence properties, does not by
itself force homological survival; a closing Extension argument must also
use the surviving nonsemisimple degree-zero loop.

Evidence:
- [`2026-08-09-115341-repeatable-negative-word-alone-is-contractible.md`](notes/2026-08-09-115341-repeatable-negative-word-alone-is-contractible.md)

Dependencies: elementary tensor contraction; claim 34 for the route
interpretation

### 36. The two Pagoda ladders share a nonzero bimodule-top edge

Status: proved/agent

Statement: In the bounded one-loop characteristic-zero setup, put
`B=k[z]/(z^d)` and
`T_q=Tor_q^(fAf)(pAf,fAp)`. Combining the finite left and right bridge
coresolutions from claim 24 gives a bounded double-prefix hyper-Tor system
whose positive vertical row has terms `T_q^(b_i b_j)`. Its terminal edge is

```text
T_q/(z_l T_q+T_q z_r).
```

This quotient is nonzero whenever `T_q!=0`, by Nakayama's lemma over the
local algebra `B^e`. The total system abuts to a fixed shift of
`Tor_*^(fAf)(Y,X)`, which vanishes in positive degrees. Since claim 26 makes
`T_q` nonzero infinitely often, higher prefix operations must kill this
common two-sided top in infinitely many degrees. The projective correction
terms in the bridge coresolutions explain why no ordinary numerical Euler
pairing follows from the zero singular Grothendieck classes.

Evidence:
- [`2026-08-09-215152-two-pagoda-ladders-have-a-common-bimodule-top.md`](notes/2026-08-09-215152-two-pagoda-ladders-have-a-common-bimodule-top.md)

Dependencies: claims 17, 24--26; bounded hyper-Tor and Nakayama's lemma

### 37. Radical prefix maps can act invertibly on the bimodule top

Status: proved/agent

Statement: Over

```text
R=k[r,s]/(r^2,s^2),       m=(r,s),
```

there is a three-column bounded double complex of finite free `R`-modules
whose nonzero horizontal entries are all multiplication by `r in m`, but
whose vertical-first spectral sequence has a `d_2` inducing an isomorphism
on the `R/m`-tops of source and target. Explicitly, use columns
`Rx`, `[Ru --r--> Ry]`, `[Rt --r--> Rv]` and horizontal maps
`x|->ry`, `u|->rt`; then `d_2([x])=[rt]`. Hence minimality and radical
chain-level coefficients do not force claim 36's higher operations to
vanish on `T_q/(z_lT_q+T_qz_r)`. A closing argument must exclude this
Bockstein zigzag using the actual finite-dimensional Morita-context origin.

Evidence:
- [`2026-08-09-220326-radical-prefix-maps-can-hit-the-bimodule-top.md`](notes/2026-08-09-220326-radical-prefix-maps-can-hit-the-bimodule-top.md)

Dependencies: claim 36; the standard second differential of a double-complex
spectral sequence

### 38. The common bridge factorization does not bound its Bocksteins

Status: proved/agent

Statement: In the bounded one-loop setup, choose a loop lift `a` and a
factorization

```text
a^d=sum_i u_i v_i,       u_i in pAf,       v_i in fAp.
```

On `U=pAf`, multiplication by `a^d` factors as

```text
U --beta--> (fAf)^m --alpha--> U,
```

and the reverse composite is the matrix `H=(v_i u_j)`. The corresponding
left-module factorization on `V=fAp` has the same bridge entries, up to the
transpose/opposite convention. Every entry of `H` lies in `rad(fAf)`, so
the reverse-composite matrices are nilpotent.

This common nilpotence does not bound the number of spectral Bocksteins. If
`K` is claim 37's three-column double complex over
`R=k[r,s]/(r^2,s^2)`, then `direct-sum_(n>=0) K[2n]` is vertically
bounded below and finite free in each bidegree, every nonzero horizontal
entry is the same square-zero element `r`, and its `d_2` is an isomorphism
on `R/(r,s)`-tops in infinitely many vertical degrees. Hence ordinary powers
of the reverse composite do not count the repeated resolution zigzags. A
closing argument must use an additional compatibility of the actual bridge
resolutions, beyond simultaneous factorization and radical nilpotence.

Evidence:
- [`2026-08-09-222948-common-bridge-factorization-does-not-bound-bocksteins.md`](notes/2026-08-09-222948-common-bridge-factorization-does-not-bound-bocksteins.md)

Dependencies: claims 26, 36--37; associativity of the idempotent Morita
context; nilpotence of the radical of a finite-dimensional algebra

### 39. A loop null-homotopy fixes the four-cell Pagoda transgression

Status: proved/agent (conditional on the explicit loop-homotopy hypothesis)

Statement: In the split basic one-loop setup, suppose

```text
dim Ext_A^i(S,S)=1 for 0<=i<=3,       Ext_A^i(S,S)=0 for i>3.
```

Put `B=A/AfA=k[z]/(z^d)`, `R=B^e`, `delta=z_l-z_r`, and
`N=sum_(i=0)^(d-1) z_l^(d-1-i)z_r^i`. Assume additionally that
multiplication by `delta` on
`B tensor_A^L B` is null-homotopic as an `R`-complex; commutativity of `B`
does not establish this hypothesis. Then the minimal `R`-free
model of `B tensor_A^L B` is forced to be

```text
0 -> R --delta--> R --N--> R --delta--> R -> 0.
```

Consequently

```text
Tor_i^A(B,B)=B and Tor_i^A(B,S)=S for i=0,3,
```

and these groups vanish in all other degrees. The change-of-rings spectral
sequence has only rows `q=0,3`; its unique possible transgression

```text
d_4:Ext_B^p(S,S) -> Ext_B^(p+4)(S,S)
```

is an isomorphism for every `p>=0`.

Evidence:
- [`2026-08-09-230727-minimal-bounded-pattern-is-the-exact-pagoda-transgression.md`](notes/2026-08-09-230727-minimal-bounded-pattern-is-the-exact-pagoda-transgression.md)
- [2026-09-05 correction and signed normal form](notes/2026-09-05-091800-noncentral-derived-loop-actions-and-terminal-parity.md)

Dependencies: claims 2, 4, and 18; the standard minimal bimodule
resolution; the explicit loop-homotopy hypothesis; the Cartan--Eilenberg
change-of-rings spectral sequence

### 40. The minimal pattern has the Pagoda `A_infinity` normal form

Status: proved/agent (Koszul-duality and Pagoda inputs proved/literature)

Statement: Under claim 39's hypotheses over an algebraically closed field
of characteristic zero, write `B=k[z]/(z^d)`, `E=RHom_A(S,S)`, and
`Q=A /^L AfA`. The `Ext_B^*(S,S)`-linear `d_4`, together with the
multiplicative row-zero edge map, identifies the ordinary Yoneda algebra as

```text
H(E)~=k[u]/(u^4)                              if d=2,
H(E)~=Lambda(u) tensor k[v]/(v^2)             if d>2,
```

where `|u|=1` and `|v|=2`. The full strictly unital minimal
`A_infinity` structure is also forced: the first algebra is formal, while
for `d>2` its only higher product, after rescaling, is
`m_d(u,...,u)=v`. Equivalently,

```text
Q ~= (k<<x,zeta,theta>>, d(zeta)=x^d,
                            d(theta)=x zeta-zeta x),
H(Q)~=B[eta],                                  |eta|=-2.
```

Consequently, with `Gamma=fAf`, `U=pAf`, and `V=fAp`,

```text
Tor_(2r-1)^Gamma(U,V)~=B,       Tor_(2r)^Gamma(U,V)=0
```

for every `r>=1`, as `B`-bimodules. The repeated `d_4` maps are Yoneda
splices by the degree-four periodicity class; they are not ordinary powers
of claim 38's radical bridge matrix.

Evidence:
- [`2026-08-09-233435-minimal-pattern-has-pagoda-ainfinity-normal-form.md`](notes/2026-08-09-233435-minimal-pattern-has-pagoda-ainfinity-normal-form.md)

Dependencies: claims 1, 19, 26, and 39; multiplicativity of the
Cartan--Eilenberg change-of-rings spectral sequence; Booth,
arXiv:1911.09626, `thesis.tex` lines 2015--2035 and 3366--3410

### 41. Alternating bridge Tor leaves the degree-zero pairing as the obstruction

Status: proved/agent

Statement: Under claims 39--40, each one-sided final-tail hyper-Tor spectral
sequence has, in positive vertical degrees,

```text
E_2^(i,q)~=S=B/(z)       if q is odd and i=0 or 3,
E_2^(i,q)=0              otherwise.
```

Its only possible higher differential is
`d_3:E_3^(3,q)->E_3^(0,q+2)`, and this map is an isomorphism for every
sufficiently large positive odd `q`, on both the left and the right.

The exact positive bridge-Tor packet is not by itself an Artinian
obstruction. If `Lambda` is the radical-square-zero oriented two-cycle,
`Gamma_0=B tensor Lambda`, and `U_0=B tensor S_1^r`,
`V_0=B tensor S_2^l`, then

```text
Tor_(2r-1)^Gamma_0(U_0,V_0)~=B,
Tor_(2r)^Gamma_0(U_0,V_0)=0                for every r>=1,
```

as regular `B`-bimodules, although `Gamma_0` is finite-dimensional. In this
example `U_0 tensor_Gamma_0 V_0=0`. By contrast, a hypothetical minimal
counterexample has an injective multiplication
`U tensor_Gamma V -> pAp`; when `d=2` it is nonzero and its image contains
the lifted `a^2`, and the same conclusion holds for general `d` whenever
`a^d!=0`. Thus the remaining datum includes compatibility of the alternating
Tor packet with this degree-zero Morita pairing, the possible zero-pairing
branch for `d>2`, and the reverse radical products.

Evidence:
- [`2026-08-10-000042-alternating-bridge-tor-leaves-the-degree-zero-pairing.md`](notes/2026-08-10-000042-alternating-bridge-tor-leaves-the-degree-zero-pairing.md)

Dependencies: claims 24--26 and 38--40; minimal resolutions over the
radical-square-zero two-cycle; the Kunneth calculation over a tensor-product
algebra

### 42. A forward loop-power pairing still misses the Pagoda products

Status: proved/agent

Statement: Over every field there is a finite-dimensional Morita-context
algebra `A_0`, with local idempotent quotient `B=k[z]/(z^2)`, such that,
for `Gamma=fA_0f`, `U=pA_0f`, and `V=fA_0p`,

```text
U tensor_Gamma V -> pA_0p
```

is injective and identifies its source with the nonzero ideal generated by
the square of a loop lift, while

```text
Tor_(2r-1)^Gamma(U,V)~=B,       Tor_(2r)^Gamma(U,V)=0
```

for every `r>=1`, as regular `B`-bimodules. Thus its derived quotient has
the same cohomology groups and bimodule structures as `B[eta]`. However its
reverse pairing `V tensor_(pA_0p) U -> Gamma` is zero. In the normalized
relative-bar model this makes every product of two negative chain elements
zero, so its negative cohomology ideal is square-zero and the derived
quotient is not the Pagoda dga. Hence even the positive Tor packet,
injective forward pairing, and nonzero lifted-square factorization do not
close Extension; the load-bearing datum is repeated concatenation through
the reverse pairing.

Evidence:
- [`2026-08-10-001156-forward-loop-power-pairing-still-misses-pagoda-products.md`](notes/2026-08-10-001156-forward-loop-power-pairing-still-misses-pagoda-products.md)

Dependencies: claims 27, 30, 38, and 40--41; elementary Morita-context
multiplication; Booth's derived-quotient triangle

### 43. Minimal Pagoda support cannot split across complementary blocks

Status: proved/agent (Pagoda `A_infinity` input proved/literature)

Statement: Under claims 39--40, suppose
`Gamma=fAf=Gamma_F times Gamma_P` is a central product decomposition, with
the corresponding decompositions `U=pAf=U_F direct-sum U_P` and
`V=fAp=V_F direct-sum V_P`. If forward multiplication is zero on
`U_P tensor_(Gamma_P) V_P`, while

```text
Tor_1^(Gamma_F)(U_F,V_F)=0,
Tor_1^(Gamma_P)(U_P,V_P)~=B,
```

then `dim_k Ext_A^3(S,S)>=2`. Hence this separation is impossible for the
minimal vector `(1,1,1,1)`: some common indecomposable block of `fAf` must
support both a nonzero component of the loop-power relation data and the
degree-minus-two periodic bridge class.

Indeed, the normalized relative-bar model splits into orthogonal negative
block ideals. Homotopy transfer from degree-zero inputs cannot reach the
periodic block, so the continuous Koszul dual retains both the ordinary
degree-three residue extension over `B` and the degree-three shifted dual of
the periodic generator. Pagoda instead couples them through the nonzero
operation

```text
m_4(z^(d-1),z^(d-1),z,z)=+/-eta.
```

Evidence:
- [`2026-08-10-004617-minimal-pagoda-support-cannot-split-across-corner-blocks.md`](notes/2026-08-10-004617-minimal-pagoda-support-cannot-split-across-corner-blocks.md)

Dependencies: claims 26, 30, and 39--40; homotopy transfer and continuous
bar duality; Booth, arXiv:1911.09626, `thesis.tex` lines 3388--3410

### 44. One-projective two-cycle coupling is necessarily radical-deep

Status: proved/agent

Statement: Let `B=k[t]/(t^d)`, `R=k[a]/(a^(2d))`, and let `Lambda` be the
radical-square-zero oriented two-cycle. Put

```text
Gamma=B tensor Lambda,
M=B tensor S_1^r,       P=B tensor e_2 Lambda,
U=M direct-sum P,       V=B tensor S_2^l.
```

Suppose these are the corners and bridge modules of a Morita context whose
forward pairing is the injective regular-bimodule identification

```text
P tensor_Gamma V ~= B -> (a^d) subset R,
p t^i tensor v |-> a^(d+i),
```

and whose quotient `B`-actions on
`Tor_1^Gamma(U,V)~=B` are the regular actions. Then every compatible
reverse pairing has

```text
psi(v,m)=d s(t)t^(d-1) beta
```

for some `s(t) in B`. Consequently the derived-quotient multiplication

```text
H^(-2) tensor_B H^(-2) -> H^(-4)
```

has image in `t^(d-1)H^(-4)` and is not an isomorphism. Thus the
one-projective same-block repair of claim 42 cannot have the Pagoda
cohomology algebra `B[eta]`, for any reverse pairing.

Evidence:
- [`2026-08-10-012323-one-projective-two-cycle-coupling-is-radical-deep.md`](notes/2026-08-10-012323-one-projective-two-cycle-coupling-is-radical-deep.md)

Dependencies: claims 40--43; elementary endomorphisms of the alternating
two-cycle modules, Morita-context associativity, and normalized relative-bar
multiplication

### 45. A unit two-cycle junction forces a radical-deep loop relation

Status: proved/agent

Statement: Let `B=k[t]/(t^d)`, let
`Gamma=B tensor Lambda` for the radical-square-zero oriented two-cycle, and
put

```text
M=B tensor S_1^r,
P=(B tensor e_2 Lambda)^c,
U=M direct-sum P,       V=B tensor S_2^l.
```

Suppose these occur in a finite-dimensional Morita context with local
marked corner `R`, loop lift `a in rad(R)`, injective forward pairing of
image `I`, and regular quotient actions on
`Tor_1^Gamma(U,V)~=B`. If

```text
phi(q,v)=a^d,            q in P,
psi(v,m)=g(t) beta,
```

then unit `g(t)` forces

```text
a^d in rad(R)I+I rad(R).
```

Here `g(t)` is exactly the scalar of
`H^(-2) tensor_B H^(-2)->H^(-4)`, so it must be a unit for Pagoda. Thus
a top-level loop-power factorization in
`I/(rad(R)I+I rad(R))` excludes this periodic corner for every projective
multiplicity. Moreover, if `q notin Pt`, a unit junction forces `c>=d`.

Evidence:
- [`2026-08-10-013436-unit-two-cycle-junction-forces-a-radical-deep-relation.md`](notes/2026-08-10-013436-unit-two-cycle-junction-forces-a-radical-deep-relation.md)

Dependencies: claims 40 and 44; block endomorphisms of the alternating
two-cycle modules, Morita-context associativity, and normalized relative-bar
multiplication

### 46. A unit alternating junction produces a pure-power loop lift

Status: proved/agent (pure-power propagation proved/literature)

Statement: Let `A` be finite-dimensional split basic with marked primitive
`p`, one loop at `p`, and local quotient `B=k[z]/(z^d)`. Suppose, with
`f=1-p`, that

```text
fAf=B tensor Lambda,
pAf=(B tensor S_1^r) direct-sum (B tensor e_2 Lambda)^c,
fAp=B tensor S_2^l,
```

where `Lambda` is the radical-square-zero oriented two-cycle. Assume
forward multiplication `pAf tensor_(fAf) fAp -> pAp` is injective, the
quotient actions on `Tor_1` are the regular `B` actions, and the reverse
junction has unit coefficient

```text
psi(v,m)=g(t)beta,       g(t) in B^times.
```

Then the loop has an ambient representative `x`, unchanged modulo
`rad(A)^2`, with `x^d=0`. In an admissible presentation its pure power is
nonzero in the minimal relation space, so

```text
Ext_A^n(S_p,S_p)!=0                    for every n>=1.
```

Indeed, if `a m=mt+s beta`, the forward element
`c_0=phi(sg^(-1),v)` satisfies `c_0m=s beta`; hence `x=a-c_0` acts on
`m` as `t`. Since `x^d` lies in the forward ideal, forward injectivity and
the unit reverse junction force `x^d=0`. Liu--Morin Proposition 1.2 then
propagates the pure-power relation. Consequently no bounded minimal Pagoda
counterexample can use this alternating two-cycle packet, for any
projective multiplicity or forward-ideal depth.

Evidence:
- [`2026-08-10-020157-unit-alternating-junction-produces-a-pure-power-loop-lift.md`](notes/2026-08-10-020157-unit-alternating-junction-produces-a-pure-power-loop-lift.md)

Dependencies: claims 12, 40--45; elementary two-cycle module
endomorphisms, Morita-context associativity, and Liu--Morin,
*Proc. Amer. Math. Soc.* 132 (2004), Proposition 1.2

### 47. Schur rank-one periodic corners produce a pure-power loop lift

Status: proved/agent (pure-power propagation proved/literature)

Statement: Let `B=k[t]/(t^d)`. Let `Lambda` be a finite-dimensional split
basic algebra with distinct primitive idempotents `e_1,e_2`, right simple
`M_0` at `e_1`, left simple `V_0` at `e_2`, and a rank-one minimal
two-periodic resolution of `M_0` alternating

```text
P_0=e_1 Lambda,       P_1=e_2 Lambda.
```

Suppose the periodic embedding `j:M_0=Omega^2(M_0)->P_1` is Schur in the
sense that `Hom_Lambda(M_0,P_1)=k j`. Put

```text
Gamma=B tensor Lambda,
M=B tensor M_0,
P=(B tensor P_1)^c,
U=M direct-sum P,
V=B tensor V_0.
```

Suppose these occur in a finite-dimensional split basic Morita context with
marked local quotient `B`, injective forward multiplication, regular
quotient actions on `Tor_1^Gamma(U,V)~=B`, and reverse junction

```text
psi(v,m)=g(t)h,       g(t) in B^times,       j(m)=h.
```

Then the marked loop has an ambient representative `x`, unchanged modulo
`rad(A)^2`, with `x^d=0`. Its pure power is nonzero in the minimal relation
space, and hence

```text
Ext_A^n(S_p,S_p)!=0                    for every n>=1.
```

Indeed, the Schur hypothesis gives
`Hom(M,P)=B^c j`, while the periodic inclusion embeds the `B^c` top of `P`.
If `a m=mt+s h`, the forward element associated to `sg^(-1)` cancels the
projective correction. The corrected loop acts as `t` on `M`; forward
injectivity and the same faithful periodic inclusion then force its `d`-th
power to vanish. In the rank-one periodic packet, multiplication
`H^(-2) tensor_B H^(-2)->H^(-4)` has coefficient `g(t)`, so the Pagoda
normal form forces the unit hypothesis. Thus no bounded minimal Pagoda
counterexample can use a Schur rank-one two-periodic complementary pair.

Evidence:
- [`2026-08-10-022434-schur-rank-one-periodic-corners-produce-a-pure-power-loop-lift.md`](notes/2026-08-10-022434-schur-rank-one-periodic-corners-produce-a-pure-power-loop-lift.md)

Dependencies: claims 12, 40, and 46; rank-one periodic resolutions,
Morita-context associativity, and Liu--Morin,
*Proc. Amer. Math. Soc.* 132 (2004), Proposition 1.2

### 48. A split periodic junction line produces a pure-power loop lift

Status: proved/agent (pure-power propagation proved/literature)

Statement: Retain claim 47's rank-one two-periodic setup but allow arbitrary
`Hom_Lambda(M_0,P_1)`. Put

```text
H=Hom_(B tensor Lambda)(B tensor M_0,B tensor P_1),
E=End_(B tensor Lambda)(B tensor P_1).
```

The reverse junction defines a map `j_psi` in `H`. Suppose its line
`J=B j_psi` is free of rank one and has an `E`-stable complement

```text
H=J direct-sum C.
```

For any projective multiplicity `c`, injective forward multiplication and
regular quotient actions then force a marked loop representative `x`,
unchanged modulo `rad(A)^2`, with `x^d=0`. Consequently its pure power is a
minimal marked relation and

```text
Ext_A^n(S_p,S_p)!=0                    for every n>=1.
```

Indeed, decompose the projective correction to the loop action as
`s_J+s_C`. A forward element cancels `s_J`. The corrected loop sends `M`
to `Mt+C^c`, and the `E`-stability of `C` keeps its `d`-th power in `C^c`.
But that power lies in the forward ideal, whose action on `M` lies in
`J^c`. Directness forces the action to vanish; freeness of `J` and forward
injectivity force the power itself to vanish. In the rank-one periodic
packet, Pagoda's unit product makes `J` automatically free. Thus a surviving
minimal Pagoda corner needs a nontrivial radical endomorphism action for
which the junction line has no invariant complement. Socle multiplicity by
itself is insufficient.

Evidence:
- [`2026-08-10-025007-a-split-periodic-junction-line-produces-a-pure-power-loop-lift.md`](notes/2026-08-10-025007-a-split-periodic-junction-line-produces-a-pure-power-loop-lift.md)

Dependencies: claims 12, 40, and 46--47; rank-one periodic resolutions,
Morita-context associativity, and Liu--Morin,
*Proc. Amer. Math. Soc.* 132 (2004), Proposition 1.2

### 49. The rank-one escape is exactly a radical-deep junction

Status: proved/agent

Statement: In claim 48's tensor-product rank-one periodic packet, put

```text
H_0=Hom_Lambda(M_0,P_1),
E_0=End_Lambda(P_1),
n=rad(E_0).
```

Write the free reverse-junction generator as
`j_psi=j_0+t j_1+...` in
`H=B tensor H_0`, with `j_0!=0`. Then its line `B j_psi` has an
`End_(B tensor Lambda)(B tensor P_1)`-stable complement in `H` if and only
if

```text
j_0 notin n H_0.
```

Hence every rank-one Pagoda corner not excluded by claim 48 must have the
literal radical factorization

```text
j_0 in rad End_Lambda(P_1) Hom_Lambda(M_0,P_1).
```

This obstruction is nonempty. Let `Lambda_*` have arrows

```text
u:1->2,       r:2->2,       h:2->1
```

and relations `r^2=hu=urh=0`. It is eight-dimensional, and the right simple
`S_1` has the rank-one minimal two-periodic resolution alternating left
multiplication by `u` and `rh`. Moreover

```text
End(e_2 Lambda_*)=k[e_2,r]/(r^2),
Hom(S_1,e_2 Lambda_*)=<h,rh>,
r h=rh,       r(rh)=0.
```

Thus the periodic inclusion is the radical-deep vector `rh` and its line
has no invariant complement. A universal rank-one exclusion must therefore
use ambient Morita associativity; the periodic corner alone permits the
nonsplit radical ladder.

Evidence:
- [`2026-08-10-030438-the-rank-one-escape-is-exactly-a-radical-deep-junction.md`](notes/2026-08-10-030438-the-rank-one-escape-is-exactly-a-radical-deep-junction.md)

Dependencies: claims 47--48; Nakayama's lemma and elementary minimal
projective resolutions

### 50. Moving square-zero chains force all-degree recurrence

Status: proved/agent

Statement: Let `A` be a finite-dimensional split basic algebra, let
`J=rad(A)`, let `p` be primitive, and let `S=pA/pJ`. If there are elements

```text
b_n in pJp \ pJ^2p,       b_n b_(n+1)=0       (n>=0),
```

then `Ext_A^n(S,S)!=0` for every `n>=1`. This is side-independent by
passing to the opposite algebra.

In the anticommuting packet `c` factors through the complementary idempotent
and hence belongs to `pJ^2p`. The loop representatives

```text
b_n=x+n c
```

all have the same nonzero class as `x` in `pJp/pJ^2p`, and the identities
`xc=-x^2`, `cx=x^2`, and `c^2=0` give

```text
b_n b_(n+1)=x^2-(n+1)x^2+n x^2=0.
```

Thus the anticommuting branch also has marked self-Ext in every positive
degree.

Evidence:
- [`2026-08-10-033829-moving-square-zero-chains-force-all-degree-recurrence.md`](notes/2026-08-10-033829-moving-square-zero-chains-force-all-degree-recurrence.md)

Dependencies: claim 3; minimal projective covers

### 51. Every one-projective rank-one d=2 packet forces recurrence

Status: proved/agent

Statement: Assume `char(k)!=2` and `B=k[t]/(t^2)`. In the rank-one
one-projective Morita packet of claims 47--49, suppose

```text
End_Gamma(P)=B tensor E_0,
Hom_Gamma(M,P)=B tensor H_0,
```

where `E_0` is any finite-dimensional split local algebra and `H_0` is an
arbitrary finite left `E_0`-module under postcomposition. Retain the
injective forward pairing, regular quotient actions on rank-one positive
bridge Tor, a unit reverse periodic junction, and `R/I~=B`. Then

```text
Ext_A^n(S_p,S_p)!=0                 for every n>=1.
```

Write the reverse junction as `j=j_0+t j_1` with `j_0!=0`. Full left
`Gamma`-linearity gives `rad(E_0)j_i=0`. After writing `xm=mt+f`, `xq=qw`,
`x^2=phi(q lambda,v)`, and `y=psi(v,q)`, Morita associativity gives

```text
(t+w)f=lambda j,       yf=0,       w^2=lambda y.
```

Full left `Gamma`-linearity additionally gives
`rad(E_0)y=0`. If `lambda` were a unit, these identities force the residue
`w_0` of `w` to satisfy `rad(E_0)w_0=w_0^2=0`; applying `w_0` to the
first-order loop equation then contradicts its nonzero constant junction
`w_0f_0=lambda_0j_0`. Hence `lambda in tB`. The remaining products are
`c^2=0`, `cx=x^2`, and `xc=a x^2`, so either a square-zero loop correction
or claim 50's moving chain proves all-degree recurrence.

Evidence:
- [`2026-08-10-044311-one-projective-rank-one-d2-packets-force-recurrence.md`](notes/2026-08-10-044311-one-projective-rank-one-d2-packets-force-recurrence.md)

Dependencies: claims 3, 47--50; nilpotence of the complementary radical and
elementary Morita-context identities

### 52. The first two-projective rotation doubles the degree-three return

Status: proved/agent

Statement: Assume `char(k)!=2` and use claim 49's minimal nonsplit periodic
corner over `B=k[t]/(t^2)`, but take two copies of its periodic projective.
The matrix packet

```text
W=[[t,r],[0,-t]],       f=(0,h)^T,
lambda=(1,0)^T,        psi(v,P^2)=0
```

satisfies all Morita-context identities with unit reverse junction
`psi(v,m)=rh`. It has a 42-dimensional finite split basic realization with
injective forward multiplication and local idempotent quotient `B`. Thus
two projective corrections genuinely escape claim 51's scalar argument.

In every arrow-level realization of this packet,

```text
dim_k Ext_A^3(S_p,S_p)>=2.
```

If `X,Z,T` are the minimal second-projective generators corresponding to
`x^2-q_1v`, `mu`, and `xq_1-q_1t`, the two independent marked top syzygies
are

```text
Xx-Tv,       Zv.
```

Consequently this first matrix escape cannot realize claim 39's minimal
bounded vector `(1,1,1,1)`.

Evidence:
- [`2026-08-10-050707-the-first-two-projective-rotation-doubles-the-degree-three-return.md`](notes/2026-08-10-050707-the-first-two-projective-rotation-doubles-the-degree-three-return.md)

Dependencies: claims 39, 49, and 51; elementary Morita-context identities
and minimal projective covers

### 53. Top-level periodic excursions force two degree-three classes

Status: proved/agent

Statement: Let `A` be a finite-dimensional split basic algebra with marked
loop arrow `x`. Suppose a rank-one periodic bridge supplies arrows

```text
m:p->i,       u:i->j,       v:j->p,
```

with minimal relations `mu=uv=0`. Let `q=(q_1,...,q_c)` be arrow-level
projective corrections, assume

```text
x^2=q lambda v,       xq=qW,
```

with `lambda` unimodular, and assume these give the corresponding minimal
second-projective relation generators. Then, over every field,

```text
dim_k Ext_A^3(S_p,S_p)>=2.
```

If `X,Z,T` denote the second-projective generators for the loop square, the
periodic relation, and the projective-action relations, the independent
marked top syzygies are

```text
Xx-(T lambda)v,       Zv.
```

Thus no arrow-level rank-one periodic excursion, with any number of
projective corrections, realizes claim 39's minimal bounded vector.

Evidence:
- [`2026-08-10-051404-top-level-periodic-excursions-force-two-degree-three-classes.md`](notes/2026-08-10-051404-top-level-periodic-excursions-force-two-degree-three-classes.md)

Dependencies: claims 4, 39, and 52; associativity and minimal projective
covers

### 54. Radical-deep matrix squares force all-degree recurrence

Status: proved/agent

Statement: Let `k` be any field and `B=k[t]/(t^2)`. In claim 49's minimal
nonsplit rank-one periodic corner, take an arbitrary number `c` of copies of
the periodic projective. Normalize the loop action and square as

```text
xm=mt+qsh,       xq=q(A+Cr),       vx=tv,
x^2=phi(q lambda,v),       lambda=t ell,
```

where `q=(q_1,...,q_c)`, `A,C in Mat_c(B)`, and forward multiplication is
injective. Then there are representatives of the marked loop satisfying

```text
b_n in pJp \ pJ^2p,       b_n b_(n+1)=0       (n>=0),
```

and consequently

```text
Ext_A^n(S_p,S_p)!=0                 for every n>=1.
```

Indeed, Morita associativity gives `A^2=0` and
`A lambda=t lambda`. Writing `A=A_0+tA_1` reduces the correction equation
to the affine recurrence

```text
h_n+Lh_(n+1)=bar(ell_0)
```

on `ker(A_0)/im(A_0)`, where `L` is induced by `A_1`. Fitting
decomposition solves this recurrence indefinitely, and the resulting
forward corrections make consecutive loop representatives annihilate.
This is characteristic-free.

Evidence:
- [`2026-08-10-052326-radical-deep-matrix-squares-produce-moving-annihilators.md`](notes/2026-08-10-052326-radical-deep-matrix-squares-produce-moving-annihilators.md)

Dependencies: claims 49--50; elementary Morita-context identities,
Fitting decomposition, and minimal projective covers

### 55. Both top-level degree-three classes survive to degree four

Status: proved/agent

Statement: In the arbitrary-multiplicity unimodular branch of claim 53,
specialized to claim 49's minimal nonsplit rank-one `d=2` ladder, assume the
displayed loop, projective-action, and first periodic relations are minimal.
Then, over every field,

```text
dim_k Ext_A^3(S_p,S_p)>=2,
dim_k Ext_A^4(S_p,S_p)>=2.
```

If `X,Y,Z,T` are the second-projective generators for the loop square, the
action on `m`, the relation `mu=0`, and the action on `q`, then besides the
marked degree-three classes

```text
alpha=Xx-(T lambda)v,       beta=Zv,
```

there are complementary syzygies

```text
theta=Xq-TW,       delta=Yu+Zt_2.
```

After lifting `theta lambda` and `delta` to the third projective, the two
degree-four classes have leading terms `alpha x` and `beta x`; their other
marked coordinates lie in `J^2`. Their top classes are therefore nonzero
and independent.

Evidence:
- [`2026-08-10-053619-both-top-level-degree-three-classes-survive-one-more-step.md`](notes/2026-08-10-053619-both-top-level-degree-three-classes-survive-one-more-step.md)

Dependencies: claims 49 and 53; Morita associativity, the first periodic
commuting square, and minimal projective covers

### 56. Faithful block-matrix squares carry an infinite marked strand

Status: proved/agent

Statement: Let `A` be a finite-dimensional split basic algebra over any
field, let `p` be primitive, choose primitive `f_1,...,f_c` different from
`p`, and let

```text
x in pJp \ pJ^2p,
q=(q_i),       q_i in pJf_i,
v=(v_i)^T,     v_i in f_iJp,
W_ij in f_iAf_j.
```

Suppose

```text
x^2=qv,       xq=qW,       Wv=vx,       W^2=vq.
```

Then

```text
Ext_A^n(S_p,S_p)!=0                 for every n>=1.
```

In the minimal projective resolution one recursively constructs a marked
generator `G_n` and a complementary row `H_n` with

```text
d_n(G_n)=G_(n-1)x-H_(n-1)v,
d_n(H_n)=G_(n-1)q-H_(n-1)W.
```

The four displayed matrix identities make the same pair into syzygies at
the next degree. Its marked coordinate is always `x` modulo `J^2`, so the
square relation is automatically minimal and the marked class stays nonzero
in every syzygy top. This is characteristic-free. It closes the
arbitrary-multiplicity unimodular branch of claims 52--55 in all degrees.
The result permits arbitrary projective and return multiplicities; the
common-return formulation is recovered by replacing `v` with a column
`lambda v_0`.

Evidence:
- [`2026-08-10-054311-matrix-square-relations-carry-an-infinite-marked-strand.md`](notes/2026-08-10-054311-matrix-square-relations-carry-an-infinite-marked-strand.md)
- [`2026-08-10-055123-faithful-block-matrix-squares-propagate-with-arbitrary-return-rank.md`](notes/2026-08-10-055123-faithful-block-matrix-squares-propagate-with-arbitrary-return-rank.md)

Dependencies: claims 3 and 52; associativity and minimal projective covers

### 57. Away-supported relation towers force all-degree recurrence

Status: proved/agent

Statement: Let `A` be a finite-dimensional split basic algebra over any
field and let `p` carry a loop arrow `x`. Suppose a complementary correction
module `U` has a finite or infinite projective resolution

```text
... -> Q_1 -> Q_0 --q--> U -> 0
```

in which every projective is supported away from `p`. Suppose

```text
x^2=qv,       xq=qW
```

for a return column `v` and an endomorphism matrix `W` of `Q_0`. Then

```text
Ext_A^n(S_p,S_p)!=0                 for every n>=1.
```

At the first relation differential `R_1`, write the associativity defects
as `Wv-vx=R_1a`, `W^2-vq=R_1S`, and `WR_1=R_1T`. The block stabilization

```text
q'=(q,0),       v'=(v,-a)^T,
W'=[[W,R_1],[-S,-T]]
```

pushes all remaining defects into `ker(R_1)=im(R_2)` and into the newly
adjoined block. A finite tower reaches an injective last differential and
strictifies completely. After `L` steps of an infinite tower, all remaining
defects lie only in the newest block `Q_L`, while the companion row in claim
56's recursion advances by at most one block per degree. Taking `L` beyond
any prescribed degree makes the defects invisible in that finite window.
Thus the marked strand propagates in every degree. This is
characteristic-free.

Evidence:
- [`2026-08-10-055758-one-relation-layer-can-be-stabilized-into-a-faithful-matrix-square.md`](notes/2026-08-10-055758-one-relation-layer-can-be-stabilized-into-a-faithful-matrix-square.md)
- [`2026-08-10-060553-finite-relation-towers-stabilize-into-faithful-matrix-squares.md`](notes/2026-08-10-060553-finite-relation-towers-stabilize-into-faithful-matrix-squares.md)
- [`2026-08-10-061145-infinite-away-supported-relation-towers-are-invisible-in-every-finite-window.md`](notes/2026-08-10-061145-infinite-away-supported-relation-towers-are-invisible-in-every-finite-window.md)

Dependencies: claim 56; exact projective resolutions, associativity, and
minimal projective covers

### 58. Every stable loop-square correction forces a marked syzygy

Status: proved/agent

Statement: Let `A` be a finite-dimensional split basic algebra over any
field, let `p` be primitive, and let `K subset pA` be a right submodule
preserved by left multiplication by a loop arrow `x`. If `x^2 in K`, then
either

```text
Ext_A^n(S_p,S_p)!=0                 for every n>=1,
```

or the minimal projective resolution of `K` contains a
copy of `pA` in some degree.

Indeed, `x^2` defines a map `pA->K`. If the resolution of `K` is entirely
supported away from `p`, lifting these two maps to its projective cover gives
`x^2=qv` and `xq=qW`; claim 57 then forces all-degree recurrence. For every
nonzero `alpha in Ext_A^1(S_p,S_p)`, identify `alpha` with an epimorphism
`lambda:p rad(A)->S_p`, choose a loop lift `x in p rad(A)p` with
`lambda(x)=1`, and put `K_alpha=ker(lambda)`. Then
`p rad(A)^2 subset K_alpha`, so `xK_alpha subset K_alpha` and
`x^2 in K_alpha`; hence the dichotomy applies to every loop class. This is
characteristic-free.

Evidence:
- [`2026-08-10-061612-the-natural-loop-square-ideal-forces-a-marked-correction-syzygy.md`](notes/2026-08-10-061612-the-natural-loop-square-ideal-forces-a-marked-correction-syzygy.md)
- [`2026-08-10-073029-terminal-length-two-layer-extends-the-final-tail-package.md`](notes/2026-08-10-073029-terminal-length-two-layer-extends-the-final-tail-package.md)
- [`2026-08-10-074227-every-loop-class-has-the-final-tail-correction-package.md`](notes/2026-08-10-074227-every-loop-class-has-the-final-tail-correction-package.md)

Dependencies: claim 57; the minimal projective-cover description of
`Ext^1`, projective covers, and stable correction submodules

### 59. Every bounded loop class has a finite nonempty correction window

Status: proved/agent

Statement: Let `A` be a finite-dimensional split basic algebra, let `p` be
primitive, put `S=S_p`, and choose a nonzero class

```text
alpha in Ext_A^1(S,S)
```

represented under `Ext_A^1(S,S)~=Hom_A(p rad(A),S)` by an epimorphism
`lambda:p rad(A)->S`. Put `K_alpha=ker(lambda)`. If
`Ext_A^n(S,S)=0` for all sufficiently large `n`, then the minimal projective
resolution of `K_alpha` contains copies of `pA` in a nonempty finite set of
degrees. Hence it has a last marked projective, after which its minimal
resolution is supported entirely on complementary vertices.

```text
0 -> S -> R_alpha=pA/K_alpha -> S -> 0
```

is the pushout self-extension representing `alpha`. Finiteness follows from
this sequence and
dimension shifting gives

```text
Ext_A^n(K_alpha,S)~=Ext_A^(n+1)(R_alpha,S)       (n>=1).
```

Nonemptiness is claim 58: choose `x in p rad(A)p` with `lambda(x)=1`.
Then `p rad(A)^2 subset K_alpha`, so `xK_alpha subset K_alpha` and
`x^2 in K_alpha`; an entirely away-supported resolution would force marked
self-Ext in every degree. This is characteristic-free.

Evidence:
- [`2026-08-10-062131-a-bounded-dual-numbers-pattern-has-a-finite-nonempty-correction-window.md`](notes/2026-08-10-062131-a-bounded-dual-numbers-pattern-has-a-finite-nonempty-correction-window.md)
- [`2026-08-10-073029-terminal-length-two-layer-extends-the-final-tail-package.md`](notes/2026-08-10-073029-terminal-length-two-layer-extends-the-final-tail-package.md)
- [`2026-08-10-074227-every-loop-class-has-the-final-tail-correction-package.md`](notes/2026-08-10-074227-every-loop-class-has-the-final-tail-correction-package.md)

Dependencies: claim 58; dimension shifting and minimal projective covers

### 60. The final correction return is one degree before the final simple return

Status: proved/agent

Statement: In claim 59's bounded loop-class setup, put

```text
M=max{n:Ext_A^n(S_p,S_p)!=0}.
```

Then the last degree in which the minimal projective resolution of
`K_alpha` contains `pA` is exactly `M-1`.

Indeed, for `R_alpha=pA/K_alpha`, the nonsplit sequence
`0 -> S_p -> R_alpha -> S_p -> 0` makes
`Ext_A^M(R_alpha,S_p)->Ext_A^M(S_p,S_p)` surjective and makes
`Ext_A^n(R_alpha,S_p)` vanish for `n>M`. Dimension shifting across
`0 -> K_alpha -> pA -> R_alpha -> 0` gives the asserted last degree; claim 4 gives
`M>=2`. This is characteristic-free.

Evidence:
- [`2026-08-10-062509-the-final-correction-return-is-one-degree-before-the-final-simple-return.md`](notes/2026-08-10-062509-the-final-correction-return-is-one-degree-before-the-final-simple-return.md)
- [`2026-08-10-073029-terminal-length-two-layer-extends-the-final-tail-package.md`](notes/2026-08-10-073029-terminal-length-two-layer-extends-the-final-tail-package.md)
- [`2026-08-10-074227-every-loop-class-has-the-final-tail-correction-package.md`](notes/2026-08-10-074227-every-loop-class-has-the-final-tail-correction-package.md)

Dependencies: claim 59; long exact Ext sequences and minimal projective
covers

### 61. The final simple-to-correction comparison has a marked unit block

Status: proved/agent

Statement: In claim 60's bounded loop-class setup, let
`i:S_p->R_alpha=pA/K_alpha` be the radical inclusion and lift it to a chain
map `F:P_bullet^S->P_bullet^(R_alpha)`. If `M` is the last marked self-Ext
degree, then
the marked block of

```text
F_M:P_M^S -> P_M^(R_alpha)=Q_(M-1)^(K_alpha)
```

has full column rank. After marked basis changes it contains an identity
block. It restricts to the canonical map between the exact final tails

```text
Omega_A^(M+1)(S_p) -> Omega_A^M(K_alpha),
```

whose subsequent minimal resolutions are both wholly complementary.

Indeed, the long exact sequence of
`0->S_p->R_alpha->S_p->0` makes
`Ext_A^M(R_alpha,S_p)->Ext_A^M(S_p,S_p)` surjective. On minimal resolutions
this map is the linear dual of the marked top block of `F_M`, proving the
rank and unit assertions. This is characteristic-free.

Evidence:
- [`2026-08-10-063011-the-final-simple-to-correction-comparison-has-a-marked-unit-block.md`](notes/2026-08-10-063011-the-final-simple-to-correction-comparison-has-a-marked-unit-block.md)
- [`2026-08-10-073029-terminal-length-two-layer-extends-the-final-tail-package.md`](notes/2026-08-10-073029-terminal-length-two-layer-extends-the-final-tail-package.md)
- [`2026-08-10-074227-every-loop-class-has-the-final-tail-correction-package.md`](notes/2026-08-10-074227-every-loop-class-has-the-final-tail-correction-package.md)

Dependencies: claim 60; comparison maps, long exact Ext, and minimal
projective resolutions

### 62. Vanishing of the final tail map forces split radical termination

Status: proved/agent

Statement: In claim 61's bounded loop-class setup, diagonalize the
full-rank marked block of
`F_M:P_M^S->Q_(M-1)^(K_alpha)` to an identity on the `b` marked summands of
`P_M^S`. If the restricted map

```text
Omega_A^(M+1)(S_p) -> Omega_A^M(K_alpha)
```

is zero, then

```text
d_M^S|(pA)^b:(pA)^b -> Omega_A^M(S_p)
```

is a split monomorphism. Its image is a projective direct summand of the
preceding syzygy and lies in `P_(M-1)^S rad(A)` by minimality. Thus every
final marked branch must terminate through a radical projective embedding;
only the complementary branch continues infinitely.

Indeed, after diagonalization the matched marked projection of `F_M` is the
marked projection `pi:P_M^S->(pA)^b`. Vanishing on
`ker(d_M^S)` makes `pi` factor through `d_M^S`; composing that factor with
the marked inclusion gives the required left inverse. This is
characteristic-free.

Evidence:
- [`2026-08-10-063858-vanishing-of-the-final-tail-map-forces-split-radical-termination.md`](notes/2026-08-10-063858-vanishing-of-the-final-tail-map-forces-split-radical-termination.md)
- [`2026-08-10-073029-terminal-length-two-layer-extends-the-final-tail-package.md`](notes/2026-08-10-073029-terminal-length-two-layer-extends-the-final-tail-package.md)
- [`2026-08-10-074227-every-loop-class-has-the-final-tail-correction-package.md`](notes/2026-08-10-074227-every-loop-class-has-the-final-tail-correction-package.md)

Dependencies: claim 61; projective basis changes and minimal projective
covers

### 63. A zero tail comparison forces a final extension into the marked projective

Status: proved/agent

Statement: In claim 62's bounded right-module loop-class setup, if the
canonical map

```text
Omega_A^(M+1)(S_p) -> Omega_A^M(K_alpha)
```

is zero, then

```text
Ext_A^M(S_p,pA)!=0.
```

Hence the canonical tail map is nonzero whenever the right injective
dimension of `pA` is less than `M`, in particular whenever `pA` is
injective.

Indeed, claim 62 gives a retraction from `Omega_A^M(S_p)` onto the final
marked summands `(pA)^b`. If the corresponding
`Ext_A^1(Omega_A^(M-1)(S_p),(pA)^b)` vanished, that retraction would extend
across `P_(M-1)^S`, making `(pA)^b` a direct summand of `P_(M-1)^S` contained
in its radical, which is impossible. Dimension shifting gives the displayed
nonvanishing. This is characteristic-free.

Evidence:
- [`2026-08-10-064142-zero-tail-comparison-forces-a-final-extension-into-the-marked-projective.md`](notes/2026-08-10-064142-zero-tail-comparison-forces-a-final-extension-into-the-marked-projective.md)
- [`2026-08-10-073029-terminal-length-two-layer-extends-the-final-tail-package.md`](notes/2026-08-10-073029-terminal-length-two-layer-extends-the-final-tail-package.md)
- [`2026-08-10-074227-every-loop-class-has-the-final-tail-correction-package.md`](notes/2026-08-10-074227-every-loop-class-has-the-final-tail-correction-package.md)

Dependencies: claim 62; long exact Ext, dimension shifting, and minimal
projective covers

### 64. Stable loss of a self-extension inclusion forces all Yoneda powers

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra, let `S` be a right
`A`-module of infinite projective dimension, and let

```text
0 -> S --i--> R -> S -> 0
```

represent `alpha in Ext_A^1(S,S)`. If, for some `r>=0`, a syzygy comparison

```text
Omega_A^r(S) -> Omega_A^r(R)
```

lifting `i` factors through a finite projective module, then

```text
alpha^n!=0 in Ext_A^n(S,S)                 for every n>=1.
```

Indeed, in `D_sg(A)` the syzygy comparison is `i[-r]`; projective
factorization makes `i` zero. The triangle of the self-extension then makes
`alpha:S->S[1]` a split epimorphism. Every power is a split epimorphism onto
the nonzero object `S[n]`, and therefore is already nonzero in ordinary
Ext. Consequently, in claim 61's bounded loop-class setup, the canonical
tail map

```text
Omega_A^(M+1)(S_p) -> Omega_A^M(K_alpha)
```

is nonzero in the ordinary stable category with no injective-dimension
hypothesis. This is characteristic-free once `pd_A(S)=infinity`. For a one-dimensional simple with a loop, Igusa–Liu–Paquette supply that condition.

Evidence:
- [`2026-08-10-070212-stable-loss-of-a-self-extension-inclusion-forces-all-yoneda-powers.md`](notes/2026-08-10-070212-stable-loss-of-a-self-extension-inclusion-forces-all-yoneda-powers.md)
- [`2026-08-10-073029-terminal-length-two-layer-extends-the-final-tail-package.md`](notes/2026-08-10-073029-terminal-length-two-layer-extends-the-final-tail-package.md)
- [`2026-08-10-074227-every-loop-class-has-the-final-tail-correction-package.md`](notes/2026-08-10-074227-every-loop-class-has-the-final-tail-correction-package.md)

Dependencies: claim 61 for the final-tail application; singularity
categories, syzygy comparison maps, and split triangles

### 65. The final tail survives the relative bridge-stable quotient

Status: proved/agent

Statement: Let `A` be a finite-dimensional split basic algebra, let `p` be
primitive, put `f=1-p`, `Gamma=fAf`, `U=pAf`, `V=fAp`, and
`F(-)=- tensor_Gamma fA`. For finite right `Gamma`-modules `X,Y`, let
`C_p(X,Y)` be the span of the contractions

```text
X --a--> U,
tau=sum_j y_j tensor v_j in Y tensor_Gamma V,
x |-> sum_j y_j(v_j a(x)).
```

Then

```text
stableHom_A(FX,FY)
 ~= Hom_Gamma(X,Y)/(
      maps through projective Gamma-modules + C_p(X,Y)).
```

Indeed, induction is fully faithful on induced modules. Factorizations
through complementary `A`-projectives are exactly the `Gamma`-projective
factorizations, while tensor--Hom adjunction identifies the two legs of a
factorization through `pA` with `Hom_Gamma(X,pAf)` and
`Y tensor_Gamma fAp`; their composite is the displayed contraction.

In claim 61's bounded loop-class setup, both final tails are induced from
their `f`-restrictions. The corner map representing the canonical tail
comparison is nonzero in this quotient by claim 64. Thus it survives every
sum of projective-corner and opposite-bridge contractions. This is
characteristic-free.

Evidence:
- [`2026-08-10-071045-the-final-tail-survives-the-relative-bridge-stable-quotient.md`](notes/2026-08-10-071045-the-final-tail-survives-the-relative-bridge-stable-quotient.md)
- [`2026-08-10-073029-terminal-length-two-layer-extends-the-final-tail-package.md`](notes/2026-08-10-073029-terminal-length-two-layer-extends-the-final-tail-package.md)
- [`2026-08-10-074227-every-loop-class-has-the-final-tail-correction-package.md`](notes/2026-08-10-074227-every-loop-class-has-the-final-tail-correction-package.md)

Dependencies: claims 6, 61, and 64; tensor--Hom adjunction and the
idempotent Morita context

### 66. The surviving tail forces one of two corner extension defects

Status: proved/agent

Statement: In claims 61 and 65's bounded right-module loop-class setup,
put

```text
Gamma=fAf,       U=pAf,       V=fAp,
X=Omega_A^(M+1)(S_p)f,
Z=Omega_A^M(S_p)f,
Y=Omega_A^M(K_alpha)f.
```

If `b=mult_(pA)(P_M^S)`, the final restricted syzygy sequence is

```text
0 -> X -> U^b direct-sum P -> Z -> 0,
```

with `P` projective over `Gamma`. Let

```text
theta_Y:Y tensor_Gamma V -> Hom_Gamma(U,Y),
theta_Y(sum_j y_j tensor v_j)(u)=sum_j y_j(v_j u).
```

For the canonical corner tail map `gamma:X->Y`, either its extension
obstruction is nonzero in `Ext_Gamma^1(Z,Y)`, or it extends across the
middle term and every such extension has a `U`-component outside
`im(theta_Y)`. Consequently every bounded pattern forces

```text
Ext_Gamma^1(Z,Y)!=0
    or
theta_Y is not surjective.
```

Indeed, if `gamma` extended with all `U`-components in `im(theta_Y)`, it
would be a sum of a `Gamma`-projective factorization and claim 65's bridge
contractions, contradicting the stable survival proved there. Thus
simultaneous vanishing of the displayed `Ext^1` and surjectivity of the
reverse-pairing map proves Extension in this stratum. This is
characteristic-free.

Evidence:
- [`2026-08-10-071738-the-surviving-tail-forces-one-of-two-corner-extension-defects.md`](notes/2026-08-10-071738-the-surviving-tail-forces-one-of-two-corner-extension-defects.md)
- [`2026-08-10-073029-terminal-length-two-layer-extends-the-final-tail-package.md`](notes/2026-08-10-073029-terminal-length-two-layer-extends-the-final-tail-package.md)
- [`2026-08-10-074227-every-loop-class-has-the-final-tail-correction-package.md`](notes/2026-08-10-074227-every-loop-class-has-the-final-tail-correction-package.md)

Dependencies: claims 61, 64, and 65; the long exact `Hom_Gamma(-,Y)`
sequence and the idempotent Morita context

### 67. The universal loop kernel has an exact simultaneous final block

Status: proved/agent

Statement: Let `A` be a finite-dimensional split basic algebra, let
`J=rad(A)`, let `p` be primitive, put `S=S_p`,
`E=Ext_A^1(S,S)`, and assume `m=dim_k(E)>0`. Under
`E~=Hom_A(pJ,S)`, define

```text
K_E=intersection_(lambda in E) ker(lambda)
```

Equivalently, for `f=1-p`, `K_E=pJ^2+pAfA`. Put
`T=S tensor_k E^*`, `R_E=pA/K_E`. Evaluation gives the universal
self-extension

```text
0 -> T -> R_E -> S -> 0,
```

whose class is the identity in `E tensor_k E^*`.

Suppose total self-Ext is bounded, put

```text
M=max{n:Ext_A^n(S,S)!=0},       b=dim_k Ext_A^M(S,S),
```

and let `c` be the multiplicity of `pA` in the last marked projective of
the minimal resolution of `K_E`. Then that last marked degree is `M-1` and

```text
c=mb+dim_k coker(
    Ext_A^(M-1)(S,S) tensor_k E -> Ext_A^M(S,S)),
```

where the displayed map is Yoneda multiplication, explicitly
`eta tensor alpha |-> eta[1] circle alpha`. The universal inclusion has a
full-column-rank marked block of size `mb`. Its final-tail comparison

```text
(Omega_A^(M+1)S)^m -> Omega_A^M(K_E)
```

survives both the ordinary stable quotient and claim 65's relative
bridge-stable quotient. Consequently, with `f=1-p`, `Gamma=fAf`, `U=pAf`,
`V=fAp`, `Z=Omega_A^M(S)f`, and `Y_E=Omega_A^M(K_E)f`, every bounded
pattern forces

```text
Ext_Gamma^1(Z,Y_E)!=0
    or
Y_E tensor_Gamma V -> Hom_Gamma(U,Y_E) is not surjective.
```

Evidence:
- [`2026-08-10-075952-the-universal-loop-kernel-packages-all-final-tail-comparisons.md`](notes/2026-08-10-075952-the-universal-loop-kernel-packages-all-final-tail-comparisons.md)

Dependencies: claims 58--66; universal evaluation, long exact Ext, and
Yoneda multiplication

### 68. The top Yoneda cokernel is the terminal radical-square-zero Tor defect

Status: proved/agent

Statement: In claim 67's bounded right-module setup, put

```text
B=A/(AfA+rad(A)^2)=k direct-sum V,       V^2=0,
V^*=E=Ext_A^1(S,S),       b_i=dim_k Ext_A^i(S,S).
```

If `P_bullet->S` is minimal and
`M=max{i:b_i!=0}`, then base change is the finite minimal complex

```text
P_bullet tensor_A B:
0 -> B^(b_M) -> ... -> B^(b_0) -> 0.
```

Let

```text
ell_M:k^(b_M) -> k^(b_(M-1)) tensor_k V
```

be the coefficient map of its terminal radical differential. Its dual is
the connecting Yoneda product

```text
mu:Ext_A^(M-1)(S,S) tensor_k E -> Ext_A^M(S,S).
```

Consequently, if `q=dim_k coker(mu)`, then

```text
q=dim_k ker(ell_M),
Tor_M^A(S,B)~=B^q direct-sum S^(m(b_M-q)),
               m=dim_k(E).
```

Thus Claim 67's loop-indecomposable branch `q>0` is exactly the presence of
a projective `B`-summand in the top base-change Tor. Its square universal-
comparison branch `q=0` is exactly
`Tor_M^A(S,B)~=S^(m b_M)`. Moreover, if `q>0`, there is a strict complex
decomposition

```text
P_bullet tensor_A B ~= B^q[-M] direct-sum L_red.
```

The projection onto `B^q[-M]` is not the base change of any chain
endomorphism of `P_bullet`: a lift would induce zero on `S`, hence be
null-homotopic, while its base change acts nontrivially on top homology.
This is characteristic-free.

Evidence:
- [`2026-08-10-082326-top-yoneda-cokernel-is-the-terminal-radical-square-zero-tor-defect.md`](notes/2026-08-10-082326-top-yoneda-cokernel-is-the-terminal-radical-square-zero-tor-defect.md)

Dependencies: claim 67; minimal resolutions, radical-square-zero base
change, comparison-map multiplication, and elementary module theory

### 69. A terminal free summand has a first bridge or radical-depth obstruction

Status: proved/agent

Statement: In Claim 68's `q>0` branch, let

```text
epsilon_B:P_bullet tensor_A B -> P_bullet tensor_A B,
B=A/(AfA+rad(A)^2),
```

be the strict projection onto `B^q[-M]`. Put `J=rad(A)`, let
`J^ell=0`, and set `A_r=A/J^r`, `P^(r)=P_bullet tensor_A A_r`.
Then exactly one of the following first obstructions occurs.

1. `epsilon_B` does not lift to a chain endomorphism of `P^(2)`. Writing
   `D_(i,a)` for the scalar coefficient matrix of an arrow `a` in the
   linearized differential, this is precisely failure to solve

   ```text
   X_(i-1,v)D_(i,a)=D_(i,a)X_(i,u)
   ```

   with `X_(M,p)` the projection onto `ker(ell_M)`, `X_(i,p)=0` for
   `i!=M`, and the complementary-vertex matrices unknown.

2. It lifts to `P^(r)` for some maximal `2<=r<ell`, but not to
   `P^(r+1)`. For every such lift, the commutator of any graded lift to the
   next layer gives a nonzero class

   ```text
   o_r in H^1 ker(
      End_(A_(r+1))(P^(r+1)) -> End_(A_r)(P^(r))),
   ```

   whose matrices have coefficients in `J^r/J^(r+1)`. This kernel mapping
   complex has zero differential: minimal differential entries lie in `J`,
   so their products with `J^r/J^(r+1)` vanish.

The obstruction class is independent of the graded lift and vanishes
exactly when a chain lift exists. Some first obstruction must occur because
a lift through all radical layers would contradict Claim 68's nonlifting
theorem. At a radical stage the class is therefore a literal nonzero
commutator matrix, not a class modulo further new-layer corrections. This
is characteristic-free.

Evidence:
- [`2026-08-10-084325-terminal-free-summands-have-a-first-bridge-or-radical-depth-obstruction.md`](notes/2026-08-10-084325-terminal-free-summands-have-a-first-bridge-or-radical-depth-obstruction.md)

Dependencies: claim 68; mapping-complex obstruction theory, radical
filtration, and linearized minimal resolutions

### 70. The first radical-depth obstruction is off-diagonal

Status: proved/agent

Statement: Retain Claim 69's `q>0` branch and suppose the bridge-linear
intertwining system is solvable. Then the terminal projection has an
idempotent chain lift to `P^(2)`. At every later successful radical stage
the lift may again be chosen idempotent.

If `r>=2` is the first failed radical stage, choose an idempotent lift
`epsilon_r` over `A/J^r` and an idempotent graded lift `tilde epsilon` over
`A/J^(r+1)`. Relative to the resulting image/complement decomposition, its
literal nonzero obstruction from Claim 69 is

```text
[d,tilde epsilon] = [ 0  u ]
                      [ v  0 ],
```

where `u,v` have coefficients in `J^r/J^(r+1)` and at least one is
nonzero. Thus the first radical failure is a cross-extension between the
selected terminal summand and its complement; it has no internal diagonal
component. This is characteristic-free.

Evidence:
- [`2026-08-10-085811-first-radical-lifting-obstruction-is-off-diagonal.md`](notes/2026-08-10-085811-first-radical-lifting-obstruction-is-off-diagonal.md)

Dependencies: claim 69; functorial primary decomposition, idempotent lifting
across square-zero ideals, and the mapping-complex derivation identity

### 71. Commutative vertex quotients do not give derived loop balancing

Status: proved/agent; verified-computationally over Q, GF(2), and GF(5)

Statement: Over any field, let `A=kQ/(x^2,xab,abx,aba,bxa,bab)`, with
`x:p->p`, `a:p->f`, `b:f->p`, and traversal-order products. Then `dim A=9`
and `B=A/AfA=A/(AfA+rad(A)^2)=k[x]/(x^2)`. As a right `B`-module,
`Tor_2^A(B,B)=k U direct-sum B V`, with left action
`xU=Vx`, `xV=0`. Thus `(x_l-x_r)V=-Vx!=0`, and the loop difference is
not null-homotopic on `B tensor_A^L B`.

Evidence:
- [2026-09-05 correction and signed normal form](notes/2026-09-05-091800-noncentral-derived-loop-actions-and-terminal-parity.md)
- [QPA verification manifest](../../results/extension-conjecture-proof/noncentral-derived-loop-actions.md)

Dependencies: an explicit projective-resolution prefix; comparison lifting;
finite-dimensional tensor--Hom duality for the computational verification

### 72. A first radical cross-obstruction has no formal quadratic identity

Status: proved/agent

Statement: In Claim 70's first failed radical stage, put
`I_r=J^r/J^(r+1)` and write the differential relative to the idempotent
graded splitting as

```text
d = [ d_E  u ]
    [  v  d_F ],
```

with `u,v` valued in `I_r`. Minimality gives
`J I_r=I_r J=I_r^2=0`. Therefore `d^2=0` is equivalent simply to
`d_E^2=d_F^2=0` and imposes no condition on `u,v`. Conversely every
corner-compatible pair of `I_r`-valued cross-matrices gives a differential
once the diagonal blocks are complexes.

Thus Claim 70's off-diagonal class alone cannot supply Claim 57's
matrix-square identities. A propagation theorem from this branch must use
the selected terminal summand's ancestry through lower filtration layers,
not merely the first commutator and the equation `d^2=0`.

Evidence:
- [`2026-08-10-092108-off-diagonal-first-layer-has-no-quadratic-propagation-identity.md`](notes/2026-08-10-092108-off-diagonal-first-layer-has-no-quadratic-propagation-identity.md)

Dependencies: claim 70; multiplication in the radical filtration

### 73. The square universal comparison has an exact marked identity block

Status: proved/agent

Statement: Retain Claim 67 and suppose its top Yoneda multiplication is
surjective, so `q=0`. Write `m=dim Ext_A^1(S,S)` and
`b=dim Ext_A^M(S,S)`. For the comparison
`F:P_bullet^(S^m)->P_bullet^(R_E)` lifting the universal inclusion, there
are projective bases with

```text
P_M^(S^m)=(pA)^(mb) direct-sum C,
P_M^(R_E)=(pA)^(mb) direct-sum D,
F_M=id_((pA)^(mb)) direct-sum H,       C,D in add(fA).
```

After restriction to `Gamma=fAf`, put `U=pAf`,
`W=U^(mb) direct-sum Cf`, `W'=U^(mb) direct-sum Df`, and let
`0->X_T->W->Z^m->0` be the final restricted syzygy sequence. The universal
tail map is the restriction of `G=id_(U^(mb)) direct-sum Hf`. If
`h:W->Y=Omega_A^M(K_E)f` extends it and `j:Y->W'` is inclusion, then
uniquely

```text
jh-G=t pi
```

for a map `t:Z^m->W'`. Thus every extension in Claim 66 must cancel the
literal identity on the complete marked bridge block through the terminal
quotient. Equivalently, the projective comparison cone contains an exact
contractible block `(pA)^(mb) --1--> (pA)^(mb)`.

Evidence:
- [`2026-08-10-092848-square-universal-comparison-has-an-exact-identity-normal-form.md`](notes/2026-08-10-092848-square-universal-comparison-has-an-exact-identity-normal-form.md)

Dependencies: claims 66--67; Gaussian elimination over projective
decompositions and the cokernel universal property

### 74. An extendable square comparison is nonzero on bridge tops

Status: proved/agent

Statement: Retain Claim 73. If the universal tail map
`gamma:X_T->Y` extends across

```text
0 -> X_T -> U^(mb) direct-sum P -> Z^m -> 0,
```

then at least one component `U->Y` of every extension induces a nonzero map
on semisimple tops. Equivalently, the marked image is not contained in
`Y rad(Gamma)`.

Indeed, otherwise Claim 73's affine identity-cancellation equation reduces
modulo `rad(Gamma)` to a left inverse for the terminal map
`U^(mb)->Z^m`. Cancelling that split block places `X_T` entirely inside the
projective summand `P`, so the extended `gamma` factors through a
`Gamma`-projective, contradicting Claim 65. Moreover every reverse-pairing
contraction has radical image because
`fApAf subset rad(fAf)`. Thus, in the square branch, Claim 66's
non-contraction alternative is witnessed already on semisimple tops.

Evidence:
- [`2026-08-10-093332-square-branch-extensions-must-be-nonzero-on-bridge-tops.md`](notes/2026-08-10-093332-square-branch-extensions-must-be-nonzero-on-bridge-tops.md)

Dependencies: claims 65--66 and 73; Nakayama's lemma and split cancellation

### 75. A bridge-top witness is a path-compatible mixed-Ext escape

Status: proved/agent

Statement: Retain Claim 74 in the square branch. If the universal corner
tail map extends, then some primitive `e_y<=f` satisfies

```text
pAe_y!=0,
Ext_A^(M+1)(S_p,S_y)!=0.
```

Indeed, Claim 74 gives a common simple in the `fAf`-tops of `pAf` and
`Omega_A^M(K_E)f`. Exact induction identifies the latter occurrence with
`Ext_A^M(K_E,S_y)!=0`. In the long exact sequence of
`0->K_E->p rad(A)->S_p^m->0`, both groups adjacent to this correction Ext
are copies of `Ext_A^(M+1)(S_p,S_y)`, forcing the displayed nonvanishing.

Applied to `A^op`, the result says that a square, extendable opposite
comparison gives some `e_z<=f` with

```text
e_zAp!=0,
Ext_A^(M+1)(S_z,S_p)!=0.
```

The two endpoints need not coincide, and no nonzero Yoneda product is
asserted.

Evidence:
- [`2026-08-10-094303-bridge-top-witnesses-are-path-compatible-mixed-ext-escapes.md`](notes/2026-08-10-094303-bridge-top-witnesses-are-path-compatible-mixed-ext-escapes.md)

Dependencies: claims 6, 67, and 74; dimension shifting and opposite
duality

### 76. One bridge component carries both square-branch defects

Status: proved/agent

Statement: In Claims 73--75's extendable square branch, let
`h_1,...,h_(mb):U=pAf->Y` be the marked components of any extension of the
universal tail map. After a scalar basis change among the marked summands,
one component `h:U->Y` satisfies simultaneously

```text
h(U) not-subset Y rad(fAf),
h notin P_(fAf)(U,Y)+C_p(U,Y).
```

Indeed, the span of the marked components is contained in neither the
radical-image subspace, by Claim 74, nor the projective-plus-contraction
subspace, by Claim 65. Two proper linear subspaces cannot cover a vector
space, so one linear combination avoids both; it can be made a component by
an invertible marked basis change. This is characteristic-free.

Evidence:
- [`2026-08-10-094727-one-bridge-component-carries-both-top-and-relative-stable-defects.md`](notes/2026-08-10-094727-one-bridge-component-carries-both-top-and-relative-stable-defects.md)

Dependencies: claims 65 and 73--75; elementary linear algebra

### 77. A periodicity return can be a new Yoneda-category generator

Status: verified-computationally

Statement: For the 12-dimensional two-vertex algebra

```text
kQ/(x^2+ab, xa+ay, y^2, ba, all paths of length four)
```

over each of `Q`, `GF(2)`, and `GF(5)`, one has

```text
dim Ext_A^3(S_1,S_2)=dim Ext_A^1(S_2,S_1)
 =dim Ext_A^4(S_1,S_1)=1,
```

but the Yoneda product from the first two displayed groups to the third is
zero. Nevertheless `Omega_A^4(S_1)~=S_1`. Thus a path-compatible mixed
escape and an available return class need not produce the compensating
self-return by binary Yoneda composition. Moreover the numbers of new
self-Ext-algebra generators in degrees zero through eight are

```text
(1,1,0,0,1,0,0,0,0),
```

so the degree-four return is a genuinely new self-Ext-algebra generator,
not any product of lower-degree self-extension classes. The reverse mixed
product

```text
Ext_A^1(S_1,S_2) tensor Ext_A^3(S_2,S_1)
    -> Ext_A^4(S_1,S_1)
```

also vanishes. These two asymmetric products, the self-products, and the
zero middle product through `S_2` exhaust every positive-degree binary
factorization through a simple module. Thus the periodicity class is a new
generator of the full Yoneda category on the two simples. The rational
result persists after
characteristic-zero scalar extension.

Evidence:
- [`2026-08-10-095756-path-compatible-mixed-classes-need-not-produce-the-compensating-return.md`](notes/2026-08-10-095756-path-compatible-mixed-classes-need-not-produce-the-compensating-return.md)
- [`verify_degree_three_escape.py`](../../experiments/extension-conjecture-proof/verify_degree_three_escape.py)
- [`degree-three-escape.json`](../../results/extension-conjecture-proof/degree-three-escape.json)

Dependencies: exact QPA minimal resolutions, Ext-algebra generators, and
comparison-map Yoneda products; flat scalar extension for the
characteristic-zero consequence

### 78. The bounded one-loop base change has an interval dichotomy

Status: proved/agent

Statement: Let `A` be split basic and finite-dimensional, and let `S_p` be
a right simple with one loop and bounded self-Ext. Set `f=1-p`,
`B=A/(AfA+rad(A)^2)=k[epsilon]/(epsilon^2)`, and
`M=max{i:Ext_A^i(S_p,S_p)!=0}`. The base change of the minimal resolution
is a finite direct sum of interval complexes `I[a,b]` with one copy of `B`
in each indicated degree and differential `epsilon`. Exactly one interval
starts at zero. No strict projection onto a nonempty proper union of
intervals lifts to an endomorphism of the original resolution.

If there is one interval, it is `[0,M]`, with `M>=2` of either parity, and

```text
Ext_A^*(S_p,S_p)=k[alpha]/(alpha^(M+1)), |alpha|=1,
A/AfA=k[x]/(x^2),       K_alpha=pAfA,
dim Ext_A^i(K_alpha,S_p)=1 if i=M-1, and 0 otherwise.
```

The terminal singleton multiplicity is `dim ker D_M`, where
`epsilon D_M` is the last differential; this is Claim 68's top Yoneda
cokernel dimension.

Evidence:
- [Interval decomposition and kernel proof](notes/2026-08-10-103152-dual-numbers-base-change-has-a-canonical-interval-dichotomy.md), excluding its odd-parity conclusion
- [2026-09-05 correction and signed normal form](notes/2026-09-05-091800-noncentral-derived-loop-actions-and-terminal-parity.md)

Dependencies: claims 4 and 67--70; interval decomposition for a finite
line quiver; long exact Ext and the comparison theorem

### 79. The isolated correction return retains a signed loop coefficient

Status: proved/agent (localized trace input proved/literature)

Statement: In Claim 78's single-interval case in characteristic zero,
write the unique marked term of the minimal resolution of `K=pAfA` as
`Q_(M-1)=pA direct-sum F`, with `F in add(fA)`. For a loop lift `x`, every
comparison lifting of `L_x:K->K` has diagonal marked coefficient

```text
w=(-1)^(M-1)x mod pAfAp.
```

Evidence:
- [Localized trace calculation](notes/2026-08-10-105044-the-isolated-correction-return-retains-the-loop-coefficient.md)
- [2026-09-05 correction and signed normal form](notes/2026-09-05-091800-noncentral-derived-loop-actions-and-terminal-parity.md), retaining the alternating sign
- Igusa--Liu--Paquette, arXiv:1103.5361, source lines 251--387

Dependencies: claim 78; localized Hattori--Stallings trace and comparison maps

### 80. The isolated endpoint comparison has a parity-dependent loop action

Status: proved/agent

Statement: In Claim 78's single-interval case in characteristic zero, put
`B=A/AfA=k[x]/(x^2)`. The minimal resolutions of `S_p` and `B` base change
to `I[0,M]` and `B[0] direct-sum B[M]`, respectively. The radical inclusion
`S_p->B` has endpoint comparison `(x,1)`, after normalizing the final
marked basis. Left multiplication by `x` on the latter complex acts as
`diag(x,(-1)^(M-1)x)`.

Evidence:
- [Endpoint comparison](notes/2026-08-10-112808-the-isolated-unit-and-loop-form-the-pagoda-endpoint-packet.md)
- [2026-09-05 correction and signed normal form](notes/2026-09-05-091800-noncentral-derived-loop-actions-and-terminal-parity.md), with the corrected terminal sign

Dependencies: claims 61 and 78--79; comparison maps and base change

### 81. A single interval has a parity-twisted Koszul-dual normal form

Status: proved/agent (Koszul-duality input proved/literature)

Statement: In Claim 78's single-interval case over a characteristic-zero
field, put `N=M+1>=3` and `d=M-1`. The graded algebra
`H(RHom_A(S_p,S_p))=k[u]/(u^N)`, `|u|=1`, is intrinsically formal. For
`Q=A /^L AfA`, its continuous Koszul dual has cohomology

```text
H(Q)=k<x,eta>/(x^2, eta x-(-1)^d x eta),
|x|=0,       |eta|=-d.
```

Write `B=k[x]/(x^2)` and `Gamma=fAf`. For `j>=1`,
`Tor_j^Gamma(pAf,fAp)` is `B eta^q` if `j=qd-1` for an integer `q>=1`,
and zero otherwise. The right action on `B eta^q` is twisted by
`x -> (-1)^(dq)x`. For `M=2` there is also
`H^(-1)(Q)=B eta`, the nonzero kernel of the forward Morita pairing;
it is not part of the positive bridge-Tor formula.

Evidence:
- [Intrinsic-formality degree calculation](notes/2026-08-10-125203-one-interval-has-a-formal-truncated-power-normal-form.md)
- [2026-09-05 correction and signed normal form](notes/2026-09-05-091800-noncentral-derived-loop-actions-and-terminal-parity.md), with explicit signed comparison maps for the Koszul dual

Dependencies: claims 1, 26, and 78; the graded bimodule resolution of a
truncated polynomial algebra; continuous Koszul duality

### 82. A cubic-zero loop forces a third or fourth self-extension

Status: proved/agent

Statement: Let `A` be a finite-dimensional split basic algebra over a field
of characteristic zero, let `S` be the simple at a primitive idempotent
`p`, and let `J=rad(A)`. If `dim_k Ext_A^1(S,S)=1` and some
`x in pJp` satisfies `x notin pJ^2p` and `x^3=0`, then
`Ext_A^3(S,S)!=0` or `Ext_A^4(S,S)!=0`. The degree-four endpoint is
sharp, even for a four-periodic simple over a 12-dimensional algebra.
In particular, every representative of the nonzero loop direction in
the hypothetical single-interval case `M=2` of Claim 78 has nilpotency
index at least four.

Evidence:
- [Cubic-loop obstruction and sharp periodic example](notes/2026-09-05-095910-cubic-loop-forces-third-or-fourth-self-extension.md)
- [Exact QPA verification of the sharpness example](../../results/extension-conjecture-proof/cubic-loop-fourth-return.md)

Dependencies: claims 1, 12, 27, and 28; continuous bar duality for a
minimal A-infinity model; complete semifree lifting

### 83. Fourth-power nilpotence excludes terminal self-Ext degree two

Status: proved/agent

Statement: Over a field of characteristic zero, put
`D=k<<X,Y>>`, `|X|=0`, `|Y|=-1`, `dY=X^2`. In the homotopy category
of complete augmented dg algebras there is no morphism
`k[t]/(t^4)->D` taking `t` to a nonzero multiple of `[X]` in `H^0(D)`.
Consequently every representative `x` of the nonzero loop direction in
Claim 78's hypothetical single-interval case `M=2` satisfies `x^4!=0`
and has nilpotency index at least five.

Evidence:
- [Fourth-power obstruction](notes/2026-09-05-101920-fourth-power-obstruction-to-terminal-degree-two.md)
- [Exact symbolic certificate](../../results/extension-conjecture-proof/fourth-power-ainfinity-obstruction.md)

Dependencies: claims 27, 28, and 81; Keller, arXiv:math/0510508v3,
`AinfProcICRA.tex` lines 693--706; continuous Koszul biduality and
complete semifree lifting

### 84. The three-cell model has a degreewise-finite sixth-power dg realization

Status: proved/agent

Statement: Over every characteristic-zero field there exists a nonpositive
augmented dg algebra `C` quasi-isomorphic to `k<X,Y>`, `|X|=0`,
`|Y|=-1`, `dY=X^2`, such that `C^0=k[t]/(t^6)` and
`dim_k C^(-n)=36*7^(n-1)` for `n>=1`. Its augmentation ideal satisfies
`I^r intersect C^(-n)=0` for `r>6n+5`. Thus `H^0(C)=k[t]/(t^2)`,
its residue is perfect, and `RHom_C(k,k)~=k[u]/(u^3)`, `|u|=1`.
In particular degreewise finiteness and degreewise nilpotence do not
imply a dg no-loop theorem. No realization as the idempotent derived
quotient of an ordinary finite-dimensional algebra is asserted.

Evidence:
- [Sixth-power strict dg realization](notes/2026-09-05-103305-sixth-power-strict-dg-realization.md)

Dependencies: claim 28; the graded bimodule resolution of `k[u]/(u^3)`;
Hochschild obstruction theory for A-infinity morphisms; Keller,
arXiv:math/0510508v3, `AinfProcICRA.tex` lines 693--706; continuous
Koszul biduality and the relative-cylinder construction in the proof

### 85. Cyclic bridges force shortened modules and a central reverse pairing

Status: proved/agent

Statement: Let `A` be finite-dimensional split basic over a characteristic-zero
field, `p` primitive, `f=1-p`, `R=pAp=k[x]/(x^N)` with `N>=4`,
`Gamma=fAf`, and `A/AfA=k[x]/(x^2)`. Suppose `U=pAf` is cyclic on the
left over `R`, `V=fAp` is cyclic on the right over `R`, and the marked
simple satisfies `dim Ext_A^2(S,S)=1` and `Ext_A^3(S,S)=0`. Then, for
`L=N-2`, there are generators with `U=R_L a`, `V=b R_L`, `ab=x^2`,
where `R_L=k[x]/(x^L)`. Both complementary actions come from the same
surjection `rho:Gamma->k+x^2R_L`, and `psi(r)=bra` has central image in
`Gamma`, with `rho(psi(r))=x^2r` and `psi(r)psi(s)=psi(x^2rs)`.
In particular, free rank-one bridges with `dim Ext_A^2(S,S)=1` force
`Ext_A^3(S,S)!=0` in this scope.

Evidence:
- [Cyclic-bridge Morita obstruction](notes/2026-09-05-105729-cyclic-bridge-morita-obstruction.md)

Dependencies: claims 1, 27, and 28; minimal projective covers and duality

### 86. Cyclic bridges force a sharp third-or-fourth return

Status: proved/agent

Statement: Let `A` be finite-dimensional split basic over a characteristic-zero
field, `p` primitive, `f=1-p`, `pAp=k[x]/(x^N)` with `N>=2`, and
`A/AfA=k[x]/(x^2)`. Suppose `pAf` is cyclic on the left over `pAp`
and `fAp` is cyclic on the right over `pAp`. If the marked simple satisfies
`dim_k Ext_A^2(S,S)=1`, then `Ext_A^3(S,S)!=0` or `Ext_A^4(S,S)!=0`.
The fourth-degree alternative is necessary for every `N>=4`.
Consequently Claim 78's terminal-degree-two single interval has no
realization with univariate marked corner and cyclic bridges.

Evidence:
- [Cyclic bridges force a fourth return](notes/2026-09-05-111506-cyclic-bridges-force-a-fourth-return.md)
- [Finite verification of sharpness examples](../../results/extension-conjecture-proof/cyclic-bridge-fourth-return.md)

Dependencies: claims 3, 82, and 85; minimal projective covers

### 87. Short bridges with second-layer radical actions force a finite return

Status: proved/agent

Statement: Let `A` be finite-dimensional split basic over any field, `p`
primitive, `f=1-p`, `R=pAp=k[x]/(x^N)` with `N>=4`, and
`A/AfA=k[x]/(x^2)`. Put `Gamma=fAf`, `U=pAf`, and `V=fAp`. Assume
`x^(N-2)U=0=Vx^(N-2)`, `U rad(Gamma) subset x^2U`, and
`rad(Gamma)V subset Vx^2`. No cyclicity is required. If the marked simple
satisfies `dim_k Ext_A^2(S,S)=1`, then `Ext_A^3(S,S)!=0` or
`Ext_A^4(S,S)!=0`. The fourth-degree bound is sharp for every `N>=4`.

Evidence:
- [Short bridges with second-layer radical actions](notes/2026-09-05-113511-short-bridges-with-second-layer-radical-actions.md)
- [Noncyclic examples and exact finite checks](../../results/extension-conjecture-proof/noncyclic-short-bridge-return.md)

Dependencies: quadratic minimal-relation count; minimal projective covers;
claim 86's explicit family for sharpness

### 88. A faithful cyclic bridge forces infinitely many self-extensions

Status: proved/agent

Statement: Let `A` be finite-dimensional split basic over any field, `p`
primitive, `f=1-p`, `R=pAp=k[x]/(x^N)` with `N>=2`, and
`A/AfA=k[x]/(x^2)`. Put `Gamma=fAf`, `U=pAf`, and `V=fAp`. If
either `V` is nonzero, cyclic as a right `R`-module, and faithful as a
left `Gamma`-module, or `U` is nonzero, cyclic as a left `R`-module,
and faithful as a right `Gamma`-module, then the marked simple has
`Ext_A^n(S_p,S_p)!=0` for infinitely many `n>0`. There is no restriction
on second self-Ext or the other bridge. These hypotheses force `Gamma`
to be local and hence `A` to have two vertices.

Evidence:
- [Uniform infinite-return theorem and the boundary of faithfulness](notes/2026-09-05-121103-faithful-cyclic-bridge-forces-infinite-returns.md)

Dependencies: claims 6 and 24 (their exact-tail constructions, independent
of the withdrawn Euler claim); Igusa--Liu--Paquette,
arXiv:1103.5361v1, `arxiv-source.tex` lines 509--515

### 89. Comparable bridges over a Tor-persistent commutative corner force recurrence

Status: proved/agent

Statement: Let `A` be finite-dimensional split basic over any field, `p`
primitive, `f=1-p!=0`, `Gamma=fAf`, `U=pAf`, and `V=fAp`. Suppose
`Gamma` is commutative and Tor-persistent: eventual self-Tor vanishing
for any finite `Gamma`-module implies finite projective dimension.
Identify left and right `Gamma`-modules by commutativity. If
`U in thick(V direct-sum Gamma)` in `D^b(mod Gamma)`, or conversely
`V in thick(U direct-sum Gamma)`, then
`Ext_A^1(S_p,S_p)!=0` implies nonzero self-Ext in infinitely many
degrees. In particular `U~=V` suffices. The corner condition holds if
each local factor is a complete intersection, has embedding dimension
at most three, or has radical cube zero.

Evidence:
- [Finite bridge coresolutions force self-Tor vanishing](notes/2026-09-05-124247-nonfaithful-cyclic-bridges-and-self-tor.md)

Dependencies: claims 6 and 24; Strong No Loop Theorem;
Avramov--Iyengar--Nasseh--Sather-Wagstaff, arXiv:2005.10808v1,
`arxiv-source.tex` lines 968--992; Lyle--Montaño--Sather-Wagstaff,
arXiv:2007.09174v4, `JPAA.tex` lines 409--427

### 90. Cyclic bridges with a split annihilator complement satisfy Extension

Status: proved/agent

Statement: Let `A` be finite-dimensional split basic over any field, `p`
primitive, `f=1-p`, `R=pAp=k[x]/(x^N)` with `N>=2`, and
`A/AfA=k[x]/(x^2)`. Put `Gamma=fAf`, `U=pAf`, and `V=fAp`.
If both bridges are nonzero and cyclic over `R` on their respective
sides and there is a two-sided ideal `K` of `Gamma` with
`UK=0=KV`, `Gamma=kf+VU+K`, and `K intersect VU=0`, then the marked
simple has nonzero self-Ext in infinitely many degrees. The case
`K=0` includes `Gamma=kf+VU`; no commutativity is required of `K`.
Neither faithfulness nor a condition on
second self-Ext is required. In particular this holds for every
admissible bound-quiver algebra on `x:p->p, a:p->q, b:q->p` whose
relations include `x^2-ab`, with arbitrary additional admissible
relations.

Evidence:
- [Split annihilators and constant complementary tails](notes/2026-09-05-131623-split-annihilators-and-constant-corner-tails.md)
- [Nonfaithful cyclic bridges and self-Tor of the final tail](notes/2026-09-05-124247-nonfaithful-cyclic-bridges-and-self-tor.md)
- [Fixed checks in the length cases and an additional-loop family](../../results/extension-conjecture-proof/nonfaithful-cyclic-bridge-classes.md)

Dependencies: claims 24, 88, and 89; AINS arXiv:2005.10808v1,
`arxiv-source.tex` lines 596--602, 997--1004, 1033--1050, and 1125--1131

### 91. Cyclic bridges force constant final tails and two recurrence criteria

Status: proved/agent

Statement: Let `A` be finite-dimensional split basic over any field with
exactly two primitive vertices `p,q`, `R=pAp=k[x]/(x^N)`, `N>=2`,
and `Ext_A^1(S_p,S_p)!=0`. Suppose `U=pAq` is nonzero cyclic as a
left `R`-module. If `M` is the last nonzero self-Ext degree, then in
the minimal left resolution `P_n=(Ap)^(b_n) direct-sum (Aq)^(c_n)`
there is an integer `r>0` with `c_n=r` for every `n>=M+2`.
For a nonzero cyclic right bridge `qAp`, the analogous statement
holds for the right marked simple. Under either bridge hypothesis,
self-Ext is nonzero in infinitely many degrees if either (a) `A` is
self-injective and the field is algebraic over a finite field, or
(b) `qAq=C x_k D`, where `C,D` are finite-dimensional split local
algebras with nonzero radicals. Case (b) permits noncommutative
factors and arbitrary fields. Neither criterion requires a dual-number
vertex quotient or cyclicity of the other bridge.

Evidence:
- [Constant-tail proof and its two consequences](notes/2026-09-05-131623-split-annihilators-and-constant-corner-tails.md)

Dependencies: claim 6; Igusa--Liu--Paquette, arXiv:1103.5361v1,
`arxiv-source.tex` lines 509--515; minimal resolutions over truncated
polynomial rings; stable syzygy equivalence for self-injective algebras

### 92. Two-vertex standardly graded algebras with radical fourth power zero satisfy Extension

Status: proved/literature

Statement: Let `A=kQ/I` be finite-dimensional standardly graded over any
field, with exactly two vertices and `J^4=0`, where J is its radical. If Q
has a loop at p, then the p-diagonal entry of the inverse graded Cartan matrix
is not a polynomial and `Ext_A^n(S_p,S_p)!=0` for infinitely many n>0.
Koszulity is not required; the statement does not assert every-degree recurrence.

Evidence:
- Kaufman, *On the Extension Conjecture for Koszul Algebras* (2026),
  Theorem 4.25, printed pp. 68–72, and Proposition 4.18, printed pp. 62–63
- [Source audit and exact grading boundary](notes/2026-09-16-171555-kaufman-dissertation-integration.md)

Dependencies: graded Cartan Euler identity; standard generation in degree one

### 93. Quadratic Gröbner bases force every-degree self-extension at a loop

Status: proved/literature

Statement: Let `A=kQ/I` be finite-dimensional over any field, with I admitting
a homogeneous quadratic Gröbner basis for an admissible path order. If Q
has a loop at p, then `Ext_A^n(S_p,S_p)!=0` for every n>=1.
The hypothesis is the existence of such a basis, not merely Koszulity.

Evidence:
- Kaufman (2026), Theorem 6.17, printed p. 125 (PDF p. 132)
- [Source audit, including the fixed-order argument](notes/2026-09-16-171555-kaufman-dissertation-integration.md)

Dependencies: AGS resolution; Kaufman Proposition 6.14 and Theorem 6.15

### 94. Coherent Koszul duals are characterized by eventual quasi-Koszul syzygies

Status: proved/literature

Statement: Let A be a finite-dimensional split basic Koszul algebra over any
field, use right A-modules, and set `E=Ext_A^*(A_0,A_0)^op` and
`F(M)=Ext_A^*(M,A_0)`, a right E-module. The following are equivalent:
E is graded right coherent; every finite right A-module M has a syzygy N
with F(N) generated in cohomological degree zero; and F(M) is finitely
generated for every such M. The syzygy index may depend on M, and M need
not be gradable.

Evidence:
- Kaufman (2026), Theorems 5.14, 5.28, and 5.30, printed pp. 86,102–104
- [Source audit and the kernel criterion](notes/2026-09-16-171555-kaufman-dissertation-integration.md)

Dependencies: Kaufman Proposition 5.11, Theorem 5.17, and Proposition 5.29

### 95. A loop ideal in a finite-dimensional Koszul algebra's dual can fail finite presentation

Status: proved/literature

Statement: Over every field there is a finite-dimensional split basic Koszul
algebra A with radical cube zero whose dual E has a degree-one loop u such
that the graded right ideal uE is not finitely presented. In the same example
all powers of u are nonzero. Thus even loop-ideal `FP_infinity` cannot be
assumed universally, and its failure does not imply failure of Extension.

Evidence:
- Kaufman (2026), Example 5.13, printed pp. 85–86 (PDF pp. 92–93)
- [Presentation and complete normal-form verification](notes/2026-09-16-171555-kaufman-dissertation-integration.md)

Dependencies: quadratic Gröbner normal forms; Koszul duality

### 96. Regular quantum-exterior endomorphism packets satisfy Extension

Status: proved/agent

Statement: Let k be any field, q nonzero, and
`R=k<x,y>/(x²,y²,xy-qyx)`. Let M(lambda,m) have two m-dimensional
spaces U,V, with x:U->V the identity, y:U->V the Jordan block
J_m(lambda), and xV=yV=0. For any finite set of distinct pairs
(lambda,m), every simple of `End_R(R direct_sum sum M(lambda,m))`
with nonzero first self-Ext has infinitely many nonzero self-Ext
groups. This holds on both module sides, without an order assumption on q.

Evidence:
- [Exact retract and graded-Cartan proof](notes/2026-10-07-223809-regular-quantum-packets-retain-loop-extensions.md)

Dependencies: claim 3; minimal graded projective resolutions

### 97. Power-action quantum endomorphism algebras satisfy Extension

Status: proved/agent

Statement: Let k contain q of infinite multiplicative order, let
`1<=r<N<=2r`, put `R=k<x,y>/(x^N,y²,xy-qyx)` and
`M=R/(y-x^r)R`. Every looped simple of `A=End_R(R direct_sum M)`
has infinitely many nonzero self-Ext groups, on either module side.
The M vertex has min(N-r,2r-N) loops; the simple at the R vertex
always has infinitely many nonzero self-Ext groups.

Evidence:
- [Hom-space and graded-Cartan calculation](notes/2026-10-07-230920-power-action-quantum-modules-and-the-cartan-obstruction.md)

Dependencies: minimal graded projective resolutions

### 98. Arbitrary pairings of nonzero regular quantum-exterior bridges satisfy Extension

Status: proved/agent

Statement: Let A be a finite-dimensional split basic algebra over any
field k, p primitive, and f=1-p. Suppose
`fAf=k<x,y>/(x²,y²,xy-qyx)`, where q has infinite order. Suppose the
right module pAf and left module fAp are, up to projective summands,
finite sums of modules on a top and radical of equal dimension with
x acting from top to radical by the identity, y by an invertible matrix,
and x,y killing the radical. Then nonzero first self-Ext of S_p implies
nonzero self-Ext in infinitely many degrees. No further condition is
imposed on pAp, its actions, the corner pairings, or a grading.

Evidence:
- [Regular bridge Tor and the proper-quotient obstruction](notes/2026-10-08-000430-regular-bridges-and-the-proper-quotient-obstruction.md)

Dependencies: claim 23; derived-quotient triangle

### 99. Opposite Tor vanishings do not imply finite-prefix compatibility

Status: proved/agent

Statement: For `R=Q<x,y>/(x³,y³,xy-2yx)` there are explicit
three-dimensional right modules U,Y and left modules V,X, all of infinite
projective dimension and not eventually periodic, such that for every n>0,
`dim Tor_n^R(U,V)=2` and
`Tor_n^R(U,X)=Tor_n^R(Y,V)=Tor_n^R(Y,X)=0`.
Their minimal resolutions have one copy of R in every degree. Nevertheless,
`X` is not in `thick(R direct_sum V)` in `D^b(R-mod)`, and `Y` is not
in `thick(R direct_sum U)` in `D^b(mod-R)`. In particular the finite
bridge coresolutions required by Claim 24 do not exist for these modules.

Evidence:
- [Modules and all-degree resolutions](notes/2026-10-08-005708-a-nine-dimensional-corner-with-compatible-tor-tails.md)
- [Detecting families and the finite-prefix obstruction](notes/2026-10-08-012803-tor-tests-obstruct-the-quantum-packet-prefix.md)
- [Exact QPA checks of the Tor identities and obstructions](../../results/extension-conjecture-proof/quantum-nine-tor-packet.md)

Dependencies: explicit matrix factorizations in R; Frobenius duality; long exact Tor sequences

### 100. A loop with last self-extension in degree eight

Status: proved/literature

Statement: Over every characteristic-zero field k there is a 387-dimensional elementary k-algebra A with seven simples and a one-dimensional right simple S of infinite projective and injective dimensions such that the Hilbert series of Ext*(S,S) is (1+q)(1+q²+q⁴)(1+q³). Thus the universal Extension Conjecture is refuted.

Evidence:

- [Tang, hexagon:2611.01451v1](https://hexagonmath.org/2611.01451v1), main theorem, TeX lines 189–200.
- [Proof audit and finite certificate](notes/2026-11-30-213851-tang-extension-counterexample-audit.md)

Dependencies: none.
