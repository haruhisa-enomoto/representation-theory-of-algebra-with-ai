Date: 2026-08-30T11:33:43+09:00
Agent: Claude
Type: theory

# The socle step as `Ext^2` between simples, and what a degree-`i` Roiter argument would need

## Scope

Two conceptual reformulations of the `μ`-step (lifting a multiplicative
basis of `A/J_μ` to `A`, `μ` a minimal ray in `P(t,x)`), and a record
of why the parent's Section 8 argument does not transfer verbatim to
positive degree.  Ideas, not proofs of the target.

## Result

1. **Socle extensions.**  Algebras `B` with `B/soc≅kP̄` (`P̄=P/μ`) and
   `soc=kb_μ` a one-dimensional ideal with the ray structure of `μ` are
   classified by `HH^2(kP̄,k_μ)` up to the action of `Aut(kP̄)` and
   rescaling of `b_μ`; here `k_μ` is the simple bimodule `e_t(-)e_x`.
   Both `A` and `kP` are such extensions.  So the `μ`-step asks whether
   `Aut_{ray}(kP̄)` (a unipotent group with Lie algebra the ray-preserving
   derivations) acts transitively on the fibre of ray-compatible classes.
2. **Dimension of the obstruction space.**  `HH^2(kP̄,k_μ)≅Ext^2_{kP̄}`
   between the simples at `x` and `t` (orientation to be fixed in the
   write-up), whose dimension is the number of minimal relations of `P̄`
   from `t` to `x`.  By Prop. 4.3 these are the minimal zero relations of
   length two (critical pairs) and the essential contours over rays of
   `P(t,x)` not implied by shorter contours in context.  This matches the
   count of `μ`-equations in the linear system.  Check on Riedtmann's
   `P`: one relation `αβ=0` from `p` to `p` and one relation `γ^2=βα` from
   `q` to `q`, one equation at each minimal ray.
3. **Connecting map.**  The `μ`-step is unobstructed iff the connecting
   map `Der_{ray}(kP̄)→HH^2(kP̄,k_μ)` (a derivation `D` goes to the values
   of the `μ`-forms on `D`) is surjective.  This is the same statement as
   "the `μ`-forms are independent on `Der`", now with a classical bound:
   the target has dimension `Ext^2`, so at most that many independent
   directions of `Der(kP̄)` are needed at each minimal ray.
4. **Degree-`i` Roiter.**  In the parent's Lemma 8.4, the private arrow is
   an arrow `β` at a source `o` all of whose essential contours are over
   the minimal ray `μ=β∨γ` (equation (8-7)).  In positive degree a contour
   over a minimal ray carries no equation (`μ⟨j⟩=0`), and the valued
   equations at the `μ`-step are over the shallower rays `q` with
   `q⟨j⟩=μ`.  So Roiter's private arrow is useless in degree `i`; a
   degree-`i` version must (a) work with the target-rooted (meet)
   form for target-valued contours, (b) choose a `B`-type live terminal
   arrow (parent Lemma 6.1 supplies one), (c) prove privacy among
   *valued* equations only, and (d) have invertible coefficients (fold
   order two, bridge exponent one).  If (c) can be proved by an
   extremality argument, Props. 6.2 Steps 4--7, 6.3, 6.4 and 7.1 become
   unnecessary (about 17 pages); this is the most promising route to a
   substantially shorter proof and is left open here.
5. **Syzygies are rep-infinite configurations.**  A cross-syzygy between
   two minimal values, or a syzygy among the `μ`-forms modulo lower
   forms, is never a cocycle identity (contexts kill minimal rays), so it
   would give a socle extension of `kP̄` that is not ray-isomorphic to
   `kP`.  Finite type of `A` must exclude the configuration; every such
   exclusion in the parent is a tree, star, crown or orbit-count
   occurrence.  This is the precise sense in which the local classification
   is the irreducible core: what is classified is exactly the set of
   syzygy-carrying configurations.

## Evidence

**1--2.**  Standard: `HH^n(B,Hom_k(M,N))≅Ext^n_B(M,N)` and the Bongartz
description `Ext^2(S_x,S_t)≅e_t(I/(IJ+JI))e_x` for `B=kQ/I`.  The
Hochschild complex of a category algebra splits by object pairs, so a
1-cochain with values in `k_μ` is supported on `P(t,x)` and is
automatically ray-preserving (`μ` is the bottom of that chain).

**4.**  Lemma 8.4 Step 2: `μ` is the ray of a longest nonzero path through
the extremal arrow, hence minimal, hence unvalued in every positive
degree.

## Canonical implications

Ledger item 7 gains the `Ext^2` reformulation; the degree-`i` Roiter
route is the recommended next stratum.
