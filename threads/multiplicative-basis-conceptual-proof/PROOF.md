# Proof document: the multiplicative-basis theorem away from two

Started: 2026-08-30 by Claude.  Status of every claim: `unverified` until the
second independent audit.  Imports from the parent manuscript
(`paper/multiplicative-bases-away-from-two/body.tex`, frozen 69-page
version) are marked **Import** with the parent's label and the hypotheses
under which it is applied.  New arguments are written in full.

## 0. Conventions and hypotheses

- `k` algebraically closed, `2∈k^×`.  `A` basic, finite-dimensional,
  representation-finite, connected.  Composition left to right, right
  modules, `A(x,y)=e_xAe_y`, `R_x=A(x,x)`.  `P=ray(A)` with the BGRS ray
  product (parent Section 2).  Rays are unit orbits; the product of rays
  is a ray or `0`; cancellation (parent Lemma ray-cancellation): if
  `rs=rs'≠0` then `s=s'`, and dually.
- **Corners.**  `R_x≅k[t]/(t^{n_x})` (parent Lemma finite-corners(3)), so
  the endomorphism rays at `x` are `1, r_x, r_x^2, …`, `r_x` the corner
  parameter ray.
- **Mild.**  `P` is mild: `k(P/I)` is representation-finite for every
  nonzero proper ray ideal `I` (parent Definition mild).  Section 1.2
  below shows that in an induction on `dim A` this holds for the ray
  category of a minimal counterexample.
- **Degree.**  `deg` is the categorical radical degree of Section 1.3:
  a function on nonzero rays with values in `Z_{>0}` on nonidentity rays,
  `deg(rs)=deg r+deg s` whenever `rs≠0`, and strictly increasing down
  each chain of endpoint layers.  Consequently `deg r_x^j=j·d_x` with
  `d_x=deg r_x`, and for each `i>0` there is at most one endomorphism ray
  of degree `i` at `x`, written `g_x` when it exists (`g_x=r_x^{i/d_x}`).
  The degree `i` is fixed throughout Sections 2–6; `g_x` always means the
  degree-`i` loop.
- **Deepening.**  For a nonzero ray `q:x→y`, the rays of `A(x,y)` below
  `q` are `sq` and `qt` for endomorphism rays `s,t` (chain of endpoint
  subbimodules, parent Prop. 2-1).  The ray of degree `deg q+i` below
  `q`, if it exists, is `q⟨i⟩∈{g_xq, qg_y}`; when both products are
  nonzero they coincide, by uniqueness of the degree.  If no such ray
  exists put `q⟨i⟩=0`.
- **Paths.**  A path is a sequence of ordinary arrows; its ray is the ray
  product; a path is stable if its ray is nonzero.  Subpaths of stable
  paths are stable.  Contours, elementary interlacing, essential
  contours: parent Definition contour.

## 1. The graded reduction

### 1.1 Grading lemma

**Proposition 1.1.**  Let `B` be a finite-dimensional algebra with a
grading `B=⊕_{n≥0}B_n`, `B_0=⊕_x k e_x`.  Then every `U(f)=R_xfR_y` and
`R(f)` is a graded subspace, every ray contains a homogeneous element, and
for homogeneous arrow representatives a path evaluates to zero exactly when
its ray product is zero, and the values of the two sides of a contour are
proportional.

*Proof.*  For `λ∈k^×` let `g_λ` be the automorphism `a↦λ^na` on `B_n`; it
fixes the `e_x`, so `g_λ(U(f))` is an `R_x`–`R_y`-subbimodule of the same
dimension as `U(f)`, hence equal to it, since the subbimodules of `B(x,y)`
form a chain with at most one member per dimension.  A subspace stable
under all `g_λ` (`k` infinite) is the sum of its homogeneous parts.  So
`U(f)` and `R(f)` are graded and some homogeneous element of `U(f)` lies
outside `R(f)`, i.e. in the ray of `f`.  Choose homogeneous arrow
representatives.  For a path `p` with nonzero ray `r`, `ev(p)` is
homogeneous of degree `deg p` and lies in `U(b_r)\setminus R(b_r)` only if
nonzero; `R(b_r)` is spanned by `ub_r`, `b_rv` with `u,v` homogeneous of
positive degree, so it has no component in the degree of `b_r`, while
`U(b_r)=kb_r⊕R(b_r)`; hence `ev(p)∈k^×b_r`.  For a path `p=p_1p_2` with
rays `r,s`, `rs=0`, the value lies in `D=R_xb_r(rad R_y)b_sR_z`, graded and
spanned in degrees `≥deg r+deg s+1`, while `ev(p)` has degree
`deg r+deg s`; so `ev(p)=0`.  ∎

### 1.2 Ray ideals lift

**Proposition 1.2.**  For every ray ideal `I` of `P` the span `J_I` of the
rays in `I` (any representatives) is a two-sided ideal of `A`, and
`ray(A/J_I)≅P/I` (Rees quotient).

*Proof.*  In `A(x,y)` the rays in `I` form a final segment of the chain, so
`J_I∩A(x,y)=U(b_q)` for the top ray `q` of `I` there; this is independent
of representatives.  It remains to show `b_sJ_I⊆J_I` for a ray `s:w→x` and
`q∈I`.  Induct on the position of `s` in the chain of `A(w,x)` from the
bottom.  `b_s(rad R_x)⊆R(b_s)`, the span of rays `s'<s`, so by induction
`b_s(rad R_x)b_q⊆J_I`.  If `sq≠0` then `b_sb_q` lies in the ray `sq∈I`.
If `sq=0` then `b_sb_q∈D(b_s,b_q)=R_w[b_s(rad R_x)b_q]R_y⊆J_I`.  The base
case is the socle ray of `A(w,x)`, where `b_s(rad R_x)=0`.  The right-hand
version is dual.  Units of `R_x` map onto units of `R_x/J_I(x,x)`, so the
rays of `A/J_I` are the images of the rays not in `I`, with the Rees
product, because `D(f,g)+U_I(x,z)⊆R(fg)` whenever `[fg]∉I`.  ∎

**Corollary 1.2′ (mildness).**  Let `A` be a counterexample to the theorem
of least dimension.  For every nonzero proper ray ideal `I`, `A/J_I` is
representation-finite of smaller dimension, hence standard by minimality,
so `k(P/I)≅A/J_I` is representation-finite.  Thus `P` is mild.

### 1.3 Additivity of the categorical radical degree

**Import (parent Section 11, Prop. additivity; extended in the audited
note `2026-08-30-110411-additivity-for-arbitrary-algebras.md`).**  Let
`J` be the categorical radical of `ind(mod A)` and, for a ray `r:x→y`,
`deg r=max{n : b_r∈J^n(P_y,P_x)}` (independent of the representative).
Then `deg` is positive on nonidentity rays, additive on nonzero ray
products, strictly increasing down endpoint chains, and
`b_rb_s−c_{r,s}b_{rs}∈J^{deg r+deg s+1}` with `c_{r,s}∈k^×` when `rs≠0`,
`b_rb_s∈J^{deg r+deg s+1}` when `rs=0`.  Hypotheses used: `A`
representation-finite (finite Auslander–Reiten quiver, Iyama's
tau-category comparison `gr_J(ind A)≃k(Γ_A)`).  No multiplicative basis or
zero-detecting presentation is assumed.

