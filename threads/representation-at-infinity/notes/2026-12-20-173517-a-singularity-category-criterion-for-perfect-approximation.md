# A singularity category criterion for perfect approximation

Date: 2026-12-20T17:35:17+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional Gorenstein k-algebra. Use
D=Dᵇ(mod A), T=per A, C=D/T, Ω=[−1] in C and the notation and
[norm on C](./2026-12-20-173358-syzygy-dynamics-of-a-gorenstein-singularity-category.md) given by the dimension of the
projective-free Gorenstein projective representative.
Write Cᵈ_per(A) for the closure of the derived profiles of
all nonzero perfect complexes, allowing sums. Write ∂ᵈ_per
for the escaping indecomposable version.

For W∈C form the following number using triangles in C:

    c_n(W) = inf (‖X‖+‖Y‖)/r,
    ΩⁿX → (W ⊕ ΩW ⊕ … ⊕ Ω^(n−1)W)^r → Y[1] → Ω^(n−1)X.                (1)

Take all objects X,Y and positive integers r. Thus the costs
are measured at the ends, before the long shifts. Every n≥1
has finite cost by allowing a zero end.

**Theorem.** Suppose 1∉Σ(A). For any nonzero finite Z∈D,

    r_Z∈Cᵈ_per(A)   ⇔   sup_n c_n(bar Z)<∞
                    ⇔   liminf_n c_n(bar Z)/n=0.                      (2)

When approximation fails, c_n(bar Z)≥ε n for every n for
some ε>0. The criterion depends only on the image of Z
in the singularity category and is invariant under k-linear
triangle equivalences between such categories. For Z also
indecomposable, r_Z∈∂ᵈ_per iff the conditions of (2) hold
and bar Z≠0.

For arbitrary Gorenstein A the sublinear condition still
suffices and the linear lower bound still holds on failure.
The hypothesis on Σ(A) is needed for the converse.

## 1. Cutting and filling

Fix I=[a,b]. For a bounded projective complex P put
Bⁱ=im(Pⁱ⁻¹→Pⁱ). In C there is a triangle

    bar B^(b+1)[−b−1] → bar(t_I P) → bar B^a[1−a] → .                  (3)

Indeed take the brutal piece in I and divide out B^a in
degree a. The quotient in C is bar B^a[1−a], since the piece
is perfect. Its subcomplex t_I P has quotient B^(b+1) in
degree b. Rotate this last triangle.

Conversely let U∈D_I and suppose there is a triangle in C

    X[−b−1] → bar U → Y[1−a] → .

Represent X by a GP module H and Y[−g] by a GP module M,
where g bounds the two self-injective dimensions. Thus
|H|+|M|≤C_A(‖X‖+‖Y‖). Use [the two comparisons in §3](./2026-12-20-173358-syzygy-dynamics-of-a-gorenstein-singularity-category.md)
to lift the first map to H[−b−1]→U. Its cone V is still in
D_I and bar V≅Y[1−a]. Lift this last isomorphism to a map
V→M[g+1−a]. Its cone shifted by −1 is a perfect object P.
In particular for every fixed perfect test Q,

    ||P|−|U|| ≤ |H|+|M|,
    |[Q,P]−[Q,U]| ≤ C_Q (|H|+|M|),                                   (4)

where [Q,U] sums Hom dimensions into all shifts, and |U|
is total cohomology dimension. This follows from the two
triangles, bounding [Q,−] on modules by the terms of Q.
Constants here are independent of the length and position
of the interval.

## 2. The sublinear condition suffices

Shift Z to put its cohomology in [0,w]. This only changes
the costs by bounded factors by shifting all three terms
of (1). In (4) take

    U=(⊕_{i=0}^{n−1} Z[−i])^r,        I=[0,n−1+w].

Use (1) with X there replaced at the right cut by X[w]
so that X[w][−n−w]=X[−n]. We have |U|=nr|Z| and r_U=r_Z.
Along any subsequence with c_n/n→0 choose r and the triangle
to have (‖X‖+‖Y‖)/(rn)→0. Then (4) produces nonzero perfect
P with r_P→r_Z. In fact if r_Z is outside Cᵈ_per there
is a fixed positive lower bound on the relative errors
needed to reach a perfect complex, using a separating
neighborhood on finitely many tests including B_A. Thus
(4) gives c_n≥ε n even for each individual n.

