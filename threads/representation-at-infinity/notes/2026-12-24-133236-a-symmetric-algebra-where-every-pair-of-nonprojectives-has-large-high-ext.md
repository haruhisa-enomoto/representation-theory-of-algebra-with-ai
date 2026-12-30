# A symmetric algebra where every pair of nonprojectives has large high Ext

Date: 2026-12-24T13:32:36+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

We give a way of making a symmetric algebra with a strong
nonvanishing property. There is a selected vertex at which
the method can fail. In the next application this will be
the only vertex needed for a counterexample, when it fails.

Use finite-dimensional algebras over any field. All modules
are finite. Write |−| for dimension over the field k and
D for k-duality. A minimal complex has radical differentials.
Indices in this proof are homological.

## 1. The result

Let A have complementary idempotents p,q with q≠0 and
pA=k p. Put U=D(pA), a one-dimensional injective simple.
Assume the following two conditions.

* Over A on **each side**, bounded regular Ext of a module
  implies finite projective dimension.
* Ext^g_A(U,Aq)≠0 for some g≥0, on the left.

Put d=|A|. Choose an integer r≥100000 d^10 and form

    F = (Aq ⊗ₖ qA)^r,          E=A ⋉ F,            Γ=E ⋉ DE.             (1)

Both extensions are split with square-zero ideal. The second
is the ordinary symmetric trivial extension, with trace the
evaluation of the dual summand at 1. Its pairing is symmetric
and nondegenerate by the two evaluations across E and DE.

**Theorem.** For every pair M,N of nonprojective left
Γ-modules there is a positive real constant c(M,N) with

    dim Ext^i_Γ(M,N) ≥ c(M,N) (r dim(qAq)−1)^i       for all i≫0.       (2)

In particular all such pairs have nonzero Ext in every
sufficiently high degree. The assertion for right modules
follows by duality. The stated threshold on r is only for
convenience. The point is a bound depending just on d.

We will use complete resolutions, the minimal projective
resolution in one direction and the minimal injective
resolution in the other, spliced through the module. For
a symmetric algebra injectives are projective. After removing
projective summands of the module the splice is radical too:
a nonradical summand in the splice would split a projective
summand in its image. We can and do discard projective summands
as they do not affect positive Ext in either variable.

## 2. Three pieces of an exact complex

The following grading of Γ is used to **filter projectives**.
No module being tested is assumed gradable.

    Γ₀=A,                  Γ₁=F ⊕ DF,                Γ₂=DA.

This is a grading by the trivial extension product: F with
DF multiplies into DA in either order, and F with DA gives
zero. The positive ideal has cube zero and the radical of Γ
is this ideal plus rad A. In particular the simples are
exactly those of A by inflation.

Take a doubly infinite minimal exact complex P of finite left
Γ-projectives and write

    L=A ⊗_Γ P,          B=DA ⊗_A L,           C=Γ₁ ⊗_A L.

These are ordinary tensor complexes. To see their role,
filter P by the parts with coefficients of degree at least
one and at least two. Equivalently tensor the filtration of
the right regular module with P. This is exact term by term
and the successive pieces from the top down are L,C,B.
Writing J for the subcomplex with coefficients of degree at
least one gives

    0 → J → P → L → 0,               0 → B → J → C → 0.

Exactness of P gives H_n(J)=H_{n+1}(L) canonically. In
particular there is an exact sequence

    H_n(B) → H_{n+1}(L) → H_n(C) → H_{n−1}(B).                         (3)

Use the numbers

    a_n=|qH_n(L)|,             b_n=|qH_n(B)|,            s_n=a_n+b_n.

The two parts of the middle layer separate over the field:

    H_n(C) ≃ (Aq)^{r a_n} ⊕ D(qA)^{r b_n}.                             (4)

Indeed DF has factors D(qA) and D(Aq), and D(Aq) ⊗_A L
is qB. Applying q to (3) proves the single growth inequality

    r |qAq| s_n ≤ a_{n+1} + b_{n−1} ≤ s_{n+1}+s_{n−1}.                (5)

## 3. Why neither tail can be zero

Assume P is a complete resolution of a nonzero projective-free
module. Suppose first that s_n=0 on a whole tail in **either**
direction. On that tail H_n(L) consists of copies of U since
pA=k p and q kills it. Moreover qH_n(B) is the homology of
D(Aq) ⊗_A L. By the second hypothesis of §1,

    Tor^A_g(D(Aq),U) ≃ D Ext_A^g(U,Aq) ≠ 0.