### 1.4 The associated graded algebra

Put `J^n(A)=span{b_r : deg r≥n}` (well defined by 1.3).  This is an
algebra filtration with `G:=gr_J(A)` having basis `[b_r]` and product
`[b_r][b_s]=c_{r,s}[b_{rs}]` (`c_{r,s}∈k^×` iff `rs≠0`).  So `G` is a
positively graded algebra with `ray(G)=P`, and by Prop. 1.1 its homogeneous
presentation is zero-detecting with proportional contour values.

**Import (parent Thm 8.5, degree-zero exactness).**  For mild `P` and any
scalar contour function there are scalars `λ_α∈k^×` on the arrows making
all contour values equal.  Applied to `G`: after rescaling the `b_r`,
`c≡1`, i.e. `gr_J(A)≅kP`.  Hypotheses used: `P` mild (Cor. 1.2′); the
statement is about `P` and scalars only.

### 1.5 Filtered deformation and Theorem H

After 1.4, `A` has a basis `b_r` with `b_rb_s=b_{rs}+m(r,s)`, where
`m(r,s)∈J^{deg r+deg s+1}` is a combination of rays strictly below `rs`
(or, when `rs=0`, of rays in `R_xb_r(rad R_y)b_sR_z`).  Write
`m=m_1+m_2+…` by degree offset: `m_i(r,s)` is the component on rays of
degree `deg r+deg s+i`.  Associativity in the lowest nonzero offset `i`
says that `m_i` is a Hochschild 2-cocycle of `kP` with values in the
bimodule `kP` shifted by `i`, and it is *ray-preserving*: `m_i(r,s)` is a
multiple of `b_{(rs)⟨i⟩}` when `rs≠0`, and a combination of the rays
`r g_y s` (`y` the middle object) of degree `deg r+deg s+i` when `rs=0`.

**Theorem H.**  Let `A` be as in Section 0, `P=ray(A)` mild, `deg` the
categorical radical degree, `i>0`.  Every ray-preserving 2-cocycle `m` of
offset `i` is the coboundary of a ray-preserving 1-cochain: there are
scalars `φ_q` (for rays `q` with `q⟨i⟩≠0`) such that replacing
`b_q` by `b_q+φ_qb_{q⟨i⟩}` gives a basis whose product has no offset-`i`
correction.

**Reduction of the main theorem to Theorem H.**  Induct on the lowest
offset `i` of `m` (finite, since the degrees are bounded).  Theorem H
removes `m_i`; the new corrections have offsets `>i`, still ray-preserving
by the same associativity argument.  When no correction remains,
`b_rb_s=b_{rs}`: the `b_r` form a normed multiplicative basis with
`kP≅A`; and since `b_r∈J^{deg r}\setminus J^{deg r+1}` and the radical
powers of `A` are spanned by rays of bounded radical length, the basis
meets every radical power in a basis (parent Section 10, unchanged).

(The scope statement asked for by the audit: Theorem H is stated for
`P=ray(A)` with the categorical radical degree of `A`; the proof below uses
only: `P` mild, corners uniserial, the degree axioms of Section 0, and
the representation-finiteness of `A` and of its corners.)

## 2. The linear system of offset `i`

### 2.1 Arrow unknowns and live positions

Fix `i>0` and a ray-preserving cocycle `m` of offset `i`.  For an arrow
`α` with `α⟨i⟩≠0` introduce an unknown `c_α∈k`; arrows with `α⟨i⟩=0` get
no unknown (their coefficient is forced to be irrelevant, see 2.2).  For a
path `p=α_1⋯α_n` and a position `j`, the *insertion at position `j`* is
the path with `α_j` replaced by `α_j⟨i⟩`; position `j` is *live* if that
insertion has nonzero ray.  For a stable path the insertion, when
nonzero, has degree `deg p+i`, lies below `[p]`, hence equals `[p]⟨i⟩`.
For a path with zero ray the insertion, when nonzero, is a ray
`r_jg_{y_j}s_j` (`r_j,s_j` the prefix and suffix at some cut `y_j`), and
its ray is independent of the live position (Lemma 2.3).  Put
`D(p)=Σ_{j live}c_{α_j}`.

The *cut* of `p` at its `j`-th internal object `y_j` is live if
`r_jg_{y_j}s_j≠0`.  Position `j` is live iff the cut before `α_j` is live
and `α_j⟨i⟩=g α_j` (source deepening), or the cut after `α_j` is live and
`α_j⟨i⟩=α_j g` (target deepening); for the first and last position the
end cuts are the end objects, live iff `g_x[p]≠0`, resp. `[p]g_y≠0`.

**Types.**  Relative to the fixed `i`, an arrow `α:x→y` is of type `B` if
`g_xα=αg_y≠0`, of type `L` if `g_xα≠0=αg_y`, of type `F` if
`g_xα=0≠αg_y`; otherwise `α⟨i⟩=0`.  The types are exclusive.  Arrows of
types `L`, `F` are called potentials.

### 2.2 The total correction `M(p)` and the equations

Work in the first-order deformation `A_ε=kP[ε]/(ε^2)` with product
`b_r*b_s=b_{rs}+εm(r,s)`; associativity of `*` is the cocycle identity.
For a path `p` let `Π(p)` be the `*`-product of the `b_α` along `p`
(bracket-independent).  For a stable path, `Π(p)=b_{[p]}+εM(p)b_{[p]⟨i⟩}`
defines `M(p)`; the recursion `M(pα)=M(p)+μ([p],[α])`, with `μ(r,s)` the
coefficient of `m(r,s)` on `b_{(rs)⟨i⟩}`, computes it, and
`M(pq)=M(p)+M(q)+μ([p],[q])` for any split.  For a path `p` with zero
ray, `Π(p)` has no `ε^0` term and its `ε^1` term lies in the span `V(p)`
of the insertion rays `r_jg_{y_j}s_j` over the live cuts `j` of `p` (the
offset-`i` parts of the spaces `D_{r_j,s_j}` of Section 1.5, in which the
ray-preserving cocycle takes its values); write `Π(p)=εN(p)` with
`N(p)∈V(p)`.  No uniqueness of the insertion ray is assumed here; the
scalar form of the zero-path equations is obtained in Corollary 3.3′,
after the reduction to minimal zero paths.

**Lemma 2.2 (arrow form of Theorem H).**  Theorem H holds for `m` iff the
following system in the unknowns `c_α` is solvable:

- (Z) for every path `p` with zero ray having a live position, the
  vector equation `Σ_{j live}c_{α_j}b_{ins_j(p)}=−N(p)` in `V(p)`, where
  `ins_j(p)` is the insertion ray at position `j`;