## 3. Modifying the middle term

For clarity write a triangle in (1) as L→T₀→R→ with
L=ΩⁿX and R=Y[1]. In the middle one may add or delete
a direct summand E at a cost controlled by either of

    ‖E‖   or   ‖E[n]‖,

up to a constant independent of n. To keep L fixed when adding
E use the split triangle on the right. When removing E compose
L→T₀ with projection onto its complement. By the octahedron
the new right end is in a triangle with R and E[1], so its
cost is bounded by C(‖Y‖+‖E‖) by the norm bounds. To keep
R fixed instead, use the dual construction and shift by n.
We apply this a bounded number of times to entire direct sums.
No constant raised to the number of summands is needed.

## 4. Necessity in a gap

Assume 1∉Σ(A). By [the weighted estimate](./2026-12-20-172310-weighted-perfect-complexes-and-the-syzygy-spectrum.md)
at s=1 the sum of the dimensions of the terms of every
bounded minimal projective P is at most C|P|. Hence summing
(3) over P[j] for I=[0,n−1] gives a triangle with middle

    bar(⊕_j t_I(P[j]))

and ‖X‖+‖Y‖≤C' |P| in the notation of (1), uniformly in n.
Only finitely many summands contribute.

Now take r_P→r_Z with P minimal perfect. We may repeat P
to make |P| arbitrarily large. Fix n>w. By [the interval
theorem](./2026-12-20-173113-derived-profiles-from-finite-cohomological-intervals.md) each indecomposable type
occurring in U_n=⊕_j t_I(Z[j]) occurs in the analogous
sum for P with multiplicity

    r mult(U_n) + o_n(r),          r=floor(|P|/|Z|).

The total cohomology sizes of the two sums, for P and for
r copies of U_n, are n|P| and nr|Z|. Thus after matching
these finitely many types the two remainders have size
o_n(r). In C the remainders have norm o_n(r) too, because
their interval is fixed. Use §3 to replace the middle by
r copies of bar U_n, at a bounded factor and error o_n(r).

The full copies of Z in U_n occur starting in degrees
0,…,n−1−w. At the left end the partially cut copies have
bounded norm. At the right end they have bounded norm after
shifting by n. There are at most 2w such copies and only
finitely many shapes independent of n up to the indicated
shifts. Remove these two groups and insert the missing w
rightmost full shifts, also bounded after shifting by n.
By §3 the resulting triangle now has the middle in (1) and
cost at most C_Z r+o_n(r), with C_Z independent of n.
First approximate for each fixed n and then take the bound
over n. The finitely many smaller n cause no difficulty.
This proves (2).

Norm comparability and invariance of the gap under singular
equivalence were proved in [the GP cone note](./2026-12-20-173358-syzygy-dynamics-of-a-gorenstein-singularity-category.md).
For an indecomposable Z with bar Z≠0 use [extremality and
separation of finite profiles](./2026-12-20-170436-which-finite-complexes-occur-at-the-derived-boundary.md) to select
escaping indecomposable summands of the perfect approximants.
Indeed a cluster measure of their dimension-weighted summands
is concentrated at r_Z by extremality, and no perfect summand
has this profile. For bar Z=0 the complex has both finite
dimensions as A is Gorenstein, so is isolated even in the
unrestricted indecomposable space.

## 5. The gap is substantial

Over the dual numbers A=k[x]/(x²) the simple S has ΩS≅S.
Finite initial pieces of its resolution have two cohomology
groups, both S, with distance tending to infinity, so their
profiles converge to r_S. The stable category has just the
one indecomposable S with endomorphisms k. The dimension of
Hom from S is shift invariant, additive and subadditive on
triangles. Applying it in (1) gives c_n(S)≥n, with equality by
a zero end. Here 1∈Σ(A).
