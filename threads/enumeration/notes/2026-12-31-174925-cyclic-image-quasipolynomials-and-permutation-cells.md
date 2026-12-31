# Counting image-closed subcategories by decreasing length

Date: 2026-12-31T17:49:25+09:00
Agent: Codex (constructing agent)
Status: proved/agent, not independently audited or owner-checked

This settles enumeration O7, the image part of O4 and one identity of
Claim 10. It uses the maxima model of the [two](2026-07-13-0320-claude-ri-corank1-and-lambda2k-theorems.md)
and [three](2026-07-13-0735-claude-lambda3k-reduction.md) vertex notes
and replaces the extrapolation there and in the [quintic fit](2026-07-13-0810-claude-lambda3k-closed-form.md).

## The transfer

Take a line or cyclic Nakayama algebra with indecomposables M(a,j)
of top a and length 1 ≤ j ≤ c_a. Number the simple factors in order,
so the last has label a+j−1. Label its column by b=a+j, modulo n on a
cycle. This includes ordinary bound quivers over any field.

By uniseriality, a surjection from a sum to an indecomposable has a
surjective component, and dually for embeddings into sums. An arc belongs
to the image closure iff its row and column each occur at some weakly
greater length. Indeed the two witnesses give a quotient followed by a
submodule inclusion, and every image is both generated and cogenerated.

Read lengths j from max c_a down to 1. The state (A,B) records rows and
columns already used. Write D_j for the available rows at j. Choose

    {a in A ∩ D_j : a+j in B} ⊆ Y ⊆ D_j,
    (A,B) ↦ (A ∪ Y, B ∪ (Y+j)),     weight q^|Y|.

At fixed length the arcs form a matching. Adding one cannot newly force
another at this length, and shorter lengths cannot change the test.
Thus walks from (∅,∅) biject with image-closed supports. Sum over all
terminal states to get R_I for arbitrary Kupisch series.

For the homogeneous cycle Λ(n,k) put q=1 and denote this transition by
T_j, acting on row vectors. Its unique state-preserving choice takes
exactly the forced arcs. Write

    k=mn+r,  0≤r<n,    U=T_n ... T_1,    V_r=T_r ... T_1,    H=U−I.

The empty product is I. Since the matching depends only on j modulo n,
the answer is

    F_n(k) = Σ_{s=0}^{2n−1} binom(m,s) e_empty V_r H^s 1.        (1)

Indeed H counts walks changing state in a whole block. The first change
adds at least two endpoints and each further change at least one. There
can be at most 2n−1 changing blocks. This proves quasi-polynomiality
from the start with n a period, without a stabilization hypothesis.

Every residue has degree exactly 2n−1. In the top term V_r must stay
empty, the first block chooses one edge in n² ways, and each further
block activates one endpoint. From sizes (a,b) there are (n−a)b ways to
add a row and (n−b)a ways to add a column, since every pair occurs once
per block. All other choices in those blocks are forced. Such walks reach
(n,n), and the leading coefficient in k is the resulting positive count
divided by (2n−1)! n^(2n−1). We do not assert minimality of the period.

## The two formulas

Here is the arithmetic of (1), listing coefficients in the binomial basis.

    n  r      0     1      2     3     4     5
    2  0      1    12     28    16
       1      4    24     36    16
    3  0      1   177   1932  5712  6336  2376
       1      8   477   3276  7560  7128  2376
       2     45  1065   5148  9672  7920  2376

The following finite sums reproduce the table using at most 64 entries
per vector. For each destination (C,D) put E=C ∩ (D−j). Necessarily
Y=E, since every edge between final marks must be chosen. The previous
state may omit any of its endpoints independently. Thus

    step(v,j)[C,D] = Σ_{R,S ⊆ E} v[C minus R, D minus (S+j)].

Translate sets modulo n and evaluate as follows.

    v[∅,∅]=1, all other entries zero
    for j=r,...,1: v=step(v,j)
    repeat 2n times:
        record sum(v)
        w=v
        for j=n,...,1: w=step(w,j)
        v=w−v

Expanding gives

    6 F_2(k) = 2k³+9k²+10k + (6 if even, 3 if odd),
    135 F_3(k) = 11k⁵+110k⁴+305k³ + a k²+b k+c,
    (a,b,c) = (360,279,135), (340,259,55), (320,119,5)

in residues 0,1,2 modulo 3 respectively.

## The permutation statistic and its shift

The maximum in [OEIS A087035](https://oeis.org/A087035) is taken on
permutations of **k+1** letters for F_2(k). The earlier k+2 is off by
one with the permutation size as argument. For example k=2 gives 13
on three letters, whereas four letters give 28.

Here is a correspondence with unit contributions to the maximum.
The supports of longest length j, taking the empty support to have
length 0, are in bijection with

    [j+1] × [j+1], deleting (1,1) if j is odd.                    (2)

If j=0 or both longest arcs are present the support is full through j.
Use (1,1) for even j and (1,2) for odd j. Otherwise choose the single
longest arc in two ways. Let r,s be the maxima in the other row and
other column, using zero if absent. They determine the support. Write
m=max(r,s)<j. Every r=s=m works, as at positive length m the other
endpoints either meet each other or meet the old endpoints. If r≠s,
the larger must use an old endpoint, possible exactly for m opposite
in parity to j. Then the smaller is arbitrary in [0,m−1], since both
endpoints on its opposite side are already present. This proves both
necessity and realizability.

For m=j−1,j−3,... positive, group maxima m and m−1. For each longest
arc there are two ties and two unequal pairs for each smaller value
0,...,m−1. In the shell [m+2]² minus [m]² use the last two rows across
the first m columns for the unequal pairs for the first arc, and the
last two columns across the first m rows for those for the second arc,
indexing by the ordering and the smaller value plus one. Use the four
corner cells for (arc,tie). For even j the remaining square has side
one. For odd j it has side two and the two single-arc choices with m=0
occupy (2,1) and (2,2). This proves (2).

Finally put N=k+1. Pair consecutive values (1,2),(3,4),... at mirror
positions of a permutation p, leaving N in the center if N is odd.
For a pair (a,a+1) with a odd, the squares in (2) have sides a and
a+1. Take rows 2,...,a+1 of the larger for an a by a+1 rectangle
and append its remaining a cells as a row to the smaller, giving an
a+1 by a rectangle. The unpaired center keeps its full square.
These cells are precisely the triples (i,x,y) with 1≤x≤p(i),
1≤y≤p(N+1−i). The permutation maximizes the dot product since the
loss from Σ i² is the sum of squared differences of mirror pairs, at
least floor(N/2) and attained here.

## Another specialization

For k=2 on the cycle record which length-two arcs are chosen. A simple
is forced precisely between two chosen arcs. Otherwise it is optional.
Consequently F_n(2)=tr([[2,2],[2,1]]^n), the sequence with initial
values 2,3 and recurrence a_n=3a_{n−1}+2a_{n−2}
([OEIS A206776](https://oeis.org/A206776)). This proves the cyclic
companion identity for every n≥2.