- (C) for every contour `(v,w)` with `[v]⟨i⟩≠0`, `D(v)−D(w)=M(w)−M(v)`.

*Proof.*  Given a solution, put `b'_α=b_α+c_αb_{α⟨i⟩}` and, for a ray `q`
with a path `p`, `b'_q:=` the product of the `b'_α` along `p` computed in
`A` modulo `J^{deg q+i+1}`.  By induction on the length, this product is
`b_q+(M(p)+D(p))b_{q⟨i⟩}` modulo higher offsets: multiplying by `b'_α`
contributes `m` through `μ`, and `c_α` when the last position is live.
(C) says the result is independent of `p`; put `φ_q=M(p)+D(p)`.  (Z)
says that the product along a zero path vanishes modulo offset `>i`: its
`ε`-term is `N(p)+Σ_{j live}c_{α_j}b_{ins_j(p)}`.
Hence the new basis `b'_q=b_q+φ_qb_{q⟨i⟩}` is multiplicative to offset
`i`, i.e. `m_i=δφ`.  Conversely, if `m_i=δφ` with `φ` ray-preserving, the
scalars `c_α:=φ_α` satisfy (Z) and (C) by the same expansion.  ∎

**Lemma 2.2′ (reductions).**  (a) (C) for all contours follows from (C)
for essential contours: for an elementary interlacing `aub↔avb` the
positions inside `a` and `b` are live in both sides simultaneously (their
insertions differ by the equipollent replacement, which preserves
nonvanishing), and `M(aub)−M(avb)=M(u)−M(v)` by the cocycle identity, so
the equations differ by the equation of `(u,v)`, of smaller total
length; induct as in parent Lemma interlacing-reduction.  (b) (Z) for all
zero paths follows from (Z) for the *minimal* zero paths (every proper
subpath stable) with a live cut.  Let `p=p_1p_0p_2` with `p_0` a minimal
zero subpath.  Then `Π(p)=Π(p_1)*Π(p_0)*Π(p_2)`, and since `Π(p_0)` has
no `ε^0` term, `Π(p)=ε·b_{[p_1]}N(p_0)b_{[p_2]}` modulo `ε^2`; likewise
every insertion of `p` at a position inside `p_0` is `[p_1]·ins(p_0)·[p_2]`,
and every insertion at a position outside `p_0` contains the zero path
`p_0` and vanishes.  So the `ε`-term of the product of the `b'_α` along
`p` is `b_{[p_1]}·(ε`-term along `p_0)·b_{[p_2]}`, which vanishes when
(Z) holds for `p_0`; and if `p_0` has no live cut, `p` has no live
position.  ∎

### 2.3 Cut independence and bridge identities

**Lemma 2.3.**  Let `p` be a stable path with two live cuts at
consecutive internal objects `y_j,y_{j+1}`, separated by the arrow
`α=α_{j+1}:y_j→y_{j+1}`.  Then `g_{y_j}α=αg_{y_{j+1}}≠0`, so `α` is of
type `B`.  All live-cut insertions of a stable path equal `[p]⟨i⟩`.

*Proof.*  For stable `p`, `r_jg_{y_j}αs_{j+1}` and `r_jαg_{y_{j+1}}s_{j+1}`
are nonzero of the same degree in the chain below `[p]`, hence equal;
cancel `r_j` and `s_{j+1}`.  (Zero paths need no such statement: by
Corollary 3.3′ a minimal zero path with a live cut has length two and a
single cut.)  ∎

### 2.4 Trivial syzygies and what must be proved

The system (Z)+(C) is `Φc=b` with `Φ` an integer matrix (entries `0,±1`,
and `2` for the loop of a fold, see 4.2).  It is solvable iff `b` is
orthogonal to every syzygy `λ` (`λΦ=0`).  The right-hand side `b` is
built from a cocycle, so it is orthogonal to the *trivial* syzygies: those
produced by Lemma 2.2′ (interlacing and sub-path relations) and by the
cocycle identities.  Theorem H therefore follows from: **every syzygy is
trivial**, and it suffices to exhibit a subsystem `S` of (Z)+(C) such that
(i) `S` is triangular (solvable by successive elimination), and (ii) every
equation not in `S` is a consequence of equations in `S` and of the
cocycle identities.  Sections 4–6 do this.  A syzygy with support `T` has
every unknown occurring in `T` occurring at least twice in `T`
(saturation), since no single entry `±1,2` cancels when `2∈k^×`.

## 3. Local facts: imports, hypotheses, and cheap obstructions

Throughout, `A` is the algebra of Section 0 (representation-finite, `P`
mild) and every "source configuration" argument is a transfer along a
natural Hom retraction into `A`, a corner of `A`, or `k(P/I)` for a proper
ray ideal `I` (representation-finite by mildness).  The audit asked for
the exact hypotheses under which the parent's local results are applied
(gap 4).  The rule is: **every retained parent result is applied to the
given algebra `A` and its ray category `P`, never to `kP`**; the parent's
zero-detecting presentation (Thm 4.5) is not assumed anywhere.  The
citation lists of the retained proofs (body.tex lines 1236–1495,
2121–2490, 2611–3128, 3254–3290, 3452–3990, 4100–4240) contain no
reference to Thm 4.5, Prop. 4.4 or Section 4.3; the single textual use of
zero detection is treated in 3.5.

### 3.1 Transfer of representation-infinite sources

**Import (parent Lemmas 3.2, 3.3, Cor. configuration-transfer).**  Let
`S` be a finite `k`-category with chosen bases, `End_S(u)=k`, Hom-spaces
of dimension `≤1`, products of basis morphisms zero or basis morphisms;
`F:S→C` a functor into `A` or one of its corners or quotients, injective
on each nonzero Hom-space, sending basis morphisms to rays.  If every bad
triple satisfies the coefficient condition (3-1), the Hom maps of `F` have
a natural retraction, and if `S` is representation-infinite so is `C`.
Hypotheses used: none beyond finite dimension and the chain structure of
`C`'s Hom-spaces.

**Import (parent Lemma 3.4, tree criterion).**  If `S=kQ/I` with `Q` a
tree and `I` generated by paths, `F` sends nonzero paths to nonzero rays
and no arrow to an identity, and the following hold, then coefficient
projection is natural: (3) for distinct arrows `a,b` with the same source
and every nonzero path `ν` starting with `b` with no nonzero right
extension, `F(ν)≠F(a)h` for all `h`; (4) dually.

**Lemma 3.1′ (Schurian tree criterion).**  Let `S=kQ/I` where `I` is
generated by paths and by differences of parallel paths, such that every
Hom-space of `S` has dimension `≤1` and every nonzero product of nonzero
paths is nonzero (so the nonzero paths, up to `I`, form a basis closed
under products).  Let `F` be as above.  Suppose:

- (3′) for distinct arrows `a,b` with the same source and every nonzero
  path `ν` which has a representative starting with `b` and no
  representative starting with `a`, there is no `h` with `F(ν)=F(a)h`;
