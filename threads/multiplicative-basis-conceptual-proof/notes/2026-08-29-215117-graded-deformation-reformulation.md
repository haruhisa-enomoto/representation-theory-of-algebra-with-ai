Date: 2026-08-29T21:51:17+09:00
Agent: Claude
Type: theory

# Graded deformation reformulation of the multiplicative-basis theorem

## Scope

Basic representation-finite `A` over algebraically closed `k`, `P=ray(A)`,
notation of the parent manuscript (`U(f)=R_xfR_y`, `R(f)=(rad R_x)f+f(rad R_y)`,
ray product of Construction 2.x, left-to-right composition).  This note
records three small proved facts and one exact reformulation of the target.
It does not prove the target.

## Result

1. **Grading lemma (proved).**  If `A` is positively graded, `A=⊕_{n≥0}A_n`
   with `A_0=⊕k e_x`, then every ray contains a homogeneous element, every
   `U(f)` is a graded subspace, and a homogeneous choice of arrow
   representatives is zero-detecting with proportional values on every
   contour.  Hence, for such `A`, the parent's Sections 3, 4, 6, 7 are not
   needed: only Roiter-type exactness (Section 8) remains.
2. **Ray ideals lift unconditionally (proved).**  For every ray ideal `I` of
   `P`, the span `J_I` of the rays in `I` is a two-sided ideal of `A` with
   `ray(A/J_I)≅P/I`.  No zero-detecting presentation is needed.  So in an
   induction on `dim A` (characteristic not two) all proper ray quotients of
   `A` are standard and `P` is mild.
3. **Additivity transfers (checked by reading, to be rewritten).**  The
   parent's Section 11.1 (Iyama: `gr_J(ind B)≃k(Γ_B)`) and 11.2 (additivity
   of the categorical radical degree on rays) are stated for `B=kP` but use
   `B=kP` only through the ray calculus, which holds for every distributive
   algebra.  Hence for every basic representation-finite `A` the degree
   `deg_J(r)=max{n : b_r∈J^n(P_y,P_x)}` is additive on nonzero ray products,
   deeper rays have strictly larger degree, and `gr_J(A)` has basis
   `[b_r]` with `[b_r][b_s]=c_{r,s}[b_{rs}]`, `c_{r,s}∈k^×` iff `rs≠0`.
4. **Reformulation.**  Put `G=gr_J(A)`.  By 1--3 and Roiter exactness on
   the mild `P`, `G≅kP` in every characteristic (this is the
   Bretscher--Gabriel standard form statement).  `A` is a filtered
   deformation of `kP` whose corrections are ray-preserving and of positive
   AR degree.  Therefore

   `A≅kP` follows from **Theorem H**: for a finite mild ray category `P`,
   every ray-preserving Hochschild 2-cocycle of `kP` of positive AR degree is
   the coboundary of a ray-preserving 1-cochain, when `char k≠2`.

   Here ray-preserving means: 1-cochains send `b_r` into `R(b_r)` and
   2-cochains send `(b_r,b_s)` into `R(b_{rs})` if `rs≠0` and into the span
   `D_{r,s}` of `R_x b_r(rad R_y)b_s R_z` if `rs=0`.  These form a
   subcomplex.  The diagonal (degree-zero) complex is a direct summand whose
   `H^2` vanishing is exactly the parent's Theorem 8.5.

## Evidence

**1.**  The chain of `R_x`--`R_y`-subbimodules of `A(x,y)` has at most one
member of each dimension.  For `λ∈k^×` let `g_λ` be the automorphism
`a↦λ^n a` on `A_n`; it fixes every `e_x`, so `g_λ(U(f))` is a subbimodule of
the same dimension as `U(f)`, hence equals `U(f)`.  A subspace stable under
all `g_λ` (with `k` infinite) is the sum of its homogeneous parts, so `U(f)`
and `R(f)` are graded and `U(f)/R(f)` is one-dimensional; some homogeneous
component of `U(f)` lies outside `R(f)`, and it is in the ray of `f`.

