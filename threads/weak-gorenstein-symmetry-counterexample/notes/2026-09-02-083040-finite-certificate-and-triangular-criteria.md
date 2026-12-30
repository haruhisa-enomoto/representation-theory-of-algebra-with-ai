Date: 2026-09-02T08:30:40+09:00
Agent: claude
Type: proof

# A finite certificate for weak Gorenstein asymmetry, and criteria for one-point coextensions

## Scope

`A` is an Artin algebra; modules are finitely generated left modules.
`M` is semi-Gorenstein-projective (semi-GP) when `Ext_A^i(M,A)=0` for all
`i>=1`; `A` is left weakly Gorenstein when every semi-GP module is
Gorenstein-projective, and right weakly Gorenstein when `A^op` is left
weakly Gorenstein.  `WGSC_all` asserts that the two properties agree for
every Artin algebra.

We use Ringel--Zhang, arXiv:1808.01809v4 (RZ).  The `℧`-quiver (TeX lines
222--300) has as vertices the indecomposable non-projective modules and an
arrow `[℧X] -> [X]` for every torsionless `X`; `Ω℧X = X` for torsionless
`X`.  Its components are `A_n`, `Ã_n`, `-ℕ`, `ℕ`, or `ℤ`, with arrows
`z -> z-1`.  The theorem in RZ 1.5 (lines 304--384) gives:

- (1) `[M]` starts a path of length `t` iff `Ext^i(M,A)=0` for `1<=i<=t`;
- (2'') `[M]` has type `ℕ` iff `M` is `∞`-torsionfree but not
  Gorenstein-projective;
- (3) `M` is Gorenstein-projective iff `[M]` starts and ends infinite paths;
- (5) `A` has `ℕ`-components iff `A^op` has `-ℕ`-components;
- Remark 3: `A` is left weakly Gorenstein iff there is no `-ℕ`-component,
  and right weakly Gorenstein iff there is no `ℕ`-component.

A minimal injective coresolution `0 -> M -> E^0 -> E^1 -> ...` with
cosyzygies `Σ^0 M = M`, `Σ^{j+1}M = coker(Σ^j M -> E^j)` is ultimately
closed at stage `n` when `Σ^n M` is a direct sum of modules each isomorphic
to a direct summand of some `Σ^i M` with `i<n` (Jans; arXiv:2408.05468,
TeX lines 939--944).

## 1. The window lemma (claim 1)

Assume the coresolution of `_AA` is ultimately closed at stage `n`.  For
every `M` and `i>=1`, dimension shifting along
`0 -> Σ^j A -> E^j -> Σ^{j+1}A -> 0` gives `Ext^i(M,Σ^j A) = Ext^{i+j}(M,A)`.
Since `Σ^n A` is a direct summand of `⊕_{j<n}(Σ^j A)^{m_j}`,

```text
Ext^{i+n}(M,A) = Ext^i(M,Σ^n A)
  is a direct summand of  ⊕_{j<n} Ext^{i+j}(M,A)^{m_j}   (i>=1).
```

If `Ext^k(M,A)=0` for `i<=k<=i+n-1`, the right side vanishes, so
`Ext^{i+n}(M,A)=0`.  Starting at `i=1` and sliding the window proves
`Ext^{1..n}(M,A)=0 => Ext^{>=1}(M,A)=0`.

Now suppose an `ℕ`-component `..., M_2, M_1, M_0` exists (arrows
`M_{k+1} -> M_k`).  By (1), `M_n` starts a path of length `n`, so
`Ext^{1..n}(M_n,A)=0`, hence `M_n` is semi-GP and starts an infinite path.
It also ends an infinite path, so by (3) it is Gorenstein-projective and
its component has type `ℤ` or `Ã`, a contradiction.  Hence no
`ℕ`-component exists and `A` is right weakly Gorenstein by Remark 3.
(arXiv:2408.05468, lines 969--971, records the same conclusion from
Huang--Tang Theorem 2.4 and RZ Theorem 1.2.)

## 2. Finite witness certificate (claim 2)

Under the hypothesis of section 1, let `M` satisfy `Ext^{1..n}(M,A)=0` and
be non-torsionless.  By the window `M` is semi-GP; a Gorenstein-projective
module is torsionless, so `M` is not Gorenstein-projective and `A` is not
left weakly Gorenstein.  With section 1, `A` refutes `WGSC_all`.  The
hypotheses are finite: the closure stage `n` is read off from finitely many
cosyzygies and their indecomposable summands; the Ext groups are finitely
many; and `M` is torsionless iff the intersection of the kernels of all
maps `M -> A` is zero.

## 3. One-point coextensions (claim 3)

Let `C` be a finite-dimensional `k`-algebra, `N` a right `C`-module,
`U=DN` (a left `C`-module), and `A=[[k,N],[0,C]]`.  Left `A`-modules are
triples `X=(V,W,f)` with `V` a `k`-space, `W` a left `C`-module, and
`f: N ⊗_C W -> V` linear; morphisms are compatible pairs.  Projectives:
`Ae_1=S_1=(k,0,0)` (simple projective) and `Ae_2=(N,C,id)`; more generally
`Ae_2 ⊗_C Q=(N ⊗_C Q, Q, id)` for projective `Q`.  The top of `X` at vertex
`1` is `coker f` and at vertex `2` is `top_C W`.