- (4′) dually for common targets.

Then coefficient projection is natural, and the conclusion of the
transfer corollary holds.

*Proof.*  Suppose a bad triple `(p,θ,q)` with `F(p)θF(q)=F(ν)≠0` exists;
choose one with `|p|+|q|` least, lengths of shortest representatives.
By the definition of a bad triple, `p` and `q` are not both identities;
say `p` is not an identity, `p=ap'`.  If `ν` has a representative `aν'`,
cancellation of the ray `F(a)` gives `F(p')θF(q)=F(ν')`.  If `(p',θ,q)`
were bad it would contradict minimality; so `θ=F(b_{uv})` and
`p'b_{uv}q=ν'` in `S`, whence `pb_{uv}q=aν'=ν` (`S` is Schurian, so a
nonzero path is its class), and `(p,θ,q)` was not bad.  If no
representative of `ν` starts with `a`, then some representative starts
with an arrow `b≠a`, and `F(ν)=F(a)(F(p')θF(q))` contradicts (3′).  The
case `q` nonidentity is dual with (4′).  Lemma 3.3 applies.  ∎

**Remark 3.1″ (the template rule).**  For a tree source, (3′) is the
parent's (3) restricted to maximal paths, because a factorization of `ν`
through `F(a)` extends to any right extension.  For a Schurian source
with commutative squares, (3′) must in addition be checked for the
non-maximal paths `ν` some extension of which acquires a representative
starting with `a` (the prefixes of the two sides of a square).  Hence the
complete list of factorization alternatives of a source is obtained by
hand: one alternative for each ordered pair of distinct arrows `(a,b)` at
a vertex and each such path `ν` starting with `b` (dually for targets).
For the eight-object source 27 this rule gives exactly ten alternatives
(`a=gh`, `g=ah`, `gmg=ae`, `mg=dh`, `d=mh`, `a=hλ`, `q=ha`, `d=hb`,
`b=hd`, `qb=ed`), the parent's list; for the H-shaped trees of 6.2 and
6.4 it gives the parent's lists of four or five.

**Import (parent Prop. source-configurations-infinite).**  Each catalogue
source is representation-infinite: hereditary tree sources by a
displayed positive vector of Tits value zero (parent Lemma 3.1); sources
4, 27, 28 by the displayed orbit-dimension count (representation variety
of dimension at least the group dimension, every orbit of smaller
dimension).  Hypotheses: none.

**Import (parent Lemma proper-factor-survival).**  If `ω=aρb≠0` with a
nonidentity context, `ρ∉⟨ω⟩`, so proper factors of `ω` survive in
`P/⟨ω⟩` with the same equalities and factorizations.

### 3.2 Corners, controls, valuation

**Import (parent Lemma finite-corners).**  Corners `eAe` of `A` are
representation-finite; `R_x≅k[t]/(t^n)`.

**Import (parent Lemma endpoint-valuation, Definition
endpoint-layer-index).**  For a full generator `G` of `A(x,y)` the
effective endpoint algebra is `k[z]/(z^L)`, the rays of `A(x,y)` are the
layers `z^jG`, and if `ur=r\bar t≠0` for a nonidentity source
endomorphism ray `u` and the first target parameter `\bar t` of a
target-controlled ray `r`, then `u` is the first source parameter and `r`
is bitransit.  Consequence used repeatedly: if both deepenings `g_xα`,
`αg_y` of an arrow are nonzero, they are equal (same degree, same chain).

**Import (parent Lemma 4.2).**  If only the target controls `f:b→c` and
only the source controls `g:c→a`, then `fR_cg` lies in the endpoint socle
of `A(b,a)` and has dimension `≤1`; `ft^2=0` or `t^2g=0`.  Applied to
elements of `A`.

### 3.3 Critical pairs

**Lemma 3.3 (live cuts are singular).**  Let `p` be a path with zero ray
and a live cut at `y_j`.  Then `p` is a singular path of `A` in the
parent's sense (nonzero value for some arrow representatives in their
rays).

*Proof.*  Replace the representative `b_{α_j}` by `b_{α_j}(1+b_{g_{y_j}})`
(a unit of `R_{y_j}` keeps it in the ray).  The value of `p` becomes
`ev(p)+ev(r_jg_{y_j}s_j)`; the second term is nonzero, being a
representative of a nonzero ray.  If `ev(p)=0` we are done; otherwise
`p` was singular already.  ∎

**Import (parent Prop. 4.3 and Prop. 4.4, applied to `A`).**  Every
critical singular path of `A` has length two, and distinct singular
paths of length two share no arrow.  Hypotheses: `A`
representation-finite, `P` mild (used through the transfer of sources 3
and 4 into `A`); arbitrary arrow representatives.

**Corollary 3.3′.**  Every minimal zero path with a live cut has length
two: it is a *critical pair* `(α,β)` with `αβ=0`, `αg_yβ≠0`, so `α` is of
type `F` at `y` and `β` of type `L` (if `α` were of type `B`,
`αg_yβ=g_xαβ=0`).  Here `V(αβ)=k·b_{αg_yβ}` is one-dimensional (a single cut), and
writing `N(αβ)=M(αβ)b_{αg_yβ}` — `M(αβ)` is the coefficient of `m(α,β)`
on that ray — the vector equation (Z) is the scalar equation
`c_α+c_β=−M(αβ)`.  Distinct
critical pairs share no arrow (matching).  Arrows of type `B` occur in no
critical pair.

### 3.4 The endpoint factor and the three forms

**Import (parent Lemma 6.1).**  Let `ω=γα=δβ:x→y` be the nondeep common
ray of an essential contour with distinct terminal arrows `α,β`; suppose
the target controls `ω`, `ρ` the first target parameter, `μ=ωρ≠0`.  Then
(1) `ρ` factors through `α` or through `β`, or (2) `ω` is bitransit and
the first source parameter `σ` satisfies `σ=γu` or `σ=δv` for nonidentity
rays `u,v`.  Dually at the source.  Hypotheses: `P` mild, `A`
representation-finite (transfer of sources 5–12 into `k(P/⟨μ⟩)`); the
proof cites only Lemma endpoint-valuation, Prop. 5.2, Lemma
repeated-vertex, proper-factor-survival and the transfer lemmas.

**Import (parent Prop. 6.2, Steps 1–7).**  Every essential contour with
nondeep ray is, up to reversal and interlacing, a fold `r^2∼u` (`r` the
unique ordinary loop at the base, `u` a simple cycle all of whose proper
segments are full, no other cycle vertex carrying a nonidentity
endomorphism ray, no arrow joining nonadjacent cycle vertices), a bridge
`σg∼gρ` (`g` an ordinary arrow, `P(y,x)=0`), or a diamond: two simple
paths with common full ray, all proper segments full, no common internal
object.  Moreover (6-10): for a fold, `δβ=0`, `r^3≠0`, `r^4=0`.
Hypotheses: as for Lemma 6.1, plus Lemma finite-corners(2) in Step 4.
The only textual use of the zero-detecting presentation (line 2783,
"`u^2=0`") is replaced by: `u^2=βhδβhδ` contains the zero subpath `δβ`,
so `u^2=0` in `P`, hence `r^4=(r^2)^2=u^2=0`.

