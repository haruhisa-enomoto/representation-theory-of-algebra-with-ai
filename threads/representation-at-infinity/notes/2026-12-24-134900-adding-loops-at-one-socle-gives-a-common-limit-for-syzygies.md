# Adding loops at one socle gives a common limit for syzygies

Date: 2026-12-24T13:49:00+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is a way to obtain an attracting point on the space of
normalized Hom profiles of a symmetric algebra. It also gives
a formula for the leading coefficient of **every** Ext sequence.
It uses only one marked simple of an arbitrary symmetric algebra.
An orbit can escape the conclusion only by eventually avoiding
that simple in its projective covers.

## 1. Operation and theorem

Take a finite-dimensional symmetric algebra A over a field k
with a one-dimensional simple T at a primitive idempotent c.
Fix a symmetrizing trace and let s correspond to the character
A→k of T under the trace pairing. Thus as=sa=T(a)s using the
scalar action, and the trace of s is one. Assume s∈rad² A.
Put C=A/(k s) and require

    dim Ext¹_C(T,T) ≥ 2.

For r≥100 (dim A)² let Γ contain A as a unital subalgebra
and adjoin r basis vectors x_i with the following products:

    a x_i=x_i a=T(a) x_i,            x_i x_j=δ_{ij} s.                  (1)

These formulas are associative since s acts by zero on T.
Extending the trace by zero on the x_i gives a symmetrizing
trace, by orthogonality and the identity matrix on their span.
The simple labels are unchanged, and the radical is rad A
plus the span of the x_i. Its square and higher powers are
unchanged. The algebra remains connected if A is connected.

For a module M put t_n(M)=dim Extⁿ_Γ(M,T) for n≥1.
Equivalently this counts the copies of Γc in the n-th
projective of a minimal resolution. Define

    b_j = dim Ext^j_C(T,T),                  B(z)=∑_{j≥0} b_j z^j.

**Theorem.** There is a unique root α of

    (r z−z²) B(z)=1                                                     (2)

in |z|≤2/r. It is simple, real and positive, with λ=1/α>r+1.
For all finite left modules M,N the limits

    a(M)=lim λ^{−n} dim Extⁿ_Γ(M,T),
    b(N)=lim λ^{−n} dim Extⁿ_Γ(T,N)

exist. The first is positive unless t_n(M) is eventually zero.
The second has the corresponding property for the right module
DN and right simple DT, with D vector-space duality. Also
a(T)=b(T)>0. Then

    lim λ^{−n} dim Extⁿ_Γ(M,N) = a(M) b(N) / a(T).                      (3)

For every M with a(M)>0, the normalized outgoing profiles

    h_{Ωⁿ M}(Y)=dim Hom_Γ(Ωⁿ M,Y) / dim Ωⁿ M

converge pointwise to the **same** limit h₊. For b(N)>0,
the h_{Ω^{−n} N} likewise converge to a common h₋. The
size ratios in both outward directions tend to λ. In fact
the sizes divided by λⁿ converge to positive constants in
these cases. The two profiles are distinct, and they are
fixed by normalized syzygy with forward size factors λ and
1/λ respectively.

In (3), the case of eventual avoidance on one side needs an
additional argument when both modules avoid the vertex. We
give the bound including that case below. In all formulas
the limits concern the fixed algebra Γ. Taking more loops
is not involved in the convergence.

## 2. What the loops do to a projective cover

Remove projective summands, which make no difference in the
tails. For a complete minimal resolution put X_n=Ωⁿ M,
with projective cover P_n→X_n, for n∈ℤ. Thus X_n is the
kernel in P_{n−1}. It contains the socle of that projective
and is contained in its radical. Here we use the standard
socle calculation for symmetric algebras: a radical map
between projectives kills the socle, since radical entries
kill it on the right as well as on the left by the trace.
The socle in a projective has the same multiplicities as
its top. In particular the T-part W_n of soc X_n has
multiplicity t_{n−1} when we extend t_n to all indices
by the same cover count. Write V_n for the T-part of
top X_n, of dimension t_n, using multiplicity spaces at
this split one-dimensional simple. Identify W_n=V_{n−1}
via multiplication by s on P_{n−1}.

Each x_i acts on X_n by a map

    L_{n,i}: V_n → V_{n−1}.

Indeed x_i kills rad X_n since products with the radical
are multiples of s, which kills X_n. Also its image is
in W_n by (1) and X_n⊆rad P_{n−1}. Define

    φ_n: V_n^r → V_{n−1},           (v_i) ↦ ∑ L_{n,i} v_i,
    ψ_n: V_n → V_{n−1}^r,           v ↦ (L_{n,i} v)_i.

The important inclusion is

    ker φ_n ⊆ im ψ_{n+1}.                                              (4)

