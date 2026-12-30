# Cover-free deletion framework: relative AR structure, exact counts, and the two residual inequalities

Date: 2026-08-22T00:50:12+09:00
Agent: Claude (Fable 5)
Goal served: the owner's new return condition (proof of Conjecture A over an
algebraically closed field without covering techniques).

## Summary

Everything below is proved directly in `A-mod`; no cover is used.  Let `A`
be basic representation-finite over an algebraically closed field, `E` a
simple with idempotent `e`, `B=A/AeA`, `H=H_E={X in ind A : [X:E]!=0}`,
`ind B = ind A \ H`.  For `X in ind A` let `V_X -> X` be the sink map and
`X -> W_X` the source map; write `V_X=V_X^B (+) V_X^H` for the `B`- and
`H`-parts, and the same for `W_X`.  `R(M)` is the largest `B`-submodule of
`M`, `L(M)=M/MeA` the largest `B`-quotient, `rho(M)=|R(M)|_(+)`,
`lambda(M)=|L(M)|_(+)` (numbers of indecomposable summands).

1. (Lemma 1) `(Gen P(E), B-mod)` and `(B-mod, Cogen I(E))` are torsion pairs,
   so Ringel--Vossieck's relative Auslander--Reiten theorem (Hammocks §3,
   valid for every finite-dimensional algebra) applies to `B-mod` from both
   sides: for `M in ind B` the `B`-sink map is `R(V_M) -> M`, the `B`-source
   map is `M -> L(W_M)`, `tau_B M = R(tau_A M)`, `tau_B^- M = L(tau_A^- M)`.
2. (Lemma 2) `R` is exact on every almost split sequence ending outside
   `B-mod`; `L` is exact on every almost split sequence starting outside
   `B-mod`.
3. (Proposition 3) Exact counts, all cover-free:

   ```text
   chi(B-mod) = sum_(X in ind B) ( 1 - rho(V_X) + rho(tau_A X) ),
   c_E = sum_(X in ind B) rho(V_X^H) = sum_(M in ind B) lambda(W_M^H),
   r_E = #{ Y in H : tau_A^- Y in ind B, R(Y) != 0 },
   S(A)-S(B) = R_E + c_E - r_E,
   R_E = 2N_E - A_E - x_E - p_H + i_H - 1 = N_E - a_E + t_E - 1,
   S(A)-S(B)+1 = sum_(Y in H) [ 1 - indeg(Y) + [Y nonproj]
                                + (1-rho(Y)) ( [tau_A^- Y in B] - out_B(Y) ) ].
   ```

   Here `p_H` = number of projectives in `H`, `i_H=#{Y in H: tau_A^- Y in B}`,
   `out_B(Y)` = arrows from `Y` into `ind B`, and `a_E, t_E` are Claim 11's
   arrows and meshes touching `H`.
4. (Proposition 4) Every new `B`-mesh is `0 -> R(Y) -> U -> tau_A^- Y -> 0`
   for a unique `Y in H` with `tau_A^- Y in B`, `R(Y)!=0`; putting
   `M=R(Y)`, `X=tau_A^- Y`, `p=tau_A^- M`, one has `p in H`, `X=L(p)`, and
   `U = V_X^B (+) R(V_X^H) = W_M^B (+) L(W_M^H)`.  The new arrows in the
   middle term of this mesh are exactly the summands of `R(V_X^H)` (into
   `X`) and of `L(W_M^H)` (out of `M`).
5. (Reduction, corrected 2026-08-22T01:40+09:00) Conjecture A's
   inequality would follow, by induction on rank, from the two statements

   ```text
   (I)  R_E >= 0,          (II)  c_E >= r_E,
   ```

   for every representation-finite `A` and every simple `E`.  Both hold in
   all 88 pairs of the first census and are Claims 3 and 9 in the directed
   case, **but (I) is false in general**: the broad cyclic census
   (Section 7) has two pairs with `R_E=-1`, `c_E-r_E=1`, `Delta=0`.  (II)
   holds in all 156 pairs.  So the termwise split is not the right one; the
   surplus drop must be controlled as a whole.  Section 6--7 record the
   status.

## 1. Two torsion pairs and the relative AR theorem