**(3.1) Syzygies.**  Let `c=dim coker f` and `π: Q -> W` the projective
cover.  The projective cover of `X` is `S_1^c ⊕ (Ae_2 ⊗ Q)`, mapping onto
`X` by a lift of `coker f` on `k^c` and by `f∘(N⊗π)` on `N⊗Q`.  Its kernel
is `ΩX=(K, Ω_C W, f')` with `K=ker(k^c ⊕ N⊗Q -> V)` and `f'` induced by
`N ⊗ (Ω_C W -> Q)`.  Because `N⊗Ω_C W -> N⊗Q -> N⊗W -> 0` is exact,
`im f' = 0 ⊕ ker(N⊗π)`, and a dimension count gives

```text
dim coker(f') = dim K - dim ker(N⊗π) = dim ker f.
```

Thus the multiplicity of `S_1` in the `(i)`-th term of the minimal
resolution of `X`, which equals `dim coker(f_{Ω^i X})`, is
`dim ker(f_{Ω^{i-1}X})` for `i>=1`.  Since `S_1` is simple and the
resolution is minimal, `Ext_A^i(X,S_1) = Hom_A(P_i,S_1)`, so

```text
dim Ext_A^i(X,Ae_1) = dim ker(f_{Ω^{i-1}X})     (i>=1).
```

Moreover `f'` is injective iff `N ⊗ (Ω_C W -> Q)` is injective iff
`Tor_1^C(N,W)=0`; when `f` is injective, `dim K = dim ker(N⊗π)`, so `f'`
is then an isomorphism onto `K` and `ΩX ≅ Ae_2 ⊗_C Ω_C W`.  Induction
gives (a): `Ext_A^{>0}(X,Ae_1)=0` iff `f` is injective and
`Tor_{>=1}^C(N,W)=0`, and then `Ω_A^j X = Ae_2 ⊗_C Ω_C^j W` for all `j>=1`,
with `P_j = Ae_2 ⊗_C Q_j` for the minimal `C`-resolution `Q_•` of `W`.

**(3.2) Ext against `Ae_2`.**  `Hom_A(Ae_2 ⊗ Q, Ae_2) = Hom_C(Q,C)`: a
morphism `(N⊗Q,Q,id) -> (N,C,id)` is determined by its `C`-component `ψ`,
with `k`-component `N⊗ψ`.  `Hom_A(S_1,Ae_2)=N`.  A morphism from an induced
module `(N⊗Q,Q,id)` to `S_1^c` is zero, because its `k`-component must kill
`im(id)=N⊗Q`; hence the component of `d_1: P_1 -> P_0` into `S_1^{c_0}`
vanishes and the `N^{c_0}` summand of `Hom_A(P_0,Ae_2)` contributes nothing
to `Ext^1`.  Under (a) the complex `Hom_A(P_{>=1},Ae_2)` is
`Hom_C(Q_{>=1},C)` with the induced differentials, so
`Ext_A^i(X,Ae_2)=Ext_C^i(W,C)` for all `i>=1`.

**(3.3) Torsionless modules.**  `X=(V,W,f)` embeds in
`A^m=(k^a ⊕ N^b, C^b, (0,id))` iff there is a `C`-embedding `ι: W -> C^b`
and an injection `V -> k^a ⊕ N^b` restricting on `im f` to `(0,N⊗ι)`;
this forces `f` injective and `N⊗ι` injective on `N⊗W`, and conversely
these suffice (send `coker f` into `k^a`).  If `W` is torsionless let
`ω: W -> P` be its minimal left `add(C)`-approximation (injective) with
cokernel `℧W`; every `ι` factors as `h∘ω`, so `N⊗ι` injective forces
`N⊗ω` injective, and `ι=ω` works conversely.  From
`0 -> W -> P -> ℧W -> 0` we get `Tor_1^C(N,P)=0 -> Tor_1^C(N,℧W) -> N⊗W ->
N⊗P`, so `N⊗ω` is injective iff `Tor_1^C(N,℧W)=0`.  Hence for torsionless
`W` and injective `f`: `X` is torsionless iff `Tor_1^C(N,℧W)=0`.