**Import (parent Prop. 6.3(2)).**  The endpoint parameters of an
essential bridge are ordinary loops.  Hypotheses: Prop. 6.2(2), transfer
of source 22 into `k(P/⟨c⟩)`.

**Import (parent Prop. 6.4, Steps 1–6, and Prop. 7.1(2)).**  For a
diamond `ab∼gd` (segments `a,b,g,d` relative arrows on `{t,y,z,x}`) with
nondeep common ray `G`: `G` is bitransit; after naming the sides so that
the target parameter `ρ` factors through the `b`-side, there are relative
arrows `κ:y→t`, `λ:x→y` with `bλ=κa`, `ρ=λb`, `σ=aκ`, `λκ=0`; and each
side has exactly one internal object, so `a,b,g,d` are ordinary arrows
(Prop. 7.1(2)).  Hypotheses: `P` mild, `A` representation-finite,
Lemma 4.2, Prop. 5.2 (crowns C06–C09), transfer of sources 24–29.  The
naturality of coefficient projection for source 27 is by Lemma 3.1′: its
ten alternatives are listed in Remark 3.1″ and refuted in the parent's
text (Steps 3–4).  For source 28 (Schurian, one commutative square) Lemma
3.1′ applies in principle, and source 29 is a tree, but the parent
records only the counts of coefficient equations (120, 128 with the
reverse arrow, and 73) and displays neither the alternatives nor their
refutations; the template lists by the rule of Remark 3.1″ and their
refutations for sources 28 and 29 are not written anywhere yet.  This is
part of the retained-certificate dependence of Section 7.3.  Props.
7.1(1), (2) and (3) are all used: (1) in 4.2.3, (2) here, (3) in 5.3.

**Import (parent Prop. 5.2).**  A finite mild ray category has no
infinite extendable zigzag (no extendable crown).

### 3.5 Cheap obstructions

**Lemma 3.5.1 (separated graphs).**  Let `C` be a corner of `A` on a set
`S` of objects, and `Γ` the separated graph of `C/(rad C)^2`: vertices
`s^+,s^-` (`s∈S`), one edge `s^+—s'^-` per relative arrow `s→s'` of `C`.
Every ordinary arrow of `P` between objects of `S` is a relative arrow of
`C`, and a loop arrow at `s` gives the edge `s^+—s^-`.  If `Γ` contains a
Euclidean graph (`Ã_n`: a cycle; `D̃_4`: a vertex of degree four; `D̃_5`:
two adjacent vertices of degree three; `D̃_n`, `n≥6`: two vertices of
degree three joined by a path, each with two further neighbours; `Ẽ_6`: a
vertex with three legs of length two; `Ẽ_7`, `Ẽ_8` likewise) as a
subgraph, then `A` is representation-infinite.

*Proof.*  `C/(rad C)^2` is a quotient of a corner of `A`, hence
representation-finite (Lemma finite-corners(2)); its separated quiver has
underlying graph `Γ`, and a radical-square-zero algebra is
representation-finite iff every component of its separated quiver is
Dynkin (ASS, Chapter VII, Thm 5.10(a), together with the parent's module
construction after Definition separated-graph).  A graph containing a
Euclidean subgraph is not Dynkin.  ∎

**Lemma 3.5.2 (star lemma).**  Let `y` be an object with two distinct
in-arrows `α:s→y`, `α':s'→y` and two distinct out-arrows `β:y→u`,
`β':y→u'` such that the four rays `αβ,αβ',α'β,α'β'` are nonzero.  Then
`A` is representation-infinite.

*Proof.*  Take the hereditary source `S` on the star quiver with centre
`y_0`, leaves `s_0,s'_0,u_0,u'_0`, arrows `s_0→y_0←s'_0`, `y_0→u_0`,
`y_0→u'_0`, and the realization `F` sending the arrows to `α,α',β,β'`.
Every nonzero source path (the four arrows and the four composites) has
nonzero image, no arrow maps to an identity.  Lemma 3.4's templates are:
at `y_0`, `(α,α')`: `α'=hα`; `(α',α)`: `α=hα'`; `(β,β')`: `β'=βh`;
`(β',β)`: `β=β'h`.  Each expresses an ordinary arrow as a product with a
nonidentity ray, impossible (an ordinary arrow is a relatively irreducible
ray).  `S` is the path algebra of `D̃_4` (Tits vector `(2,1,1,1,1)`,
parent source 13), representation-infinite.  The transfer corollary makes
`A` representation-infinite.  Coincidences among the ambient objects
`s,s',u,u',y` are allowed: the source objects are distinct, their images
need not be.  ∎

**Lemma 3.5.3 (H-tree lemma).**  Let `a:t→y` be an arrow, let `t` have
two further out-arrows `g≠g'`, both different from `a`, and let `y` have
two further in-arrows `e≠e'`, both different from `a`.  No condition on
composites is needed.  Then `A` is representation-infinite.

*Proof.*  In the corner on `{t,y,s(e),s(e'),t(g),t(g')}` the separated
graph contains `t^+` adjacent to `y^-` (edge `a`), `t^+` adjacent to
`t(g)^-`, `t(g')^-`, and `y^-` adjacent to `s(e)^+`, `s(e')^+`.  The four
outer vertices are distinct (`t(g)≠t(g')` or the arrows would be parallel;
signs separate `t(·)^-` from `s(·)^+`).  This is `D̃_5`; apply Lemma
3.5.1.  ∎

**Lemma 3.5.4 (relative version of the star lemma).**  Lemma 3.5.2 holds
with `α,α',β,β'` relative arrows of a corner `C` of `A` on a set `S∋y`,
provided the four composites are nonzero, and the templates are then
refuted by relative irreducibility in `C` (a relative arrow of `C` is not
a product of two nonidentity rays between objects of `S`) — but not by
irreducibility in `P`.  This weaker form is what is available before the
sides of a diamond are known to be ordinary arrows; Section 5.3 therefore
uses Prop. 7.1(2) first and Lemma 3.5.2 afterwards.

## 4. Classification of the valued equations

Fix `i>0`.  An equation of (Z)+(C) is *valued* if it has at least one
live position; only valued equations constrain the unknowns.

### 4.1 Zero paths

By Lemma 2.2′(b) and Corollary 3.3′, the valued zero-path equations are
the critical pairs `(α,β)`: `α:x→y` of type `F`, `β:y→u` of type `L`,
`αβ=0`, `αg_yβ≠0`, with equation

- (Z) `c_α+c_β=−M(αβ)`.