Let `T=Gen(P(E))={M : M=MeA}` and `F=B-mod={M : Me=0}`.  `T` is closed under
quotients and extensions (projectivity of `P(E)`), `F` is closed under
submodules and extensions (exactness of `(-)e`), and `Hom(T,F)=0`; the
torsion submodule of `M` is the trace `MeA`, the torsion-free quotient is
`L(M)`.  Dually `(B-mod, Cogen I(E))` is a torsion pair with torsion
submodule `R(M)`.  Ringel--Vossieck, *Hammocks* §3 (extraction lines
332--355, quoting Hoshino) is stated for an arbitrary finite-dimensional
algebra and an arbitrary torsion pair: for `M` indecomposable in the
torsion-free class `F` with source map `f:M->M'`, the map `M->L(M')` is the
source map of `M` in `F`; if `Ext^1(F,M)=0` it is surjective and
`tau_F^- M=0`; otherwise it is injective with cokernel `L(tau_A^- M)`, which
is then `tau_F^- M`.  Applied to `F=B-mod` and to the dual pair:

```text
B-source map of M:  M -> L(W_M),      tau_B^- M = L(tau_A^- M),
B-sink map of M:    R(V_M) -> M,      tau_B M   = R(tau_A M),
```

with the convention `tau_A^(+-)` of a projective/injective equal to zero.
In particular `M in ind B` is `B`-projective iff it is `A`-projective or
`R(tau_A M)=0`, and `B`-injective iff `A`-injective or `L(tau_A^- M)=0`.
The minimality of these maps is part of the cited theorem.  (Claim 8 used
the same theorem in the directed setting; nothing there needs
directedness.)

## 2. Exactness of `R` and `L` on almost split sequences

Lemma 2.  Let `0 -> tau Z -> V -> Z -> 0` be almost split in `A-mod` with
`Z` not in `B-mod`.  Then `0 -> R(tau Z) -> R(V) -> R(Z) -> 0` is exact.
Dually, if `tau Z` is not in `B-mod` then `0 -> L(tau Z) -> L(V) -> L(Z) -> 0`
is exact.

Proof.  `R=Hom_A(A/AeA,-)` is left exact; the cokernel of `R(V)->R(Z)` is
the image of the connecting map `Hom_A(A/AeA,Z) -> Ext^1_A(A/AeA,tau Z)`,
which sends `phi` to the pullback of the sequence along `phi`.  Write
`A/AeA = (+) W_i` with `W_i` indecomposable `B`-modules.  Since `Z` is not a
`B`-module, no component `W_i -> Z` is a split epimorphism, so each factors
through the sink map `V -> Z`; hence `phi` factors through `V` and the
pullback splits.  The dual statement follows by applying `D` and passing to
`A^op`.  QED

Remark.  For `Z in ind B` the same argument shows exactness unless `Z` is a
summand of `A/AeA`, i.e. unless `Z` is `B`-projective; this recovers the
`B`-projectivity criterion of Section 1.

## 3. Exact counts

Proposition 3 (cover-free).  With the notation of the summary:

(a) `chi(B-mod) = sum_(X in ind B) (1 - rho(V_X) + rho(tau_A X))`, where
`rho(tau_A X):=0` if `X` is `A`-projective.

(b) `c_E = sum_(X in ind B) rho(V_X^H) = sum_(M in ind B) lambda(W_M^H)`.

(c) `r_E = #{Y in H : tau_A^- Y in ind B, R(Y)!=0}`, and the map
`Y -> (R(Y), tau_A^- Y)` is a bijection from this set onto the set of new
`B`-meshes.

(d) `S(A)-S(B) = R_E + c_E - r_E` with
`R_E = 2N_E - A_E - x_E - p_H + i_H - 1 = N_E - a_E + t_E - 1`.

(e) `S(A)-S(B)+1 = sum_(Y in H) w(Y)`,
`w(Y) = 1 - indeg(Y) + [Y nonproj] + (1-rho(Y))([tau_A^- Y in B] - out_B(Y))`.

Proof.  (a) Fix `X in ind B`.  By Section 1 the `B`-sink map is
`R(V_X)=V_X^B (+) R(V_X^H) -> X`, so `indeg_B(X)=rho(V_X)`, and `X` is
`B`-nonprojective iff `R(tau_A X)!=0`, in which case `tau_B X=R(tau_A X)` is
indecomposable, so `[X B-nonprojective]=rho(tau_A X)`.  Sum the mesh formula
`chi = sum_X (1 - indeg(X) + [X nonproj])` for `B`.