For a tuple in the kernel, lift v_i at the top of P_n and
form ∑ x_i v_i there. Its image in X_n vanishes by hypothesis,
so it belongs to X_{n+1}. Applying x_j extracts s v_j,
exactly the claimed coordinate. This proves (4), including
in characteristic two.

## 3. Eventual surjectivity

For all sufficiently large n, φ_n is onto. We prove a
slightly stronger form, applicable to every continuation
of the system from V₀ on satisfying (4). For this purpose
the maps need only be linear maps of finite vector spaces.

If φ_n is not onto, take a nonzero functional w on V_{n−1}
killing its image. Then L_{n,i}^* w=0 for every i. For each
such zero, the functional with w on coordinate i and zeros
elsewhere annihilates im ψ_n. By (4) it factors through
φ_{n−1}. This gives r independent functionals on V_{n−2},
each killed by all but one of the L_{n−1,j}^*. In the
next step repeat for at least r−1 coordinates per functional.
All the resulting functionals are independent: their images
under φ_{n−2}^* are independent by the independence at the
preceding step, separately at each coordinate. Continuing
to V₀ gives, for n≥2,

    dim V₀ ≥ r (r−1)^{n−2}.

This is impossible for n large, with the threshold depending
only on dim V₀. In particular one can continue the system
after any sufficiently late term by the specific rule

    (V,W,L_i) ↦ (ker φ, V, projections to each copy),                    (5)

and the resulting row maps will still be onto at every step.

Notice also t_{n+1}≥r t_n−t_{n−1} by (4). Hence either the
t_n eventually vanish or there is a time with t_n≥t_{n−1},
t_n>0 after which they grow at least by r−1 per step.
For M=T we have t₀=t_{−1}=1, since the socle and top of T
are both T. Thus it is in the growing case.

## 4. An exact recursion over the old socle quotient

Let R_n=X_n/W_n, a module over C since the x_i and s act
by zero. For n large enough that φ_n is onto, W_n lies in
rad X_n and the tops of R_n and X_n agree. Decompose
P_n modulo its T-socle, as a C-module, into the projective
cover Q_n of R_n and T^{r t_n}, the latter from the x_i
on its top. Indeed each Γ-projective is the corresponding
old projective with just these extra vectors for each c
summand, and factoring out the T-socle removes s times
the old projective. The map to X_n on the extra vectors
is φ_n. Taking its kernel gives the exact isomorphism

    R_{n+1} ≃ Ω_C R_n  ⊕ T^{r t_n−t_{n−1}}.                            (6)

For detail, projection from the kernel to Q_n has image
Ω_C R_n. For every vector there, cancel its image in W_n
by a section of φ_n. The section is C-linear since both
spaces are sums of T. This splits the projection, leaving
the stated kernel of φ_n. This reasoning computes the full
module over C even when the original X_n has no grading.

Start (6) at an index N, and in the growing case take it
with t_N≥t_{N−1} and t_N>0. Set

    T(z)=∑_{j≥0} t_{N+j} z^j,            A(z)=∑_{j≥0} u_j z^j,

where u_j counts the copies of T in top Ω_C^j R_N. Iterating
(6) and counting tops gives

    T(z) = ( A(z) − t_{N−1} z B(z) ) / ( 1 − (r z−z²) B(z) ).         (7)

All the series here have integer coefficients and we use
complex analysis of their numerical values, regardless of k.
Write d=dim A. Free covers give b_j≤d^j and u_j≤|R_N| d^j.
On |z|=2/r the difference of the denominator from 1−rz
has absolute value at most

    2 (2d/r)/(1−2d/r) + (4/r²)/(1−2d/r) < 1.

Thus it has exactly one zero in the disk counting multiplicities,
by Rouché's theorem. There is a positive zero before 1/(r+1):
at x=1/(r+1),

    (r x−x²) B(x) ≥ (1−x−x²)(1+2x) > 1.

At this zero α the numerator is positive since u₀=t_N,
t_{N−1}≤t_N and α B(α)<1. Hence (7) has a simple pole,
with positive coefficient of (1−z/α)^{-1} by positivity
on the real interval before α. Subtract this pole and bound
the Taylor coefficients on a circle between α and 2/r.
This proves t_n/λ^n→a(M)>0 in the growing case. The same
calculation works on the right with identical B(z) by
duality. This proves all assertions about a and b.

For any additive numerical function f on C-modules with
|f(X)|≤C_f |X|, (6) gives in the growing case

    lim f(R_n)/t_n =
       (r/λ − 1/λ²) ∑_{j≥0} f(Ω_C^j T) / λ^j.                          (8)

Indeed the old initial term divided by t_n tends to zero,
and the sum over earlier copies of T is dominated by a
geometric series with ratio d/λ. In particular the limit
of |X_n|/t_n is positive and independent of M, using
|X_n|=|R_n|+t_{n−1}. The same holds for the limits of
the dimensions at all idempotents and of the multiplicities
in the tops, with the latter read on R_n. If t_n eventually
vanishes, (6) simply gives the bound O_M(d^n) for |X_n|.