Distinct critical pairs share no arrow (Prop. 4.4 applied to `A`; both
arrows of a critical pair are singular by Lemma 3.3).  No arrow of type
`B` and no loop arrow occurs in a critical pair (Corollary 3.3′; for a
loop arrow `σ` at `x` with `σ^{m+1}=g_xσ`: `σ` is not of type `F`, and if
of type `L` then `ασ=0` gives `αg_xσ=ασ^{m+1}=0`).

### 4.2 Contours

By Lemma 2.2′(a) it suffices to treat essential contours `(v,w)` with
`q=[v]`, `q⟨i⟩≠0`.  Then `q` is nondeep, and Prop. 6.2 applies: up to
reversal and interlacing `(v,w)` is a fold, a bridge, or a diamond.  If
`(v,w)` is interlaced with a form `(v',w')` (`v∼v'`, `w∼w'` by
elementary interlacings), its equation differs from the form's equation
by equations of contours of smaller total length (Lemma 2.2′(a)), so it
is a consequence of the form's equation and of smaller ones; we therefore
put into the basis `S` only the forms themselves.

**4.2.1 Folds.**  A fold at `x` is `(r^2,u)`, `r` the unique ordinary loop
at `x` (Prop. 6.2(1)), `u=α_1⋯α_n` a simple cycle with first arrow
`α_1=β:x→p_1` and last arrow `α_n=δ:p_{n−1}→x` (`n≥2`), `r^3≠0`, `r^4=0`,
`δβ=0` (6-10).  No cycle vertex `p_j` carries an ordinary loop
(Prop. 6.2(1), whose proof excludes a loop *arrow* at `p_j`); a vertex
`p_j` may carry a composite corner parameter and hence a degree-`i`
loop `g_{p_j}`.  The fold is valued at offset `i` iff `g_xr^2≠0`, i.e.
`i=d_x` and `g_x=r`.  Live cuts of `u`: the two end cuts at `x`
(insertions `ru=ur=r^3`), and those internal objects `p_j` for which
`(α_1⋯α_j)g_{p_j}(α_{j+1}⋯α_n)≠0` (the insertion is then `r^3`).  Live
positions of `u`: the arrows adjacent to a live cut with the matching
control (2.1).  By Lemma 2.3 an arrow between two live cuts is of type
`B` (for `β` with `p_1` live: `rβ=βg_{p_1}`); an arrow with exactly one
live adjacent cut is a potential, since if both its deepenings were
nonzero they would coincide (3.2) and the other adjacent cut would be
live too.  Both positions `r` are live (`r⟨i⟩=r^2`, insertion `r^3`).
Put `D(u)=Σ_{α_j live}c_{α_j}`.  The equation is

- (F) `2c_r−D(u)=M(u)−M(r^2)`.

The unknowns of `D(u)` are potentials (in particular `β` when `p_1` is
dead, `δ` when `p_{n−1}` is dead) and arrows of type `B` joining `x` or
cycle vertices with composite loops; only `c_r` will be solved from (F).

Two folds at the same base with second sides `u,u'` in different
interlacing classes have distinct first arrows and distinct last arrows
(a common first arrow `β` cancels: `hδ∼h'δ'` interlaces `u,u'` with
context `β`), and are excluded: in the corner on `{x,p_1,p_1',p_k,p_k'}`
the separated graph has `x^+` adjacent to `x^-` (edge `r`), `p_1^-`,
`p_1'^-`, and `x^-` adjacent to `p_k^+`, `p_k'^+`; the outer vertices are
distinct (`p_1≠p_1'` since `β≠β'` are not parallel, and signs separate
the rest); this is `D̃_5`, Lemma 3.5.1.  So `S` contains at most one fold
equation per base.

**4.2.2 Bridges.**  A bridge is `(σg,gρ)` with `g:x→y` an ordinary
arrow, `σ,ρ` ordinary loops at `x,y` (Prop. 6.2(2), Prop. 6.3(2)),
`σg=gρ≠0`, `deg σ=deg ρ=:d`.  Valued at offset `i=md` iff
`σ^{m+1}g≠0`.  Live positions: `σ` (insertion `σ^{m+1}g`), `ρ`, and `g` on
both sides (`g` is of type `B`: `σ^mg=gρ^m≠0`).  Equation:

- (B) `c_σ−c_ρ=M(gρ)−M(σg)`.

The *bridge graph* has the arrow-loop objects as vertices and one edge
per bridge arrow.

**4.2.3 Diamonds.**  A diamond is `(ab,gd)` with `a:t→y`, `b:y→x`,
`g:t→z`, `d:z→x` ordinary arrows (Prop. 7.1(2)), `G=ab=gd` full and
bitransit, with reverse arrows `κ:y→t`, `λ:x→y`, `q:=bλ=κa`, `ρ=λb`,
`σ=aκ` the first parameters at `y,x,t`, `λκ=0`, and no further relative
arrow on `{t,y,z,x}` (Prop. 6.4, 7.1(1)).  Put `d_0=deg σ=deg ρ=deg q`.
Valued at offset `i=md_0` iff `σ^mG=Gρ^m≠0` (endpoint valuation).  Live
cuts: `t`, `x` (bitransit) and `y` (`aq^mb=Gρ^m`); the cut at `z` is
dead, since `z` carries no nonidentity endomorphism ray (a loop at `z`
would be a relative loop on the four objects or factor through `t,y,x`
by rays `z→t`, `x→z`, `z→y`, `y→z`, which are excluded by Prop. 7.1(1)).
Live positions: `a`, `b` (type `B` at `y`), `g` (type `L` at `t`), `d`
(type `F` at `x`).  Equation:

- (D) `c_a+c_b−c_g−c_d=M(gd)−M(ab)`.

**4.2.4 No other valued equation.**  Every valued equation of (Z)+(C) is
a critical pair, or is a consequence (Lemma 2.2′) of one fold, bridge or
diamond equation and of valued equations of smaller total length.  Live
interior cuts occur only inside fold cycles, where they add positions to
`D(u)` but no equation, and at the middle object `y` of a diamond;
diamond `z`-sides carry no loop, bridges have no interior object,
critical pairs have length two.

## 5. Sharing of unknowns

The unknowns of the basis `S` (critical pairs, one fold per base, all
bridges, all essential valued diamonds) are: loop arrows (in (F) and
(B) only), arc arrows `a,b` of diamonds (type `B`), the bridge arrows
(cancelled in (B)), potentials (in (Z), in (F), and in (D) as `g,d`), and
the arrows of type `B` inside fold cycles (in (F)).

### 5.1 Folds

**Lemma 5.1.**  `S` contains at most one fold equation per base, and the
loop `r` of the fold at `x` occurs in no equation of `S` other than that
fold equation and the bridge equations at `x`.

*Proof.*  One fold per base: 4.2.1.  A loop arrow is not in a critical
pair (4.1), is not an arc arrow of a diamond nor a `g,d` (those join
distinct objects), is not an arrow of another fold's cycle (cycle arrows
join the base to `p_1`, `p_{n−1}` to the base, or two cycle vertices, all
distinct objects), and occurs in a bridge only as an endpoint loop.  ∎