**(3.4) Proof of (b).**  Let `W'` be semi-GP without projective summands
and `W=ΩW'`.  Then `W` is torsionless, `℧W=W'` (the sequence
`0 -> W -> P -> W' -> 0` stays exact under `Hom(-,C)` because
`Ext^1(W',C)=0`, so `W -> P` is a minimal left `add(C)`-approximation), and
`Ext_C^i(W,C)=Ext_C^{i+1}(W',C)=0` for `i>=1`.  Put `X=Ae_2 ⊗_C W`, so
`f=id`.  By (a) and (3.2), `X` is semi-GP iff `Tor_{>=1}^C(N,W)=0`.  Using
`D Tor_j^C(N,Y) ≅ Ext_C^j(Y,DN)` and the shift along
`0 -> W -> P -> W' -> 0`, `Tor_j^C(N,W)=0` for all `j>=1` iff
`Ext_C^j(W,U)=0` for all `j>=1` iff `Ext_C^j(W',U)=0` for all `j>=2`.  By
(3.3), `X` is torsionless iff `Tor_1^C(N,W')=0` iff `Ext_C^1(W',U)=0`.
Finally, by (a) every semi-GP left `A`-module `Y=(V,W,f)` has `f` injective
and `Ext_C^{>=1}(W,C)=0`; since `Ext_A^1(S_1,-)=0`, `Y ≅ Ae_2⊗W ⊕ S_1^c`, and
`W` is torsionless semi-GP, hence of the form `ΩW'` with `W'=℧W` semi-GP
(RZ 1.5: `℧` preserves semi-GP torsionless modules and `Ω℧W=W`).

**(3.5) Proof of (c).**  Right `A`-modules are triples `(V',W',g)` with
`g: V' ⊗_k N -> W'`, projectives `e_1A=(k,N,id)` and `e_2A=(0,C)`.  A
module `(0,W',0)` has projective cover `(0,Q)` with kernel `(0,Ω_C W',0)`.
The injective coresolution of `_AA` is dual to the projective resolution of
the right module `D(_AA)=D(Ae_1) ⊕ D(Ae_2)=(k,0,0) ⊕ (DN,DC,g)`, where
`g: DN⊗_k N -> DC` sends `ξ⊗n` to `c ↦ ξ(nc)`.  The cover of `(k,0,0)` is
`e_1A` with kernel `(0,N,0)`.  The cover of `(DN,DC,g)` is
`(DN, DN⊗N, id) ⊕ (0,Q)` with `Q -> DC/im g` the projective cover; it is
minimal because the top of `(DN,DC,g)` is `DN` at vertex `1` and
`top(DC/im g)` at vertex `2`; its kernel is `(0,K,0)` with
`K=ker(DN⊗_k N ⊕ Q -> DC)` and `DN⊗_k N ≅ N^{dim N}`.  Hence the
`A`-syzygies of `D(_AA)` in degrees `>=1` are the `C`-syzygies of `N ⊕ K`
placed at vertex `2`, and ultimate closure for `N` and `K` over `C` gives
ultimate closure for `_AA`.  For the comparison with `DC`: resolving `N^m`
by `0 -> Q_1^m -> Q_0^m -> N^m -> 0` and lifting gives an exact sequence
`0 -> Q_1^m -> Ω(DC) ⊕ P'' -> K -> 0` with `P''` projective; the horseshoe
resolution of `K` built from those of `Q_1^m` (trivial) and
`Ω(DC) ⊕ P''` shows `Ω^j K ≅ Ω^{j+1}(DC)` up to projective summands for
`j>=1`.

## 4. Obstructions (claim 3(d))

- If `W'` is `Ω`-periodic with `Ω^p W' ≅ W'`, then
  `Ext^{1+p}(W',U)=Ext^1(Ω^p W',U)=Ext^1(W',U)`, so
  `Ext^1(W',U)!=0` contradicts `Ext^{>=2}(W',U)=0`.
- If `U` is a direct summand of `Σ^p U` for some `p>=1`, then
  `Ext^{1+p}(W',U)=Ext^1(W',Σ^p U)` contains `Ext^1(W',U)` as a summand,
  the same contradiction.
- Over a self-injective `C` every indecomposable non-projective `U` with
  ultimately closed coresolution is `Σ`-periodic, so the previous item
  applies; over a representation-finite `C`, every semi-GP `W'` is
  `Ω`-periodic (RZ 1.3); monomial algebras are syzygy-finite, hence the
  same.  If `C` is Gorenstein and `id U<∞`, then `Ext^{>=1}(W',U)=0` for
  every Gorenstein-projective `W'`, and semi-GP equals Gorenstein-projective
  over Gorenstein algebras.

## 5. Probe record (scratch, not a durable computation package)

Python QPA (Rust port commit d4ffd709), scratch script
`.research-scratch/weak-gorenstein-symmetry-counterexample/s1/`.
Ringel--Zhang's `Λ(q)`, encoded as `Λ(q)^op` with right modules as in
`lib/ringel_zhang_qpa.py`:

- over `Q` with `q=2`, the cosyzygies of the regular module have dimensions
  `6, 6, 12, 24, 48, 96, 192, 384` through `Σ^7`, on both `Λ(q)^op` and its
  opposite; over `GF(5)` with `q=2` the same doubling holds through `Σ^5`,
  and `Σ^2` decomposes as `2+2+8` with a new `8`-dimensional summand;
- `M(2)` over `Q` has common kernel of dimension `1` against the regular
  module (non-torsionless) and `Ext^{1..6}(M(2),Λ)=0`.

So `Λ(q)` is not a claim-2 witness at any stage `n<=5`; its coresolution is
not ultimately closed in the tested range.

## Canonical implications

- Claims 1--3 of this thread.
- The thread is created as the owner-approved counterexample campaign on
  `WGSC_all`; the implication-map node stays open.