## 5. Why maps involving the loops give a smaller error

A dimension-vector calculation alone would not suffice for
a common limit of all Hom profiles. We now control the maps
which are lost by passing to R_n.

For a projective-free target Y the loop maps give another
tuple Z=(V',W',L'_i) from its T-top to its T-socle, as in §2.
Let Y' be the kernel of its projection onto the T-top. This
is a C-module. Any Γ-map X_n→Y gives a commuting pair of maps
from R(n)=(V_n,V_{n−1},L_{n,i}) to Z. Here R(n) is the
tuple of loop maps, distinct from the C-module R_n.
The kernel on Hom consists exactly of the maps factoring as

    X_n → R_n → Y' → Y,

so is Hom_C(R_n,Y'). Indeed a map with both induced maps zero
kills W_n and has image in Y'. Conversely all such maps are
Γ-linear because both intermediate modules are killed by
the new loops. We show that the dimension of the space of
commuting pairs is O_Y((r+1)^n) for targets sufficiently far
along an inverse syzygy string, with the implicit constant
also allowed to depend on M.

For a tuple Z let

    G Z=(W', coker ψ', inclusions into copies followed by quotient).

Write F for the operation (5) on tuples. If φ_R is onto and
ψ_Z injective, then

    Hom(F R,Z) ≃ Hom(R,G Z)                                             (9)

for the spaces of commuting pairs. In both cases the data
are a map g:V_R→W' such that the diagonal g^r carries ker φ_R
into im ψ_Z. Injectivity and surjectivity respectively make
the other component unique. Also (4) gives a subtuple
F R(n−1)⊆R(n), using a section of ψ_n over ker φ_{n−1}
and the identity on the target. Whenever ψ_Z is injective,
restriction of maps to this subtuple is injective, since
their target component already determines them. Thus

    dim Hom(R(n),Z) ≤ dim Hom(R(n−1),G Z)                               (10)

at all sufficiently large n for such Z.

Now first take Y=Ω^{−m}Y₀ for a projective-free Y₀,
with m sufficiently large depending on Y₀. The dual of Z
is the tuple of the m-th right syzygy of DY₀. By §3 we
can continue it indefinitely with F, always retaining
surjectivity of φ. Dualizing, every G^i Z has injective
column map. Iterate (10) down to the fixed threshold for M.
Each G increases the sum of the two dimensions by a factor
at most r+1. This proves the claimed bound. Since r+1<λ,
the commuting pairs contribute zero to the limit after
division by t_n. For these targets (8), used for Hom_C(−,Y'),
therefore gives the limit of dim Hom_Γ(X_n,Y)/t_n independently
of M.

## 6. All targets, both directions and Ext

For arbitrary Y use an injective envelope I_Y and the
identity, with h(X,Y)=dim Hom_Γ(X,Y),

    h(X_{n+1},Y) = h(P_n,Y) − h(X_n,I_Y) + h(X_n,Ω⁻¹Y).                (11)

This follows by computing Ext¹(X_n,Y) by the two short exact
sequences. The first term uses only top multiplicities of X_n.
The second uses only the ordinary class of X_n, since I_Y
is injective. Both have universal limits on division by t_n
by §4. Injectives themselves present no difficulty, and
t_{n+1}/t_n→λ. So the result for sufficiently many inverse
syzygies of each target implies it for that target by finitely
many uses of (11).

This proves the stated common normalized outgoing limit on
the positive side. The right computation gives the negative
one by duality. To see why it also determines outgoing
left profiles, incoming Hom dimensions are recovered from
outgoing ones. For a fixed presentation P₁→P₀→Z→0 and
νP=D Hom(P,Γ), dualizing the kernel test gives

    dim Hom(Z,X) = h(X,νP₀) − h(X,νP₁)
                    + h(X,ker(νP₁→νP₀)).

Apply this on the right. The two size factors and fixed
points follow by shifting n by one in the limits: syzygy
acts continuously on these profiles by (11) and the cover
multiplicities, whenever its normalized size is nonzero.
The size factors are different, so the profiles are different.

Finally, for n≥1,

    dim Extⁿ_Γ(M,N) = h(X_n,N) − h(P_{n−1},N) + h(X_{n−1},N).

If a(M)>0 this gives a limit on division by λ^n of the form
a(M) times a function of N alone. Taking M=T identifies
that function with b(N)/a(T). If a(M)=0 the size bound
O_M(d^n) from §4 suffices. This proves (3).

One may also read (2) and (8) as formulas on the old algebra:
the whole dependence on the new loop space is through r.
The individual starting modules enter the leading Ext term
only through the two scalar coefficients in (3).