Apply the [finite window observation](2026-12-24-133114-detecting-both-regular-duals-when-the-tensor-is-nonzero.md#1-an-elementary-observation-about-complexes-of-projectives)
to L, using windows n,…,n+g entirely in this tail.
Every H_n(L) far enough on the tail is zero. By (4) the
C-homology also vanishes there, so (3) and the preceding
term H_{n+1}(C) give H_n(B)=0 far enough as well.

Now L is a minimal complex of left A-projectives and B is
the vector-space dual of its projective dual Hom_A(L,A).
Thus both L and its projective dual are exact on the
corresponding tails. In the positive direction take a
cokernel in L far enough along. Its remaining minimal
resolution has bounded regular Ext and must stop by the
first hypothesis. In the negative direction apply this
argument on the right to the projective dual of L, reversing
indices. Either way, vanishing of terms of L forces vanishing
of the same terms of P by reduction modulo the positive
ideal. A complete resolution of a nonprojective cannot
terminate on either side: finite projective or injective
dimension over a self-injective algebra forces projectivity.
This proves the assertion on the two tails.

Put λ=r |qAq|−1. There is a positive s_n with s_n≥s_{n−1}
arbitrarily far to the right, since otherwise the nonnegative
integers must terminate or eventually be zero. From the first
such index, (5) gives

    a_{n+1} ≥ λ s_n,             s_{n+1} ≥ λ s_n                         (6)

and these estimates continue by induction. In the negative
direction one obtains b_{n−1}≥λ s_n and s_{n−1}≥λ s_n
for all sufficiently negative n.

## 4. Many copies of every unselected simple

Fix a simple T with qT≠0. It exists since q≠0. Set

    t_n=|top P_n|,                  h_n=dim Hom_Γ(P_n,T).

We claim for every sufficiently large n that

    h_n ≥ r s_{n−1}/(16d²),               t_{n−1} ≤ (80d³/r) h_n.      (7)

The proof is uniform in T. The integer h_n counts multiplicity
times the dimension of the simple endomorphism division algebra.

The terms of L,B have dimension ≤d t_n since P_n is a summand
of Γ^{t_n}. In particular s_n≤2d t_n. In L the boundaries
are radical. Thus its term's top is covered by cycles together
with at most |L_{n−1}| more vectors. The part coming from cycles
factors through homology. Since L and P have the same tops,
(3)–(4) now give

    t_n ≤ |H_n(L)| + d t_{n−1} ≤ 2d t_{n−1} + d r s_{n−1}.             (8)

Dividing by s_n on the positive tail shows t_n≤5d s_n
eventually: the preceding ratio has coefficient ≤2d/(r−1)
and the constant is ≤dr/(r−1). Using this again in (8)
gives t_n≤2d r s_{n−1} eventually. In particular

    s_n ≤ 4d² r s_{n−1},                a_n ≥ s_n/(8d²),               (9)

using (6) in the second inequality.

Next, the image of H_n(L)→H_{n−1}(C) has codimension at most
d t_{n−2} by (3). On composing maps from H_{n−1}(C) to T
with this arrow one loses at most d² t_{n−2} dimensions.
From (4) and Hom_A(Aq,T)=qT we therefore have at least

    r a_{n−1} − d² t_{n−2}

independent maps H_n(L)→T. These give maps on the n-cycles.
The obstruction to extending such a map to L_n lies in
Ext¹_A(im d_n,T), where d_n is the differential of L. That
space has dimension at most d³ t_{n−1}: the image has size
≤d t_{n−1}, a free cover with that many generators has kernel
of size ≤d² t_{n−1}, and |T|≤d. By adjunction with P_n
we conclude

    h_n ≥ r a_{n−1} − d² t_{n−2} − d³ t_{n−1}
        ≥ (r/(8d²) − 10d⁴) s_{n−1}.

Here s_{n−2}≤s_{n−1} and t_i≤5d s_i on the tail. This
proves (7) with the stated choice of r.

## 5. The negative tail and positive extensions

For a second complete resolution Q take its projective dual

    Q'_n=Hom_Γ(Q_{−n},Γ)

with the dual differentials. It is minimal and exact by
symmetry. Over the opposite algebra the same three pieces
occur with the two tensor factors exchanged. More explicitly
the reduction of Q' to Aᵒᵖ is the projective dual of the
reduction of Q, by checking on finite projectives. Its layer
corresponding to B is the vector-space dual of the reduction
of Q. Thus its s_n are exactly the s_{−n} of Q, with the
two summands interchanged. In particular they do not terminate
on the positive side. Sections 2 and 4 require no assumption
on the selected vertex once this is known. Apply (7) to Q'
and the simple DT. For m sufficiently negative set

    h'_m=dim Hom_Γ(T,Q_m),            t'_m=|top Q'_{−m}|.

Indeed Q'_{−m}≃D Q_m by symmetry, so these are the numbers
in (7) for the right-side calculation. It follows that

    h'_m>0,                t'_{m+1} ≤ (80d³/r) h'_m.                    (10)

Take P,Q for M,N with Ω^j N=im(Q_j→Q_{j−1}) for every integer
j, using inverse syzygies for negative j. Fix m satisfying
(10). We calculate Ext^n_Γ(M,Ω^{m+1} N) by mapping P to
Ω^{m+1} N for n large positive. Every map from top P_n
to soc Q_m is a cocycle with this target. In fact the radical
differential out of Q_m kills the socle by symmetry, so

    soc Q_m ⊆ ker(Q_m→Q_{m−1}) = Ω^{m+1} N.

For the socle assertion one can use matrices of radical
entries between summands of free modules. The left and right
socles of the symmetric algebra coincide, since the trace
pairing identifies each with the annihilator of the radical.
The radical differential into P_n is killed by the top
projection.

Just the T-parts of these cocycles have dimension

    h_n h'_m / dim End_Γ(T) ≥ h_n h'_m / d.

The number of independent boundaries is at most

    dim Hom_Γ(P_{n−1},Ω^{m+1} N)
    ≤ t_{n−1} |Q_{m+1}| ≤ 4d² r t_{n−1} t'_{m+1}
    ≤ (25600 d⁸/r) h_n h'_m.

Here Ω^{m+1} N is a quotient of Q_{m+1}, and |Γ|≤4d²r.
Thus the remaining dimension is at least h_n h'_m/(2d).
By (6)–(7) this grows at least as a positive constant
times λ^n. Dimension shifting in the second argument identifies
this Ext with Ext^{n−m−1}_Γ(M,N) for n sufficiently large.
Since m was fixed, every sufficiently high degree occurs.
This proves (2).

The mechanism only needs the finite bound d on the old algebra
and the two qualitative assumptions. A single high first regular
Ext at the selected vertex can make the initial segment last
a long time. The eventual growth estimate does not bound that
initial segment.