The non-loop unknowns of a fold equation — potentials and `B`-arrows of
the cycle — may be shared with critical pairs, diamonds and other folds.
This is harmless, because no fold equation is ever solved for a non-loop
unknown (Stage (iii)).  Hence disjointness of completed fold supports
(Prop. 6.3(1)) is not needed; this is the repaired closure of audit gap
1.

### 5.2 Bridges

**Lemma 5.2.**  (a) Every component of the bridge graph is a path.  (b) A
component contains at most one fold base.  (c) A bridge arrow `g` occurs
in no other equation of `S`; endpoint loops occur only in bridges of the
same component and in the fold at their base, if any.

*Proof.*  (a) Three bridge arrows at an arrow-loop object `x`, joining
`x` to arrow-loop objects `x',x'',x'''`, give in the separated graph of
the corner on these objects either a vertex `x^+` or `x^-` of degree four
(all three arrows leaving, or all entering: `D̃_4`), or a vertex of degree
three with three legs of length two (`x^+—x'^-—x'^+`, `x^+—x''^-—x''^+`,
`x^+—x^-—x'''^+—x'''^-`: `Ẽ_6`), Lemma 3.5.1.  A closed chain
`x_1—…—x_n—x_1` of bridges gives the cycle
`x_1^+x_2^-x_2^+x_3^-…x_n^+x_1^-x_1^+` (bridge edges alternate with loop
edges).  So the bridge graph has maximal degree two and no cycle.  (b)
Folds at two objects `x_i,x_j` of one path: the path between `x_i^±` and
`x_j^±` in the separated graph, together with the edges `x_i^+—p^-`,
`p_k^+—x_i^-` of the fold at `x_i` and likewise at `x_j`, contains two
vertices of degree at least three joined by a path, each with two
further neighbours: `D̃_m` (or a vertex of degree four).  (c) `g` is of
type `B`, so not in a critical pair; `g` joins two objects carrying
ordinary loops, whereas a diamond's arc arrows join objects with
composite first parameters (Lemma 5.3.0) and every arrow of a fold cycle
has an endpoint `p_j` without ordinary loop; so `g` is neither an arc
arrow nor a cycle arrow of a fold, and it is not a loop.  ∎

### 5.3 Diamonds

**Lemma 5.3.0.**  The objects `t,y,x` of a diamond carry no ordinary
loop: their first parameters `σ=aκ`, `q=κa`, `ρ=λb` are composite, and
every endomorphism ray is a power of the first parameter.  Hence no fold
or bridge equation involves an arrow at `t`, `y` or `x` as a loop; the
arc arrows `a,b` (type `B`) occur in no critical pair, are not bridge
arrows (which join arrow-loop objects), and are not the end arrows `β,δ`
of a fold (which have the fold base, an arrow-loop object, as an
endpoint).  An arc arrow may be an interior arrow of a fold cycle; this
is harmless (Stage (iii)).

**Import (parent Prop. 7.1(3)).**  If two distinct diamonds have an arrow
in common, each has a pair of opposite arrows containing one of its
bitransit contour arrows `a,b` which is not used by the other, and no
connected union formed from common arrows contains three diamonds.
Hypotheses: Props. 6.4, 7.1(1)–(2); the finite enumerations D05 (18
overlap maps, 7 with Dynkin separated graph) and D06 (210 third-diamond
extensions, all non-Dynkin) are separated-graph Dynkin checks (kind K4 of
the certificate-kinds note), each a small finite graph.

**Lemma 5.3.**  Every diamond `D` of `S` has an arc arrow (`a` or `b`)
which is live in no other equation of `S`.

*Proof.*  By Lemma 5.3.0 the arc arrows are absent from pairs, folds and
bridges.  By Prop. 7.1(3), `D` shares arrows with at most one other
diamond `D'` (a third would form a connected union of three), and then
one of `a,b` is not used by `D'`.  If `D` shares no arrow with any other
diamond, both `a,b` are private.  ∎

**Remarks (not load-bearing).**  Two cases of Prop. 7.1(3) have short
direct proofs by the star lemma once the sides are ordinary arrows
(Prop. 7.1(2)): (i) fan-out at `y`: `D'=(ab',g'd')` with `b'≠b` gives at
`y` the in-arrows `a` and the last arrow `e` of `λ` (`e≠a`, else
`ρ=λ_1ab=λ_1G`, contrary to parent (rho-not-through-source)) and the
out-arrows `b,b'`, with nonzero composites `G,G',eb,eb'` (subpaths of
`qb=bρ` and `qb'=b'ρ'`); (ii) fan-in at `x` dually with the first arrow
`f` of `κ` (`f≠b`, else `λ=κ_1a` and `ρ=κ_1G`).  The junction case (last
arrow of one arc equal to the first arrow of another) is not excluded by
the star lemma, because `λκ=0` kills one composite; this is why
Prop. 7.1(3) is retained.

### 5.4 Cross-type sharing

- A potential `g` or `d` of a diamond, or `β,δ` of a fold, may lie in one
  critical pair (matching) and in one diamond or fold; e.g. `(δ,β)` at a
  fold base is a critical pair when `δrβ≠0`.
- A loop arrow occurs only in the bridges of its component and the fold at
  its base (Lemmas 5.1, 5.2).
- Arc arrows of diamonds occur in diamonds and possibly as interior
  arrows of fold cycles (Lemma 5.3.0); the non-loop unknowns of a fold
  may be shared with other folds (Lemma 5.1).
- Bridge arrows cancel.

## 6. The elimination

**Theorem 6.1.**  Under the hypotheses of Theorem H (`2∈k^×`), the
system (Z)+(C) is solvable; hence Theorem H holds.

*Proof.*  By Section 4 it suffices to solve the basis `S`: all critical
pairs, one fold equation per fold base, all bridge equations, and all
essential valued diamonds; every other valued equation is a consequence
of `S` and of the cocycle identities (Lemma 2.2′), and its right-hand
side is consistent by the same identities.  Assign to every equation of `S` a *pivot* unknown: for a critical pair
`(α,β)` the arrow `α` of type `F`; for a diamond `D` the private arc arrow
`u_D∈{a,b}` of Lemma 5.3; for the bridge and fold equations of a
bridge-graph component the loops of that component (treated jointly).
Pivots of different equations are distinct: pairs share no arrow (4.1);
`u_D` occurs in no other diamond and is not a potential (Lemma 5.3,
5.3.0); loops occur only in their own component (Lemmas 5.1, 5.2).  Call
an unknown *free* if it is no pivot.

*Stage (0).*  Give every free unknown an arbitrary value (say `0`).

*Stage (i), critical pairs.*  In `c_α+c_β=−M(αβ)` the arrow `β` (type
`L`) is free or, if it is the `g` of a diamond, still free (diamond
pivots are arc arrows); so `c_α` is determined.