(b) The `B`-irreducible maps into `X` are the summands of `R(V_X)`; those
that are already `A`-irreducible are the summands of `V_X^B` (an irreducible
map between `B`-modules stays irreducible in the full subcategory `B-mod`,
and `dim irr_B >= dim irr_A` there).  So the new arrows into `X` are the
summands of `R(V_X^H)`, with multiplicity.  The source-side formula is dual.

(c) Let `0 -> M -> U -> X -> 0` be a `B`-mesh.  If `tau_A X in B` then `X`
is `B`-nonprojective with `tau_B X=tau_A X`, and the `A`-mesh ending at `X`
has `V_X e = 0` by exactness of `(-)e`, so `V_X` is a `B`-module and the two
meshes coincide.  If `tau_A X =: Y in H` then the `B`-mesh is not an
`A`-mesh supported in `B` (an `A`-mesh ending at `X` has `tau_A X=Y` not in
`B`).  Hence the new meshes are exactly the `B`-meshes ending at those
`X in ind B` which are `B`-nonprojective with `tau_A X in H`, i.e. at
`X=tau_A^- Y` with `Y in H`, `R(Y)!=0`.

(d) `S(A)-S(B) = (chi(A)-n) - (chi(B)-(n-1))`.  Split `chi(A)` over `H`
and `ind B` and subtract (a):

```text
S(A)-S(B)+1 = sum_(Y in H)(1-indeg(Y)+[Y nonproj])
            + sum_(X in B)( rho(V_X) - indeg(X) + [X nonproj_A] - rho(tau_A X) ).
```

For `X in B`, `rho(V_X)-indeg(X) = -(|V_X^H| - rho(V_X^H))` and
`[X nonproj_A]-rho(tau_A X) = [tau_A X in H](1-rho(tau_A X))`.  Summing
the first over `X` gives `-(x_out - c_E)` where `x_out` counts arrows from
`H` to `B`; summing the second over `X` and reindexing by `Y=tau_A X in H`
gives `sum_(Y in H, tau^- Y in B)(1-rho(Y)) = i_H - r_E` by (c) (`rho(Y)`
is `0` or `1` for such `Y`, since `R(Y)=tau_B(tau_A^- Y)`).  Together,

```text
S(A)-S(B)+1 = [ 2N_E - A_E - x_in - p_H ] - x_out + c_E + i_H - r_E,
```

which is (d) with `x_E=x_in+x_out`; the closed-star form
`N_E-a_E+t_E-1` is Claim 11's `R_E`, and the two agree because the only
meshes touching `H` with both end terms in `B` would have a middle term in
`H`, which is impossible by `(-)e`-exactness.

(e) Reindex the `X`-sums of (d) by the `H`-endpoints:
`x_out - c_E = sum_(Y in H) out_B(Y)(1-rho(Y))`, and the previous display
gives (e).  QED

Computational control: (a), (b), (c), (e) verified in all 88 pairs of the
census (`.research-scratch/magnitude-module-categories/claude-layer-hammock/local_matching.py`,
`local_matching.json`); (d) agrees with Claim 11's `R_E` there.

## 4. Local structure of a new mesh

Proposition 4.  Let `Y in H` with `X:=tau_A^- Y in ind B` and `M:=R(Y)!=0`.
Then `M` is indecomposable, `p:=tau_A^- M` lies in `H`, `L(p)=X`, and the
new `B`-mesh is

```text
0 -> M -> U -> X -> 0,    U = V_X^B (+) R(V_X^H) = W_M^B (+) L(W_M^H),
```

the two decompositions being the sink-side and source-side descriptions of
the same module.  Moreover `M = Y ∩ R(V_X)` inside `V_X`, and:

- if `R(V_X^H)=0` then `V_X^H ~= Y/M` and the component `Y -> V_X^H` of
  the almost split monomorphism is the canonical projection;
- if `L(W_M^H)=0` then `W_M^H ~= peA` and the component `W_M^H -> p` is
  the inclusion of the trace.

