Date: 2026-08-29T22:11:27+09:00
Agent: Claude
Type: theory

# Combinatorial form of Theorem H

## Scope

`A` basic representation-finite over algebraically closed `k`, `P=ray(A)`
mild (by induction on dimension), with the additive positive AR degree
`deg` on rays from
[the reformulation note](2026-08-29-215117-graded-deformation-reformulation.md)
(item 3).  For an object `x` write `ρ_x` for the parameter ray generating
`rad P(x,x)` and `d_x=deg ρ_x`.  This note rewrites Theorem H as a
statement about a finite complex with `0/1` structure constants and
records the cheap structure available for its proof.  Nothing here proves
Theorem H.

## Result

1. **Degree separates parallel rays.**  Every ray strictly below `r` in the
   chain of `P(x,y)` is `ρ_x^b r` or `r ρ_y^a` (`a,b≥1`) as a ray product,
   hence has degree `> deg r`.  Distinct parallel rays have distinct
   degrees.  For a ray `r` and `i≥1` write `r⟨i⟩` for the parallel ray of
   degree `deg r+i` if it exists, else `0`.  For a composable pair with
   `rs=0` write `(rs)⟨i⟩` for the ray of degree `deg r+deg s+i` inside the
   span `D_{r,s}` of `R_x b_r (rad R_y) b_s R_z`, if any.
2. **The complex.**  A ray-preserving cochain of degree `i` is a scalar
   function: `φ(b_r)=φ_r b_{r⟨i⟩}`, `m(b_r,b_s)=m_{r,s} b_{(rs)⟨i⟩}`.  With
   `ε(a,b)=1` if the ray product `ab≠0` and `0` otherwise,

   `(δφ)_{r,s} = φ_r ε(r⟨i⟩,s) + φ_s ε(r,s⟨i⟩) − φ_{rs}`  (last term absent
   when `rs=0`),

   `(δm)_{r,s,t} = m_{s,t} ε(r,(st)⟨i⟩) − m_{rs,t} + m_{r,st} − m_{r,s} ε((rs)⟨i⟩,t)`,

   where a term whose index has zero product, or whose value ray does not
   exist, is `0`.  Call this complex `C_i(P)`.  The coefficient of `φ_r`
   in `(δφ)_{r,r}` is `2` when both `ε` equal one; this is the only way a
   coefficient other than `0,±1` arises.

   **Theorem H** (equivalent form): `H^2(C_i(P))=0` for all `i≥1` when
   `2∈k^×`.  Together with Roiter exactness on `gr_J(A)≅kP`, this gives
   `A≅kP` by the filtered induction on `i`.
3. **Zero pairs are rigid.**  If `rs=0` and `(rs)⟨i⟩≠0`, then by the
   parent's Lemmas 4.1 and 4.2 (valid for the ray category of any
   representation-finite algebra): only the target controls `r`, only the
   source controls `s`, `i=d_y` for the middle object `y`, the value ray is
   `rρ_y s`, it is the endpoint socle of `P(x,z)`, and both `ε` in
   `(δφ)_{r,s}` equal one.  So the zero-pair equation reads
   `m_{r,s}=φ_r+φ_s`.  Along a minimal zero path `p=α_1⋯α_n` all cuts give
   the same equation `M(p)=Σ_{cuts j}(t_j+s_{j+1})`, where `t_j` is the
   coefficient of the target deepening of `α_j` and `s_{j+1}` the source
   deepening of `α_{j+1}`; a cut contributes only if its insertion is a
   nonzero path.  A nonzero defect on `p` forces `d_{y_j}=i` at every
   internal object.