*Stage (ii), diamonds.*  In (D) for `D`, the unknowns other than `c_{u_D}`
are: the other arc arrow, which is free (if shared with the one other
diamond `D'` meeting `D`, it is not `D'`'s pivot, since a pivot is
private); and `g,d`, each free or a stage-(i) pivot.  So `c_{u_D}` is
determined.

*Stage (iii), bridges and folds.*  By Lemma 5.2 the remaining equations
split by bridge-graph components.  A component is a path
`x_1—x_2—…—x_n` of arrow-loop objects with loops `σ_j`, `n−1` bridge
equations `c_{σ_j}−c_{σ_{j+1}}=m_j` (orientation of `g_j` immaterial),
and at most one fold equation `2c_{σ_f}=M(u)−M(r^2)+D(u)`.  Every
unknown of `D(u)` is a non-loop unknown (Lemma 5.1), hence free (stage
(0)) or a pivot of stage (i) or (ii); in all cases its value is already
determined, so the right-hand side is a constant.  The unknowns `c_{σ_j}`
occur in no other equation.  The bridge equations alone have rank `n−1`
(fix `c_{σ_1}` freely); with the fold equation the `n×n` matrix
(bidiagonal rows and one row `2e_f`) has determinant `±2`, invertible
since `2∈k^×`.  An isolated fold base is the case `n=1`.  Hence stage
(iii) is solvable.  All of `S` is now satisfied.  ∎

**Corollary 6.2 (main theorem).**  For `A` as in Section 0 with
`char k≠2`, `A≅kP` with a normed multiplicative basis compatible with
the radical powers (Section 1.5).

**Remark 6.3 (where `2≠0` enters).**  Only in stage (iii), through the
fold coefficient `2`.  For `char k=2` the fold equation `2c_r=…` becomes
the constraint `M(u)−M(r^2)+D(u)=0`, which is the Riedtmann
obstruction; the sibling thread treats it.

## 7. Dependency list and accounting

### 7.1 Parent packages retained (with line counts of body.tex)

| Package | Lines | Used for |
|---|---|---|
| Section 2, ray calculus, corners, endpoint valuation | 500 | throughout |
| Section 3, transfer lemmas 3.1–3.4 and corollary | 350 | 3.1, 3.5, all sources |
| Lemmas 4.1–4.2, Props 4.3–4.4 (applied to `A`) | 420 | 3.3, 4.1 |
| Prop. 5.2, crowns | 155 | 6.4 Steps 3–4, 7.1(1) |
| Lemma 6.1 (Section 6.1) | 424 | 3.4, diamonds |
| Prop. 6.2 Steps 1–7 | 620 | 4.2 (with the ray-level (6-10)) |
| Prop. 6.3(2) | 35 | 4.2.2 |
| Prop. 6.4 Steps 1–6 | 517 | 4.2.3 |
| Prop. 7.1(1)–(3) | 300 | 4.2.3, 5.3 |
| Thm 8.5, degree-zero exactness (Section 8) | 640 | 1.4 |
| Section 10, radical layers | 82 | 1.5 |
| Section 11, additivity (as extended in the audited note) | 568 | 1.3 |

Total about 4600 lines.  New text (this document): about 500 lines.

### 7.2 Parent packages no longer needed

Section 4.3–4.4 (zero-detecting presentation, Thm 4.5; about 350
lines); Section 5.2 (ray ideals lift via the zero-detecting presentation;
replaced by Prop. 1.2, about 250 lines); Prop. 6.3(1),(3),(4) and the
normalization of Section 6.3 (about 225 lines); Section 7.2–7.3
(simultaneous normalization; about 200 lines); Section 9 (about 300
lines); the certificate proposition and appendix as load-bearing text
(about 400 lines).  About 1700 lines.

### 7.3 Finite checks that remain, by kind

- K1, template lists by the rule of Remark 3.1″: sources 3, 4, 13–20,
  22, 24–29 (Lemma 3.4 for trees, Lemma 3.1′ for the Schurian sources 27
  and 28).  Each list is generated by hand and each alternative is
  refuted in the parent's text.
- K2, one displayed vector: Tits value zero for the hereditary sources;
  orbit-dimension counts for sources 4, 27, 28; the sixteen Tits values
  of G02.
- K3, crown tables: C04, C06–C09.
- K4, separated-graph Dynkin checks: G01, C10, D02 (ten object pairs),
  D05 (18 overlap maps), D06 (210 third-diamond extensions).
- K5, rewriting normal forms: D01 (Prop. 7.1(1)).

**Residual dependence (corrected after the second audit).**  The
retained Prop. 7.1 depends on finite enumerations that the parent's text
describes but does not display: D01 (rewriting and context table) and
D02 (additional-arrow separated graphs) for 7.1(1); the 120 (128) and 73
coefficient equations of sources 28 and 29 for 7.1(2); D05 (18 overlap
maps) and D06 (210 third-diamond extensions) for 7.1(3).  Moreover, the
proofs of the other retained local packages (Lemma 6.1, Prop. 6.2, 6.3(2),
6.4, Prop. 4.3) rely on the certificate for the exhaustiveness of their
alternative lists; Remark 3.1″ shows these lists are generated by a
rule, and the parent's text displays and refutes them for sources 3, 4,
13–20, 22, 24–27, but the general principle has not been applied source
by source in this document.  The honest description of the present
proof is therefore: **conditional on the parent's certified local
structure**.  It does not satisfy the mandate's "no finite certificate as
a load-bearing step".  The remarks after Lemma 5.3 remove the fan-in and
fan-out overlaps from D05 by the star lemma; nothing else is removed.
Whether to retain and count, or to replace each enumeration by explicit
arguments, is the owner's route decision.

### 7.4 Status of the six audited gaps

1. Fold supports at different bases: closed by Lemma 5.1 and Stage
   (iii): a fold equation carries all live positions of its cycle
   (4.2.1) but is solved only for its loop, so sharing of non-loop
   unknowns between folds is harmless and Prop. 6.3(1) is not needed.
2. Long-side diamonds: closed by retaining Prop. 7.1(2) (sources 28, 29;
   Lemma 3.1′ for source 28).  Privacy then follows from Prop. 7.1(3),
   retained.
3. Source `A_27`: closed by Lemma 3.1′ and Remark 3.1″ (the rule
   reproduces the parent's ten alternatives).
4. Ray-only hypotheses: every retained local result is applied to the
   given algebra `A`; Prop. 4.3 through Lemma 3.3; the one zero-detection
   step (6-10) replaced at ray level; citation lists verified (Section 3).
5. Consolidated proof: Sections 2, 4, 5, 6, with the fold equation
   carrying every live position of the cycle.
6. Scope: Theorem H stated for `P=ray(A)` with the categorical radical
   degree (Section 1.5).

### 7.5 Page accounting (derived from 7.1–7.2, unverified)

About 4600 retained plus 500 new lines against 5650, i.e. roughly 62
pages against 69, most of the saving being the removal of the
normalization machinery and the certificate as load-bearing text.  This
number is recorded only as the reading of the table above; the contract
records no page estimate before the second audit.
