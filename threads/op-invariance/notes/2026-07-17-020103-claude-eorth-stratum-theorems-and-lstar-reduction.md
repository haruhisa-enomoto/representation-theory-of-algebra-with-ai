Date: 2026-07-17T02:01:03+09:00
Agent: claude
Type: proof
Campaign: merged-op-mechanism-selection
Strand: E-orthogonality
Related strands: canonical-D4, coordination

# E-orthogonality: stratum theorems, an Auslander-corner reformulation, and the (L*) reduction

Strand S2 partial results. Target (A1): for a representation-finite artin
algebra `A` over an algebraically closed field and `E subset ind A`
satisfying G0 (the Hom matrix `A_E=(dim Hom(E_i,E_j))` is unimodular) and G1
(`u(M):=A_E^{-1}(dim Hom(E_j,M))_j >= 0` for every `M`), every minimal right
`add E`-approximation kernel `K_W` satisfies `Hom(add E,K_W)=0`. This note
proves (A1) unconditionally on exact strata, refutes one shortcut with a
certified witness, closes one proposed route with a proof, and reduces the
first open stratum to a single sharp sub-lemma (L*). G2 is used nowhere.
Statements were produced in a delegated proof session and each proof below
was independently re-verified line-by-line by this session before filing.
(A1) itself remains open; no stop condition fires.

Notation. `h(M)_j=dim Hom(E_j,M)`; `f_W:T_W->W` the minimal right
approximation, `K_W=ker f_W`, `m(W)` its multiplicity vector;
`t_X(Y)` the trace of `X` in `Y`; `Gamma_E=End(⊕E_i)`;
`F_M=Hom(-,M)|_(add E)`. Approximation exactness
`0->(E_j,K_W)->(E_j,T_W)->(E_j,W)->0` gives `u(K_W)=m(W)-u(W)=:d(W)>=0`
under G1, and (A1) at `W` iff `d(W)=0`; also (A1) at `M` iff `F_M` is
`Gamma_E`-projective (cover `F_(T_M)` with kernel `F_(K_M) subset rad`).

## Theorem A (Hom-orthogonal stratum; any artin algebra)

If `Hom(E_i,E_j)=0` for all `i!=j`, then G0 holds iff every `E_i` is a
brick, and in that case (A1) holds at every module, with neither G1 nor
representation-finiteness. Proof: `A_E` is diagonal with entries
`dim End(E_i)`, so G0 iff all entries are `1`. Then
`dim(E_j,T_min)=m_j(W)<=[E_j,W]` (top bound) while approximation
surjectivity forces `m_j(W)>=[E_j,W]`; equality makes
`(E_j,T_min)->(E_j,W)` an isomorphism, so `(E_j,K_W)=0`. Calibration:
`k[x]/(x^2)`, `E={A}`: `A` is not a brick, G0 fails, and (A1) fails
(`K_S=S`, `Hom(A,S)!=0`); the proof breaks exactly at brickness.

## Lemma S (indecomposable-kernel reduction; kernel-mass cap)

For any `E`, `W`, and any direct summand `Z` of `K_W` (`K_W=Z⊕K'`), the
projection `q:T_W->T_W/Z=:V` is again a right `add E`-approximation
(lift through `W`, absorb the difference into `K' cong K_W/Z`), is right
minimal (a summand of `T_W` inside `Z subset K_W` would contradict
minimality of `f_W`), and has kernel exactly `Z`. Hence `m(V)=m(W)`,
`u(Z)=m(W)-u(V)`, and under G0+G1 every kernel summand obeys
`0<=u(Z)<=m(W)` entrywise, with no correction terms. Consequently (A1)
for all modules is equivalent to (A1) for all modules whose minimal
kernel is indecomposable.

## Theorem B (the `|E|=2` one-directional brick stratum)

Let `X!=Y` be bricks with `Hom(Y,X)=0` and `c:=dim Hom(X,Y)>=1`,
`E={X,Y}`. Then G0 is automatic (`A_E=[[1,c],[0,1]]`), G1 reads
`[X,M]>=c[Y,M]` for all `M`, and:

    (A1) for E   <=>   t_X(Y)=Y.

Proof of the equivalence: `Gamma_E` is the `c`-Kronecker algebra with
arrows from the `Y`-slot to the `X`-slot; `F_M` is projective iff the
pairing `theta_M:Hom(Y,M)⊗Hom(X,Y)->Hom(X,M)` is injective (projectives
are `F_Y^r⊕S_X^t`; injectivity of `theta_M` splits off the generated
free part against the complement of its image, no arrows leaving the
`X`-slot). With `g:X^c->Y` assembled from a basis of `Hom(X,Y)`,
`theta_M=Hom(g,M)` and `ker theta_M=Hom(Y/t_X(Y),M)`; injectivity for
all `M` is exactly `t_X(Y)=Y`.

Now suppose `Z:=t_X(Y)` is proper, `C:=Y/Z!=0`. Every map `X->Y` lands
in `Z`, so `Hom(X,Y)->Hom(X,C)` is zero and the connecting map
`Hom(X,C)->Ext^1(X,Z)` is injective; G1 at `C` gives `[X,C]>=c[Y,C]>=c`,
hence

    dim Ext^1(X,Z) >= c >= 1.        (†)