Proof.  `M=tau_B X` is indecomposable; `tau_B^- M = X` and Section 1 give
`X=L(tau_A^- M)=L(p)`; if `p` were in `B` then `X=p` and `tau_A X=M` in
`B`, contradicting `tau_A X=Y in H`.  The two forms of `U` are the `B`-sink
and `B`-source maps of Section 1.  Since `Y` is a submodule of `V_X`,
`R(Y)=Y ∩ R(V_X)`.  If `R(V_X^H)=0` then `R(V_X)=V_X^B=U`, and
`0 -> M -> U -> X -> 0` exact forces `V_X = Y + U`, so
`V_X^H ~= V_X/U ~= Y/(Y ∩ U)=Y/M`, the isomorphism being induced by the
component `Y -> V_X^H`.  The source-side statement is dual.  QED

Call a new mesh *bad* if `R(V_X^H)=0` and `L(W_M^H)=0`, i.e. if no new
arrow lies in its middle term.  In the census there is no bad mesh among
140 new meshes (88 pairs; joint distribution of
`(|R(V_X^H)|,|L(W_M^H)|)`: `(1,1)`:74, `(1,0)`:17, `(0,2)`:15, `(2,0)`:11,
`(1,2)`:9, `(2,1)`:8, `(0,1)`:6).  In the directed case Claim 9 proves
more: a plus-side mesh has `R(V_X^H)!=0`, a minus-side mesh has
`L(W_M^H)!=0`.

## 5. The matching formulation of (II)

Form the bipartite graph with the new meshes on one side and the new arrows
(each summand of each `R(V_X^H)`, with multiplicity) on the other, a mesh
`(M,X)` being adjacent to the new arrows into `X` and out of `M`.
`c_E >= r_E` follows from a matching saturating the meshes.  In the census a
saturating matching exists in all 88 pairs.  Claim 8's component bound
(general, cover-free) gives `c_E - r_E >= -(number of components of the
support graph on ind B that are trees with a perfect matching by new
meshes and all other edges unit new arrows)`; a bad mesh is the smallest
such component, the next is two meshes joined by one arrow.  So (II) is
equivalent to excluding these defect `-1` trees.

## 6. Status of (I) and (II)

- Both are theorems in the directed case (Claims 3, 5, 9).
- Both hold in the 88-pair census (14 non-directed algebras: loop_rad2_D4,
  cycle2/3_rad2_D4, loop_x3_arm_dx2, six cyclic Nakayama, Kupisch,
  Iyama XDE(3), lollipop, bowtie; 10 directed controls).  Ranges:
  `R_E in {0,1,2}`, `c_E-r_E in {0,1,2}`.
- `R_E` is not the Ringel--Vossieck excess of the radical-layer hammock
  `H(E)` (RV §9): `Delta = e(H(E)) + c_E - r_E` fails in 3 of 88 pairs
  (loop_x3_arm_dx2 `E=1`: `Delta=2`, `e(H(E))=3`, `c=r=0`;
  loop_x3_arm_dx2 `E=2` and Iyama XDE(3) `E=2`: `Delta - e - c + r = +1`),
  and `Delta >= e(H(E))` fails once.  The formal support excess
  `e_dir=2N_E-A_E-p_E-1` satisfies `R_E = e_dir - (x_E - p'_H - i_H)` with
  `p'_H=#{Y in H: tau_A Y in B}`; in the directed case `x_E=p'_H+i_H`.
- Equality case: for a special biserial `A`, `S(A)=S(B)=0`, so (I) and (II)
  predict `R_E=0` and `c_E=r_E`; this holds for all Nakayama, lollipop and
  bowtie pairs of the census.
