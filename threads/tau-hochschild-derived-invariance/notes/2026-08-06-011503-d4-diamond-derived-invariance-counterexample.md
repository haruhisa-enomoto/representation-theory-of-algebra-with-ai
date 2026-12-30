# A smooth derived-invariance counterexample for tau-Hochschild cohomology

Date: 2026-08-06T01:15:03+09:00
Agent: codex
Status: proved/agent

## Result

Tau-Hochschild cohomology is not invariant under derived equivalence among
finite-global-dimension algebras. The counterexample below works over every
field and occurs in the first open case: global dimensions one and two,
cohomological degree one.

Marco Armenta asks whether tau-Hochschild (co)homology is derived invariant in
the finite-global-dimension class in arXiv:2607.10913v1, source
`tau-h-serre-tt.tex`, lines 510--520. The load-bearing numerical input is the
degree-one formula of Cibils--Lanzilotta--Marcos--Solotar,
arXiv:2509.05135v2, source `CLMS_tau_Happel_Han_052026.tex`, lines 803--811:

`dim HH_tau^1(A) = dim Z(A) - sum_x dim e_x A e_x + sum_{a in Q_1} dim e_{t(a)} A e_{s(a)}`.

The displayed formula uses the source's right-to-left path-product convention.

## The hereditary algebra and tilting module

Fix an arbitrary field `k`. Let `H=kQ`, where `Q` has vertices `1,2,3,4` and
arrows

`2->1`, `2->3`, `2->4`.

Thus `Q` is the outward-oriented Dynkin quiver `D4`. For a subset
`S` of the leaves `{1,3,4}`, let `M_S` be the representation having a copy of
`k` at vertex `2` and at the leaves in `S`, zero elsewhere, with identity maps
on the arrows from `2` to the leaves in `S`. Put

`X_0=S_1`, `X_1=M_{1}`, `X_2=M_{1,3}`, `X_3=M_{1,4}`

and `T=X_0 direct-sum X_1 direct-sum X_2 direct-sum X_3`.

Write `P_i` for the indecomposable right projective at vertex `i`. The three
nonprojective summands have projective resolutions

```text
0 -> P_3 direct-sum P_4 -> P_2 -> M_{1}   -> 0,
0 -> P_4                  -> P_2 -> M_{1,3} -> 0,
0 -> P_3                  -> P_2 -> M_{1,4} -> 0.
```

For any summand `N` of `T`, these resolutions give

```text
Ext^1_H(M_{1},N)   = coker(N_2 -> N_3 direct-sum N_4),
Ext^1_H(M_{1,3},N) = coker(N_2 -> N_4),
Ext^1_H(M_{1,4},N) = coker(N_2 -> N_3).
```

Each displayed map is either onto an identity component or has zero target.
Hence `Ext^1_H(T,T)=0`; higher Ext groups vanish because `H` is hereditary.

Generation is also explicit. There are exact sequences

```text
0 -> P_2 -> M_{1,3} direct-sum M_{1,4} -> M_{1} -> 0,
0 -> P_3 -> M_{1,3} -> M_{1} -> 0,
0 -> P_4 -> M_{1,4} -> M_{1} -> 0,
0 -> P_1 -> S_1 -> 0.
```

In the first sequence, the map is diagonal at vertices `2` and `1`, and uses
the respective single summand at vertices `3` and `4`. Taking their direct
sum produces `0->H->T_0->T_1->0` with `T_0,T_1` in `add(T)`. Therefore `T`
is a classical one-tilting module over every field.

## The endomorphism algebra

For subsets `S,R` among `{1}`, `{1,3}`, and `{1,4}`, direct inspection gives

`Hom_H(M_S,M_R)=k` exactly when `R` is contained in `S`, and zero otherwise.

Also `Hom_H(S_1,M_S)=k` and `Hom_H(M_S,S_1)=0`. The irreducible maps therefore
form the diamond

```text
          M_{1,3}
         /       \
S_1 ----           ---- M_{1}
         \       /
          M_{1,4}
```

with both arrows directed from left to right. The two length-two composites
are nonzero maps in the one-dimensional space `Hom_H(S_1,M_{1})`, so after
rescaling arrows they are equal. Consequently `B=End_H(T)` is the
commutative-diamond algebra: with arrows

`x:0->u`, `p:u->1`, `y:0->v`, `q:v->1`,

its single relation in left-to-right notation is `xp-yq=0`. Thus `dim B=9`.
The simple at `0` has a projective resolution

`0->P_1->P_u direct-sum P_v->P_0->S_0->0`,

while the other simples have projective dimension at most one. Hence
`gldim B=2`. The classical tilting theorem now gives

`D^b(mod-H) equivalent to D^b(mod-B)`.

If one's endomorphism convention produces `B^op`, reflection of the diamond
gives `B^op` isomorphic to `B`, so the pair is unchanged.

## The separating tau-Hochschild group

Both algebras are connected and triangular, so their centers are `k`, and all
four diagonal corners have dimension one. For `H`, each of its three arrows
contributes a one-dimensional Peirce space to the degree-one formula. Hence

`dim_k HH_tau^1(H)=1-4+3=0`.

For `B`, each of the four cover arrows likewise contributes a one-dimensional
Peirce space. The commutativity relation only identifies the two paths across
the whole diamond and does not change a cover-arrow corner. Hence

`dim_k HH_tau^1(B)=1-4+4=1`.

Thus derived-equivalent finite-global-dimension algebras have nonisomorphic
degree-one tau-Hochschild cohomology. Since their semisimple quotients are
`k^4`, the separability hypothesis in the source is automatic. This gives a
negative answer to Armenta's question over every field.

## Computational audit

The QPA verifier independently constructs the four modules, checks their
projective dimensions and the full `4 by 4` Ext-one matrix, recognizes the
tilting module, computes the endomorphism presentation, verifies dimension
`9`, one diamond relation, global dimension `2`, and center dimension `1`,
and evaluates both degree-one formulas after explicitly translating QPA's
left-to-right path convention. It passes over `GF(2)` and over `Q`.

The exact command, engine version, conventions, and expected output are in
[the verification manifest](../../../results/tau-hochschild-derived-invariance/d4-diamond-counterexample.md).

## Canonical implications

- Armenta's finite-global-dimension derived-invariance question has a negative
  answer, already in degree one and with maximum global dimension two.
- The failure is in tau-Hochschild cohomology; no homological mismatch is
  needed to refute invariance of the combined package.