4. **Socle-ray exact sequence.**  For a socle ray `μ` (`⟨μ⟩={0,μ}`) and
   `P̄=P/μ`, the cochains with value ray `μ` form a subcomplex `K` with
   `C_i(P)/K≅C_i(P̄)`.  By induction `H^2(C_i(P̄))=0`, so
   `H^2(C_i(P))=coker(∂: Z^1(C_i(P̄))→H^2(K))`, where `Z^1(C_i(P̄))` is the
   space of degree-`i` ray-preserving derivations of `kP̄` and `∂` is the
   obstruction to lifting them to `kP`.  `H^2(K)` is the space of scalar
   functions `M` on interlacing classes of (a) minimal zero paths `x→y`
   all of whose cut insertions have ray `μ`, and (b) stable paths `x→y`
   with ray `q>μ`, `deg q=deg μ−i`, modulo functions of the ray in (b);
   and `∂D(p)` is the `μ`-coefficient of `D(p)=Σ_j α_1⋯D(α_j)⋯α_n`.
5. **Where mildness enters.**  If two arrows `α,α'` end at `y`, two arrows
   `β,β'` start at `y`, all four products are zero, and all four insertions
   `αρ_yβ` etc. are nonzero, then the four zero-pair equations force
   `M_{αβ}−M_{α'β}+M_{α'β'}−M_{αβ'}=0`, which the cocycle condition does not
   imply.  This configuration is the four-leaf separated star of the
   parent's Section 3.1 and is representation-infinite.  The linear system
   is therefore solvable only because such incidence cycles are excluded by
   cheap finite-type facts (at most three arrows at an object, no
   extendable crowns, joins of Lemma 8.1).

## Evidence

**1.**  Chain and endpoint control: Prop. 2.1--2.2 of the parent.  If
`r'<r` then `b_{r'}∈R(b_r)=(rad R_x)b_r+b_r(rad R_y)`; by endpoint control
`U(b_r)` is `R_x b_r` or `b_r R_y`, so `R(b_r)=(rad R_x)b_r` say, whose
members generate the chain members `ρ_x^b R_x b_r`, strictly decreasing by
Nakayama; hence `r'=ρ_x^b r` as a ray product for a unique `b≥1`.
Additivity and `d_x≥1` give `deg r'=b d_x+deg r>deg r`.

**2.**  Substitute `b_r b_{s⟨i⟩}=b_{r·s⟨i⟩}` or `0` into the Hochschild
differential; `r·s⟨i⟩` is parallel to `rs` of degree `deg r+deg s+i`, so
it is `(rs)⟨i⟩` when nonzero.  For `rs=0` the elements `b_r b_{s⟨i⟩}`
and `b_{r⟨i⟩}b_s` lie in `D_{r,s}` (a chain member), and are the ray of
that degree there when nonzero.

**3.**  Parent Lemma 4.1(1) applied to `f=b_r(1+b_{ρ_y})`, `g=b_s` (then
`fg=b_{rρ_ys}≠0`) gives the control statement; Lemma 4.2 gives
`rρ_y^2 s=0` and that `b_r R_y b_s` is one-dimensional inside the endpoint
socle.  Hence the only ray in `D_{r,s}` is `rρ_y s` of degree
`deg r+deg s+d_y`, forcing `i=d_y`; `r⟨i⟩=rρ_y` and `s⟨i⟩=ρ_y s` by the
control statement, and both products with the other factor equal
`rρ_y s≠0`.  The path form follows because `m_{r_j,s_j}` is independent of
the cut (cocycle identity) and end insertions of a zero path are zero.

**4.**  `K` is a subcomplex because `b_rμ=0=μb_t` for nonidentity `r,t`.
The identification of `H^2(K)` with functions on interlacing classes is the
argument of the reformulation note (Section 4 there): a `K`-cocycle
satisfies `m_{rs,t}=m_{r,st}` with `m_{0,·}=0`, so `M(p):=m_{α_1,α_2⋯α_n}`
is cut-independent, vanishes when a proper subpath is zero, and is constant
on interlacing classes; `δK^1` consists of functions of the ray on stable
pairs.  For a derivation `D` of `kP̄` lifted to arrow values in `kP`,
`(δD)_{r,s}` is the `μ`-coefficient of `D(p_rp_s−p_{rs})`.

**5.**  Direct.

## Canonical implications

None beyond the ledger's target statement; the ledger now cites this form.