- Cyclic-cover experiment (intuition only; not part of any proof chain,
  `.research-scratch/magnitude-module-categories/claude-top-hammock/`,
  `m=7`, GF(2), four cases: loop_x3_arm_dx2 `E=1,2`, loop_rad2_D4 `E=1`,
  cycle2_rad2_D4 `E=2`).  Deleting the lifts `x_0,x_1,...` of `E` one at a
  time in `A_7`, the drops are `6,2,2,2,2,0,0`, `3,2,2,2,2,2,1`,
  `2,1,1,1,1,1,0`, `1,1,1,1,1,1,1`: every generic step equals `Delta`.  At a
  generic step `j` the hammock `H_j` of `x_j` in `C=A_7/(x_0..x_(j-1))`
  pushes down bijectively onto `H_E`, its vertices are exactly the bottom
  layers `(X,d_min(X))` of `H(E)`, it is a thin hammock (`h≡1`, so
  `e(H_j)=0`), and `Delta = c_j - r_j` entirely: `(e,c_j,r_j)=(0,6,4)`,
  `(0,7,5)`, `(0,4,3)`, `(0,4,3)` against downstairs
  `(R_E,c_E,r_E)=(2,0,0)`, `(1,3,2)`, `(1,0,0)`, `(0,4,3)`.  The inherited
  arrows of `H_j` are the `Gamma_A`-arrows `Y->X` in `H_E` with
  `d_min(X)=d_min(Y)+1`, inherited meshes those with
  `d_min(tau X)=d_min(X)-2`; the other arrows of `H_j` are new in `C`
  (compositions through modules whose bottom layer lies elsewhere, e.g.
  `X1->X6->X12` with `d_min=5,1,7`).  So the quantity that a direct proof
  must control is not `e(H(E))` but the boundary count of a thin
  section; the cover-free frontier remains (I) and (II) above.

## 7. Broad cyclic census (2026-08-22, `.research-scratch/magnitude-module-categories/claude-broad-cyclic/`)

Strata (GF(2), knitting; rep-finiteness by qpa's separated-quiver
certificate for `rad^2=0` and exhaustion otherwise): S1 two-vertex quivers
with `<=3` arrows containing a cycle, `rad^2=0`, up to swapping vertices
(10 algebras, 5 rep-finite, 10 pairs); S2 two-vertex `rad^3=0` with
`<=2` arrows plus loop-and-arrow variants (7, 7, 14 pairs); S3 trivial
extensions `T(kQ)` for `Q=A_3` (two orientations), `D_4` (two), `D_5`,
`E_6`, via qpa `trivial_extension` (7 incl. a hand-built `D_4` duplicate,
all rep-finite, 29 pairs); S4 oriented triangle with `rad^2,rad^3,rad^4=0`
and triangle plus loop/parallel/reverse arrow with `rad^2=0` (6, 5, 15
pairs).  Total 30 algebras, 24 rep-finite, 68 pairs; together with the
first census, 156 pairs.

Results: `Delta>=0` and `c_E>=r_E` in all 68 pairs; no bad mesh; a
saturating matching in every pair; no support-graph component with more
new meshes than new arrows (defect distribution over 39 components:
`-8:1, -5:4, -4:2, -2:8, -1:12, 0:12`).  `R_E<0` in exactly two pairs:

- `S1_L1+a+b_rad2`, `E=S_2`: quiver `x:1->1, a:1->2, b:2->1`, all paths of
  length 2 zero; `N=8`, `S(A)=0`, `B=k[x]/(x^2)`, `Delta=0`, `c_E=2`
  (`S_1->P_B`, `P_B->S_1` both new), `r_E=1` (`tau_B S_1=S_1`), `R_E=-1`,
  `e_dir=1`.
- `S4_triangle+rev21_rad2`, `E=S_3`: quiver `1->2->3->1` plus `2->1`, all
  paths of length 2 zero; `N=10`, `S(A)=0`, `B` the `rad^2=0` two-cycle,
  `Delta=0`, `c_E=2`, `r_E=1`, `R_E=-1`, `e_dir=1`.

Both are special biserial, so `Delta=0` is forced and the single new mesh
carries two new arrows.  Largest values: `T(kE_6)`, `E=3`: `R_E=10`,
`c=r=0`; `T(kE_6)`, `E=6`: `c_E-r_E=8`, `R_E=2`; `R_E=e_dir` in 60 of 68
pairs.

## Canonical implications

- Record Proposition 3 and 4 as a claim (general, cover-free exact
  structure of primitive deletion) and (I), (II) as the two residual
  inequalities of the cover-free programme.
- The non-covering campaign's frontier is: a decomposition of
  `S(A)-S(B)` with provably nonnegative terms; (I) `R_E>=0` is refuted, (II)
  `c_E>=r_E` is open and supported by 156 pairs, and the layered
  "top/bottom section" drop (Section 6) is the candidate intrinsic first
  term, being tested as a pure Schur-complement identity on the layered
  mesh matrix.