Now choose homogeneous arrow representatives.  For a path `p` with nonzero
ray `r`, `ev(p)` is homogeneous of degree `deg p` and lies in
`U(b_r)\R(b_r)`.  Since `R(b_r)` is spanned by `u b_r` and `b_r v` with `u,v`
homogeneous of positive degree, `R(b_r)` has no component in degree
`deg b_r`, while `U(b_r)=kb_r⊕R(b_r)`.  So `ev(p)∈k^×b_r` and
`deg p=deg b_r`.  For a path `p=p_1p_2` with `ray(p_1)=r`, `ray(p_2)=s`,
`rs=0`, the value `ev(p)` is homogeneous of degree `deg r+deg s` and lies in
`D=R_x b_r(rad R_y)b_s R_z`, which is graded and spanned by elements of
degree at least `deg r+deg s+1`.  Hence `ev(p)=0`.

**2.**  In `A(x,y)` the rays in `I` form a final segment of the chain, so
`J_I∩A(x,y)=U(b_q)` for the top ray `q` of `I` there; this is intrinsic.
It remains to show `b_s J_I⊆J_I` for a ray `s:w→x` and `q∈I`.  Induct on the
position of `s` in the chain of `A(w,x)` from the bottom.  The space
`b_s(rad R_x)` lies in `R(b_s)`, hence in the span of rays `s'<s`, so by
induction `b_s(rad R_x)b_q⊆J_I`.  If `sq≠0` then `b_sb_q` lies in the ray
`sq∈I`.  If `sq=0` then `b_sb_q∈D(b_s,b_q)=R_w[b_s(rad R_x)b_q]R_y⊆J_I`.
The base case is the socle ray of `A(w,x)`, for which `b_s(rad R_x)=0`.
The right-hand version is symmetric.  Units of `R_x` lift to units of
`R_x/J_I(x,x)`, so the rays of `A/J_I` are the images of the rays of `A`
not in `I`, and the product is the Rees product because
`D(f,g)+U_I(x,z)⊆R(fg)` whenever `[fg]∉I`.

**3.**  Reading of `mesh-standardness.tex` lines 19--435: Proposition
"graded mesh comparison" is stated for an arbitrary representation-finite
`B`; Lemma "projective ray layers" uses only that `J^n(P_y,P_x)` is an
endpoint subbimodule; Lemma "stable irreducible path" uses representative
independence of the ray product; Lemma "finite mesh construction" uses only
almost split sequences of `mod B`; Proposition "additivity" combines these.
For `A` not standard the last paragraph changes only by the scalars
`c_{r,s}`.  A full rewrite for general `A` is a later stratum.

**4.**  With additivity, `b_r∈J^{deg r}`, deeper rays lie in strictly
higher `J`-degree, and `b_rb_s-c_{r,s}b_{rs}∈J^{deg r+deg s+1}` (or
`b_rb_s∈J^{deg r+deg s+1}` when `rs=0`).  So `A` is a filtered algebra with
`gr_J(A)=kP` twisted by the scalar 2-cocycle `c`.  The grading lemma applies
to `gr_J(A)`; its homogeneous presentation is zero-detecting with scalar
contours, and Theorem 8.5 of the parent (valid for mild `P`) removes the
scalars, so `gr_J(A)≅kP`.  Rescaling the `b_r` makes `c≡1`.  The standard
filtered-deformation induction on degree then reduces `A≅kP` to Theorem H:
the first nonzero correction `m_i` (degree `i≥1`) is a ray-preserving
2-cocycle of `kP`; if `m_i=δφ_i` with `φ_i` ray-preserving, replacing `b_r`
by `b_r+φ_i(b_r)` (still in the ray `r`) removes it.  Finiteness of the
degrees ends the induction.

**Check on Riedtmann's example.**  `P`: arrows `α:p→q`, `β:q→p`, loop `γ`
at `q`; relations `βα∼γ^2`, `αβ∼0`, socle ray `μ=αγβ`.  The nonstandard
algebra is the deformation `m(α,β)=μ`.  A ray-preserving 1-cochain is
`φ(α)=aαγ`, `φ(β)=bγβ`, `φ(γ)=cγ^2+c'γ^3`, `φ(γ^2)=eγ^3`.  The conditions
`δφ=m` are `a+b=1` (at `(α,β)`), `a+b-e=0` (at `(β,α)`), `e=2c` (at
`(γ,γ)`), the rest vanishing automatically.  Solvable iff `2` is
invertible.  The characteristic-two obstruction is the derivative `2γ` of
`γ↦γ^2`.

## Canonical implications

The campaign target is now Theorem H.  The ledger records the reformulation
as the organizing mechanism.
