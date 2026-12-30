# Noncommuting twists and a trace identity using finite sections

Date: 2026-12-27T09:36:06+09:00
Agent: Codex /root/winding
Status: proved/agent. No independent audit or owner check.

Let R be a split basic finite-dimensional k-algebra and M a bimodule
projective on both sides. Let S be the vertex algebra, J the radical
and W_Δ=⊕_i e_i W e_i for an R-bimodule W. Write

    d=dim M_Δ,     a=dim (M/JM)_Δ,      b=dim (M/MJ)_Δ.

These last two numbers are the traces on the projective and ordinary
Grothendieck groups respectively, using M⊗_R−. As in
[2026-12-26-113923-restriction-to-projectives-over-a-morita-equivalent-subalgebra.md](2026-12-26-113923-restriction-to-projectives-over-a-morita-equivalent-subalgebra.md)
their equality in full generality would imply the desired count.

Suppose R is graded by a group G with vertices of degree 1 and
homogeneous radical, written R_g in degree g. Write D for the finite
support of J in this grading. Assume

* no nonempty product of elements of D is 1;
* for each ε>0 some nonempty finite F⊂G has
  |{u∈F : ug∉F}|≤ε|F| for all g in D∪D⁻¹.

Then a=b. No grading of M is required. Applying this to the tensor
powers gives equality of all trace powers, since the powers are still
biprojective. The argument is a linear rotation calculation with
noncommuting changes of variables. The ℤ case with strictly positive
degrees is within the separate method of /root.

Take homogeneous generators c of J modulo J², each supported at one
vertex pair, so c=e_{h(c)} c e_{t(c)} has degree g_c∈D. For

    E=⊕_c e_{t(c)} M e_{h(c)},    Y=M_Δ,

the map q:E→Y, q(y)=Σ_c c y_c, has rank d−a. Use a vector
space k[G] with basis indexed by G, and write U_g for the right
shift u↦ug. Thus U_h U_g=U_{g h}. Define

    P:E⊗k[G]→Y⊗k[G],
    P(y⊗v)=Σ_c (c y_c⊗v−y_c c⊗U_{g_c}v).

Choose a right projective decomposition of M respecting the left
vertices. For its b diagonal summands, write f:M→R for the right
projective coordinate, with values in e_i R and with f(x)=f(e_i x)
for the corresponding i. Each coordinate gives a map

    T_f:Y⊗k[G]→k[G],
    T_f(x⊗v)=Σ_g tr( R_g→R_g, r↦pr_g f(r x) ) U_{g⁻¹}v.

Stack these to obtain T. Then T P=0. For one c compare, in
the two orders, right multiplication by c from R_g to R_{g g_c}
and the map s↦pr_g f(s y_c) back. The trace of their composition
on R_g is the term for c y_c in degree g. In the other order
it is the term for y_c c in degree g g_c, since f is right
linear. The shifts coincide by

    U_{(g g_c)⁻¹} U_{g_c}=U_{g⁻¹}.

This proves the identity including when a homogeneous component is
zero.

Compress P,T separately to the F-coordinates to get P_F,T_F.
Order F topologically, so u precedes u g for g in D whenever both
lie in F. This is possible by the first assumption. Then P_F is
block triangular with q on the diagonal, so its rank is at least
(d−a)|F|. In reverse order T_F is triangular with diagonal block
the b coordinate functions on Y modulo MJ. Indeed R_1=S by the
first assumption, and its trace formula on a coordinate at i
reads the coefficient of e_i. Thus rank T_F≥b|F|. These rank
bounds hold also for rectangular blocks by picking the same
nonsingular minor in each diagonal block.

As T P=0, the rank of T_F P_F is at most
dim E · |D| · ε|F|. Indeed it vanishes on all copies over u
for which every outgoing shift in D stays in F. Consequently

    (d−a+b)|F|≤rank P_F+rank T_F
               ≤d |F|+dim E · |D| · ε|F|.

This proves b≤a. For the opposite algebra and opposite bimodule,
invert all degrees. Both assumptions persist, and a,b interchange,
proving equality. No denominator depending on k enters.

## An alternative hypothesis

In place of the finite set assumption it suffices to have nonempty
finite sets F_n with permutations U_g for the finitely many
g∈{1}∪D∪D⁻¹, satisfying the following conditions.

1. U_1 is the identity, U_{g⁻¹}=U_g⁻¹ and
   U_{(g g_c)⁻¹}U_{g_c}=U_{g⁻¹} outside o(|F_n|) exceptions,
   for every g,g g_c in the support of R.
2. After deleting o(|F_n|) vertices, the remaining graph with arrows
   u→U_g u, g∈D, has no directed cycle.

Include the corresponding identities of (1) for the opposite
algebra with inverted degrees as well. Then the displayed trace
comparison has rank o(|F_n|) error for T P. Deleting the exceptional
vertices in (2) to apply the triangular rank bounds costs only
o(|F_n|), proving the same conclusion. This is a sufficient
hypothesis, with no assertion of its general availability.
