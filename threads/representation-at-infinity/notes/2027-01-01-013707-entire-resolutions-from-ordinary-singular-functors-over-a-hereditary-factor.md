# Entire resolutions from ordinary singular functors over a hereditary factor

Date: 2027-01-01T01:37:07+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Use the hypotheses and conventions of
[the finite-window theorem](2027-01-01-012459-ordinary-singular-functors-and-finite-windows-over-a-hereditary-factor.md).
Thus A=G⋉I, G has finite global dimension, I_a≃Q⊗ᴸ_R P
factors through a hereditary algebra, K=(P⊗ᴸ_G Q[a])^{⊗ᴸ_R u}
has positive steps in [1,d], and there is an ordinary
k-linear triangle functor T_A→T_B of right singularity
categories with thickly generating image. Write b_X(n) for
|Ω_B^n X| on finite left B-modules. Powers of K below use
derived tensor over R.

**Theorem.** Each of the following conditions suffices to
make the cutoff N_m in that theorem independent of m.

1. K is a direct sum of shifts of bimodules J such that for
   each summand either J is projective on the right, or
   Ext¹_R(J,J)=0 on the left.
2. All the right modules H_i(K^r), for all i and r≥0,
   belong to add(U) for one fixed finite right R-module U.

In particular for a hereditary base G, the first hypothesis
includes all I that are projective on either side. More
generally I can split as a bimodule sum of individually
rigid left modules and right-projective ones. The second
hypothesis includes every R of finite representation type.

In each case there are constants C,h independent of X and,
for each X, one finite left A-module W such that

    b_X(n+h) ≤ C |Ω_A^n W|,       |Ω_A^n W| ≤ C b_X(n)      (n≥0).       (1)

This is the entire-resolution comparison of
[the enhanced theorem](2026-12-24-061719-what-the-enhanced-left-singularity-category-remembers-about-all-right-resolutions.md)
under the stated extra conditions on the source. It works
over arbitrary fields.

## 1. Two ways to eliminate the changing cutoff

We use the array-valued homological functor H_n on bounded
right R-complexes of §3 in the finite-window proof. Its
values Z_n=H_n(R) are finite left R-modules at each position
on a common tail in n, uniformly over X. Put
T_i Y=H_i(K⊗ᴸ_R Y) for left modules Y. By equations (7)–(9)
there, each fixed matrix of elements of R has equal rank on

    Z_n,                  ⨁_{i=1}^d T_i Z_{n−i}                         (2)

on a common tail depending on that matrix. Our task is to
obtain one cutoff for all iterations needed in (12) there.

Under the first condition there is in fact an isomorphism
between the modules in (2) at every position on a common tail.
Indeed the fixed isomorphism H_n(R)≃H_n(K) respects the left
actions. For each bimodule summand J shifted by b use the
presentation formula (8) there at index m=n−b,

    0 → J⊗_R Z_m → H_m(J) → Tor₁^R(J,Z_{m−1}) → 0.

This is natural for the left multiplications on J. The finite
multiplication table and the finitely many sequences suffice
to make these actual exact sequences of left modules at every
position on a common tail. For right-projective J the last
term is zero. Otherwise it embeds as a left module in some
J^p by resolving Z_{m−1} on the left. The first term is a
quotient of some J^q. By heredity and Ext¹_R(J,J)=0,
Ext¹ from any such submodule to any such quotient vanishes,
by the two long exact sequences. Hence all the displayed
sequences split as left modules. Taking their direct sum gives
the assertion. Consequently (10) of the cited proof holds
for all words simultaneously by additivity.

For the second condition use the functions

    c_{r,a}(Y)=|H_a(K^r⊗ᴸ_R Y)|.

For fixed r,a this is the sum of |T_w Y| over all words w
of length r and weight a, by splitting the intermediate left
complexes into shifted modules. On the other hand, by splitting
the right complex K^r it is a sum of dimensions of tensors
and first Tor groups with indecomposable summands of U. The
latter dimensions are determined by ranks of a fixed finite
list of matrices, by taking length-one projective resolutions.
Projective terms can be written as idempotent images in free
modules. Thus (2) gives

    c_{r,a}(Z_n)=∑_{i=1}^d c_{r,a}(T_i Z_{n−i})                            (3)

with one common cutoff for **all** r,a, regardless of the
multiplicities in the sums.

The expansion in (12) there is valid with just these summed
equalities. Indeed start at an index t and peel off successive
letters, stopping on first reaching an index at most s, for
some fixed s≤t. At step r all words of weight a with t−a>s
are still active, since the indices decrease strictly.
Group those words together. Their total is c_{r,a}(Z_{t−a})
and (3) expands exactly that group by the next letter. Retain
the stopped terms individually. Each expansion is finite
and valid for every depth provided s is above the common
cutoff. Stopping at l gives the lower bound in (12) by keeping
the paths hitting l exactly. Stopping at l+d−1 gives the
upper bound since all paths end in the strip l through l+d−1,
starting at t≥l. If t is in the strip the empty path suffices.

## 2. Realization

Put L(Y)=Q⊗ᴸ_R Y inflated to A and take M(Y) from the fixed
high cokernel of its minimal projective resolution as in §5
of the cited proof. There the module

    W=⨁_{j=0}^{d−1} M(Z_{l+j})

depends on the starting index l and the row X. The only
window-dependent cutoff in that proof is in (12). With the
common cutoff just proved, choose the starting point n₀
once for all and l=n₀+2t₁+t in its notation. Its (15) and
then (2) now hold for all k≥0 with the same W. Thus for fixed
C₀,h₀ we have

    b_X(n₀+k+h₀) ≤ C₀ |Ω_A^k W|,       |Ω_A^k W| ≤ C₀ b_X(n₀+k).

Use b_X(n₀+k)≤|B|^{n₀} b_X(k) to obtain (1).