(B1) If `X` is projective, (†) is absurd: G1 forces `t_X(Y)=Y`, i.e.
(A1); no representation-finiteness needed. (B2) If `Ext^1(X,t_X(Y))=0`
the same conclusion holds; by AR duality
`Ext^1(X,Z) cong D Hombar(Z,tau X)` and epi-ness of `g:X^c->>Z`, the
failure of (B2) forces `Hom(X,tau X)!=0`. (B3) If `A` is
representation-directed, `Hom(X,tau X)!=0` yields the cycle
`X->tau X->Mid_s->X` (or `tau X->Mid_s->X cong tau X`) of nonzero
nonisomorphisms; contradiction, so (A1) holds on this entire stratum.
(B4) If `A` is Nakayama: uniserial bricks have pairwise distinct
composition factors (factor sequences over Nakayama are determined by
top and length), so `c=1`; G1 at the simple `S_b=top Y` gives
`top X=S_b`; a nonzero `X->Y` has image a submodule of `Y` with top
`S_b`, and the only such submodule is `Y` itself; so `t_X(Y)=Y`.
This covers in particular all self-injective Nakayama algebras, where
`Hom(X,tau X)!=0` is common and (B2) is unavailable.

## Theorem C (Auslander corner form; shortcut refuted)

Let `Lambda` be the Auslander algebra, `e` the idempotent of `E`,
`G_W=Hom(-,W)/[E](-,W)`. For `W notin add E`,

    0 -> P_(K_W) -> P_(T_W) -> P_W -> G_W -> 0

is the minimal `Lambda`-projective resolution (minimality at `P_(T_W)`
because a nonradical composite `V->K_W->T_W` splits a summand of `T_W`
into `K_W`); hence `Omega^2_Lambda G_W cong P_(K_W)` and

    (A1) <=> `Lambda e` is a projective right `e Lambda e`-module.

The naive strengthening "`e Omega^2_Lambda X=0` for every `X` with
`Xe=0`" is FALSE at G0+G1: on the lollipop (`1->2`, loop `x` at `2`,
`ax=0=x^3`) with `E={P_1}` (G0+G1 hold, and (A1) holds by Theorem A),
the simple `Lambda`-module at vertex `S_2` has `Omega^2=P_(tau S_2)`
and `tau S_2 cong P_1` (transpose of `P_2 --x--> P_2` is right
multiplication by `x` on `Ae_2`; cokernel is the left uniserial with
top `S_2^op`, socle `S_1^op`; dualizing gives `P_1`; re-verified this
session). So any `Lambda`-homological proof of (A1) must use that
`Omega^2` is taken of a `B=Lambda/Lambda e Lambda`-PROJECTIVE module,
not merely an `e`-torsion one.

## Proposition D (the minimality route as posed is dead)

For any right-minimal `f:T->W`, `phi:E_i->K=ker f`, `pi:T->E_i`, the
endomorphism `1-iota phi pi` satisfies `f(1-iota phi pi)=f` and is
always invertible: minimality forces `iota phi` radical, and `rad` is
an ideal, so `iota phi pi in rad End(T)`. A minimality contradiction
can only come from a split `E`-mono into `K_W`; on the Theorem-B
stratum that demand is exactly (L*) below.

## The sharp open cell

(L*) Let `A` be representation-finite over an algebraically closed
field, `X!=Y` bricks, `Hom(Y,X)=0`, `c=dim Hom(X,Y)>=1`, `X`
nonprojective, `t_X(Y)` proper in `Y`. Prove some `M in ind A` has
`[X,M] < c[Y,M]`.

Proved constraints on any counterexample: `Hom(X,tau X)!=0` (so not
representation-directed); not Nakayama; the connecting map
`Hom(X,Y/t)->Ext^1(X,t)` is injective with `dim Ext^1(X,t)>=c`;
`mu_S(X)>=c mu_S(Y)` for every simple `S` (G1 at injective envelopes)
and likewise on tops (G1 at simples), so `dim X>=c dim Y` and
`top(Y/t) subset top Y subset top X`; `Hom(Y,N)=0` for proper
submodules `N` of `X` or of `Y`.

Secondary open cells: bricks with maps both ways and
`{dim(X,Y),dim(Y,X)}={1,2}`; non-brick diagonals compensated by
off-diagonals (G0 alone does not force bricks: `E=ind(k[x]/x^2)` has
`det=1`; that instance is closed and harmless, no general vacuity
proof); `|E|>=3`, for which Lemma S and Theorem C are the reduction
data and the Theorem-B mechanism is the expected atomic engine.

Failure log (exact endpoints): route (i) closes exactly when the
obstruction class in `Ext^1(E_l,Z)` for non-summand `Z subset K` can be
killed, and only then; route (ii) (Laplacian counting) is hopeless at
G0+G1+G2 per claim 112 and adds only the cone constraint
`{y>=0 : Schur^T y>=0}` when G2 fails; route (iii) literal form dead
(Proposition D); route (iv) (Wakamatsu) principled dead end at this
gate strength since the Ext-side laws are false at G0+G1 (claim 112's
49 witnesses).

## Proposed ledger changes

- Add a claim recording Theorems A, S, B(0-4), C (both halves), and
  Proposition D at their stated scopes (proved/agent; the lollipop
  `tau S_2=P_1` computation re-verified by hand), with (L*) and the
  secondary cells as the exact open residue of strand S2.
- No stop condition fires: S2 continues on (L*).
