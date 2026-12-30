Date: 2026-09-07T11:32:34+09:00
Agent: Codex

# Elementary replacements for the exceptional mesh calculations

Status: proved/agent

Two arguments replace all three exceptional literature inputs in the
[general normalization proof](2026-09-07-111310-general-periodic-mesh-normalization.md).
A cyclic-word reduction gives the required E7/E8 correction bounds.
A quadratic-presentation inequality gives a nonzero length-sixteen return
at every E7 vertex. Neither argument uses a cohomology table, a socle
basis, a Hilbert-series formula for preprojective algebras, or a computer
calculation.

## 1. Trace spaces for the exceptional stars

Let `P=Π(E_n)` with `n=7,8`. Orient its three arms away from the
branching vertex. Write `x,y,z` for the length-two returns along the
long, medium, and short arms. Put `m=4` for E7 and `m=5` for E8.
The relations at the center and along the arms give

```text
x+y+z=0,       x^m=y³=z²=0.
```

Every positive ordinary trace class of `P` is represented by a word
in these returns. Indeed, replacing an arm peak by the opposite
backtrack decreases its depth until the path meets the center; cyclic
rotation then moves its base to the center. Repetition expresses it as
a word in the three returns. Moreover every positive power of an
individual return has zero trace: cyclic rotation transports that power
down its arm until the endpoint relation kills it. This is the arm
argument of the [Dynkin orbit proof](2026-09-07-104547-dynkin-orbit-mesh-vanishing.md),
Section 4, and involves no division by the exponent.

Define

```text
R_m = k⟨x,y⟩/(x^m, y³, (x+y)²),
T_m = R_m / ([R_m,R_m] + span{x^q,y^q,(x+y)^q : q≥1}).
```

Brackets below mean classes in this vector-space quotient; it is not
an algebra quotient by commutators. The preceding argument gives a
surjection from its positive part onto the positive ordinary trace of
`P`. Only this surjection is needed. Word degree in `x,y` is half
the path length in `P`.

Assume `2∈k×`. We will prove

```text
(T_5)_+ is spanned by [yx²], [yx⁴], [(yx³)(yx⁴)],
                with 3[yx²]=5[yx⁴]=3[(yx³)(yx⁴)]=0.       (1)
```

Since `R_4` is a quotient of `R_5`, the map `T_5→T_4` is onto.
The last two displayed representatives contain `x⁴`, so vanish in
`T_4`. Thus its positive part is spanned by `[yx²]`, annihilated
by three. This proves the desired E7 bound once (1) is established.

## 2. Three identities and cyclic reduction

Work first in `R_5`, without assuming any characteristic restriction.
The defining relations give

```text
y²     = −yx−xy−x²,                                      (2)
yxy    = xyx+x³,                                         (3)
yx²y   = −yx³−xyx²−x²yx−x³y−2x⁴.                        (4)
```

For (3), expand `y³=y(y²)` using (2), and then substitute for `y²x`.
For (4), reduce the word `y²xy` first as `(y²)xy`, and then as
`y(yxy)`, using (2) and (3). Finally, reducing `(yxy)x²y` and
`yx(yx²y)` in these two ways gives

```text
F := yx³yx + yx⁴y + xyx³y − x²yx³ − x³yx² = 0.           (5)
```

More explicitly the first expression is `xyx³y+x⁵y`, while the
second reduces to
`−yx⁵+x²yx³+x³yx²+x⁶−yx³yx−yx⁴y`.
Terms containing `x⁵` vanish, proving (5). These are identities of
elements of the algebra, so may be multiplied by arbitrary words.

In a cyclic word with at least two occurrences of `y`, record the
numbers of `x` letters between successive `y` letters as its gaps.
If any gap is zero, one, or two, rotate to that gap and use (2), (3),
or (4). Each resulting term has fewer `y` letters. Induction therefore
expresses every trace class as a combination of pure powers of `x`,
words with one `y`, and cyclic words all of whose gaps are at least
three. Since `x⁵=0`, the latter have only gaps three and four.
Write

```text
a=yx³,       b=yx⁴,       c=yx².
```

They are precisely cyclic words in `a,b`. This is a spanning
reduction, not an assertion that these words are independent.

We will also need the following direct consequence of (4): a cyclic
word with a gap two whose two neighboring gaps are at least three
has zero class. Rotate it to

```text
[yx²y x^q U x^p],       p,q≥3,
```

where `U` contains the remaining `y` letters. Inserting (4), the
terms starting `yx^(q+3)`, `xyx^(q+2)`, and `x^(q+4)` vanish by
`x⁵=0`. In the other two terms, rotating the initial `x²` or `x³`
to the end produces `x^(p+2)` or `x^(p+3)`, so their traces also
vanish. We use this assertion only for words with at least three `y`
letters, where the two neighboring gaps are distinct positions.

## 3. All cyclic words in the two remaining blocks

Let `W` be a nonempty word in `a,b`. Multiplying (5) by `x²W`
and taking traces gives

```text
[a²W] + [bcW] + [xacW] − [x³bW] = 0.                    (6)
```

The second term has a gap two between gaps at least three and is zero.
For the third, rotate its initial `x` to the end. It is zero if the
last block of `W` is `b`; otherwise that last block becomes `b`,
and the same gap-two argument applies. The last term vanishes after
rotating its initial `x³` to the end. Hence

```text
[a²W]=0 for every nonempty W.                            (7)
```

For empty `W`, the same multiplication gives `2[a²]+[bc]=0`:
the third term in (6) rotates to `a²`, and the last is zero.
Furthermore `[bc]=[yx²yx⁴]=0`, by (4) multiplied by `x⁴` and
cyclic rotation of its remaining term `x³yx⁴`. Consequently

```text
2[a²]=0.                                                (8)
```

Next multiply (5) by `x³W`. Its trace is

```text
[abW]+[baW]+[xaaW]=0.                                   (9)
```

If `W` is nonempty, rotate the initial `x` in the third term to
the end. It either vanishes by `x⁵=0`, or becomes a word covered
by (7). Thus

```text
[abW]=−[baW] for nonempty W.                             (10)
```

For empty `W`, all three terms in (9) rotate to `ab`, yielding
`3[ab]=0`. Finally, multiply (5) by `x⁴b^r`, `r≥0`. Only two
terms survive before taking traces, namely `b^(r+2)` and
`xab^(r+1)`. The latter has zero trace on rotating its initial `x`
to its terminal `x⁴`. Therefore

```text
[b^q]=0 for q≥2.                                        (11)
```

These identities handle words of every length. A word of at least
three blocks containing at least two `a` blocks can use (10) to
bring two of them together, and then vanishes by (7). A word with
exactly one `a` and at least two `b` blocks rotates to `ab^r`,
`r≥2`; (10) and ordinary cyclicity imply `2[ab^r]=0`. Pure powers
of `b` are covered by (11). The remaining two-block classes are
`[a²]`, `[ab]`, and `[b²]`, covered by (8), (9), and (11).
After inverting two, only the one-block classes and `[ab]` can remain.

For completeness, the words with one `y` have the following bounds.
Set `t_j=[yx^j]`. Pure arm powers have zero trace. Equation (2)
gives `2t_1=0`. Comparing the trace of (3) with (2) multiplied
by `x` gives `3t_2=0`. Comparing the trace of (4) with (2)
multiplied by `x²` gives `2t_3=0`. Finally the trace of (4)
multiplied by `x` has left side `t_4`, using (3), and right side
`−4t_4`, so `5t_4=0`. Also `t_0=[y]=0` and `t_j=0` for `j≥5`.
Together with the block reduction, these prove (1).

In path degrees, the resulting upper bounds are exactly

```text
E7: degree 6, annihilated by 3;
E8: degrees 6 and 18, annihilated by 3,
    degree 10, annihilated by 5.
```

No nonvanishing assertion about these trace classes is needed.
The proof neither enumerates a basis nor assumes a degree cutoff.

## 4. A matrix lower bound for quadratic mesh presentations

Let `Δ` be any finite simple graph, `P=Π(Δ)`, and let `M` be
its adjacency matrix. Put

```text
H_ij(t) = Σ_(d≥0) dim_k(e_i P_d e_j) t^d,
U_0=I,       U_1=M,       U_(d+1)=M U_d−U_(d−1).
```

These formal series make sense without assuming finite-dimensionality
of `P`. If `U_0,…,U_N` are entrywise nonnegative, then

```text
H_N ≥ U_N entrywise.                                    (12)
```

To prove this, put `P_i=e_iP` and use the quadratic presentation of each
right projective.
The exact sequence is

```text
P_i shifted by 2 → ⊕_(j adjacent to i) P_j shifted by 1
                → P_i → S_i → 0.
```

The arrow-prefix map generates the radical. Its kernel is generated
by the single defining relation at `i`: in a contextual relation
with nonempty initial context, stripping the first arrow leaves an
element of the defining ideal; an empty initial context gives that
relation at `i`. This proves exactness at the middle term without
claiming injectivity on the left.

Let `K(t)` collect the graded dimensions of the kernels of these
leftmost maps, including their shifts. Taking graded dimensions gives

```text
(I−tM+t²I)H(t)=I+K(t),
H(t)=(Σ_(d≥0) U_d t^d)(I+K(t)).
```

All coefficients of `K` are nonnegative integers. The coefficient
of degree `N` proves (12). This is a presentation inequality;
no exact Hilbert series or preprojective cohomology theorem is used.

## 5. The E7 matrix calculation

Draw E7 as a star with arm lengths `1,2,3`. Order the even-distance
vertices from its center as `(o,v₂,w₂)` and the odd-distance vertices
as `(u₁,v₁,w₁,w₃)`. Then

```text
M = [ 0  B ],       B = [ 1 1 1 0 ],
    [ Bᵀ 0 ]           [ 0 1 0 0 ]
                       [ 0 0 1 1 ]

S=BBᵀ = [ 3 1 1 ],    T=BᵀB = [ 1 1 1 0 ].
        [ 1 1 0 ]              [ 1 2 1 0 ]
        [ 1 0 2 ]              [ 1 1 2 1 ]
                               [ 0 0 1 1 ]
```

The characteristic polynomial of `S`, from its displayed determinant,
is `f(X)=X³−6X²+9X−3`. Thus `f(S)=0`. Put
`w=(−1,0,1,−1)ᵀ`. Since `ker B` is spanned by `w`, `wᵀw=3`,
and `T` is real symmetric, one also has `f(T)=−wwᵀ` and
`Tf(T)=0`. These are integer-matrix identities; this calculation is
not performed in the coefficient field `k`.

Write `U_(2j)=diag(F_j(S),F_j(T))`. The recurrence gives

```text
F_0(X)=I,
F_1(X)=X−I,
F_2(X)=X²−3X+I,
F_3(S)=F_2(S)+I,       F_3(T)=F_2(T)+I−wwᵀ,
F_4(S)=2(S−I),         F_4(T)=2(T−I)+wwᵀ.
```

All these matrices are entrywise nonnegative. Beyond `S−I` and
`T−I`, which can be read off above, the only checks needed are

```text
F_2(S) = [ 3 1 2 ],
         [ 1 0 1 ]
         [ 2 1 0 ]

F_2(T) = [ 1 1 1 1 ],  F_3(T) = [ 1 1 2 0 ],  F_4(T) = [ 1 2 1 1 ].
         [ 1 1 2 1 ]           [ 1 2 2 1 ]           [ 2 2 2 0 ]
         [ 1 2 2 0 ]           [ 2 2 2 1 ]           [ 1 2 3 1 ]
         [ 1 1 0 0 ]           [ 0 1 1 0 ]           [ 1 0 1 1 ]
```

The upper right blocks of `U_1,U_3,U_5,U_7` are respectively

```text
B,       (S−2I)B,       (S²−4S+3I)B,       (S−I)B.
```

The last formula uses `f(S)=0`. They are nonnegative because

```text
(S−2I)B = [ 1 2 2 1 ],       S²−4S+3I = [ 2 0 1 ].
          [ 1 0 1 0 ]                       [ 0 1 1 ]
          [ 1 1 1 0 ]                       [ 1 1 0 ]
```

Their lower left blocks are transposes. We have proved `U_d≥0`
for `0≤d≤8`. Finally `U_9=M U_8−U_7=U_7`: its upper right
block is `(2(S−I)−(S−I))B=(S−I)B`, and its lower block is
the transpose. The recurrence is reversible, so this equality reflects
the sequence around degree eight:

```text
U_(8+j)=U_(8−j) for 0≤j≤8.
```

In particular `U_0,…,U_16` are nonnegative and `U_16=I`.
Applying (12) proves

```text
dim_k e_i Π(E7)_16 e_i ≥ 1 for every vertex i,            (13)
```

over every field. A nonzero space spanned by length-sixteen paths
contains a nonzero such path. This is exactly the return-path
nonvanishing needed for normalization. No claim about its being a
socle basis, the exact dimension, or higher radical layers is required.

## 6. Transport back to periodic mesh correction

For the pure translation model `C_s(Δ)` a defect row of path length
`d≥3` exists only if `d` is even and `s|(d/2−1)`. In that degree,
signed rotation and sheet lifting identify its correction cokernel
with the ordinary degree-`d` trace quotient of `Π(Δ)`; a surjection
is sufficient for the argument. The path-level proof, including mesh
relations, is Section 3 of the
[pure translation note](2026-09-07-102132-pure-translation-mesh-normalization.md)
or the untwisted specialization of Section 3 of the Dynkin orbit note.
We use the path proof only, not its identification with Koszul cohomology
or the following literature table.

For E7, Section 3 permits only `d=6` in characteristic three, hence
only periods `s=1,2`. For E8 the possibilities are `d=6,18` in
characteristic three and `d=10` in characteristic five. Their possible
periods are respectively divisors of `2,8,4`.

The explicit degree-four D4 calculation in the pure translation note,
Section 5, gives a nonzero radical endomorphism at every vertex of
`C_s(D4)` for `s=1,2`. All E types have this induced deletion
quotient, so the hypothesis that every nonempty deletion quotient has
a brick excludes these periods.

For `s=4,8`, a length-sixteen E7 return from (13) has height eight
and therefore lifts to an endomorphism in every sheet of `C_s(E7)`.
It remains nonzero: at a fixed starting sheet, homogeneous path spaces
and contextual relations are identified with their preprojective
counterparts by unique lifting. In the finite-dimensional deletion
quotient these positive-degree elements are radical. Deleting the outer
vertex of the longest E8 arm gives E7, so its brickless quotient
excludes `s=4,8` as well. Arbitrary nonzero scalar coefficients are
handled by the already proved rescaling. E7 and E8 have no nontrivial
tree automorphisms, so no additional twisted sector remains here.

This excludes every possible positive exceptional correction degree,
in every characteristic different from two. The general structural,
localization, realization, and filtered-correction arguments therefore
apply unchanged, with all three exceptional literature dependencies removed.

## 7. Provenance and completion audit

For ideas, this investigation consulted Travis Schedler,
*Zeroth Hochschild homology of preprojective algebras over the integers*,
[arXiv:0704.3278v3](https://arxiv.org/abs/0704.3278v3), source
`references/items/arxiv/0704.3278v3/source/theorem-a2-3.tex`.
The star presentation is at lines 5703–5714; related word relations
for affine E8 occur at lines 5870–5886. The Dynkin trace result at
lines 6105–6146 and its proof at lines 6230–6241 use additional finite
calculations. They are not inputs here: (2)–(5) are derived explicitly,
and the cyclic induction proves the required upper bound in all degrees.

The three replaced inputs and their replacement evidence are:

| Former input | Replacement |
| --- | --- |
| E7 positive correction weights | The quotient `T_5→T_4` and Sections 1–3 |
| E8 positive correction weights | The all-length cyclic reduction in Sections 2–3 |
| E7 socle returns of length sixteen | The presentation lower bound and integer matrices in Sections 4–5 |

The correction weights remain path lengths, not internal deformation
degrees. Only upper bounds on the trace spaces and lower bounds on
the return spaces are used. Division by three or five never occurs;
those characteristics are handled by the forbidden-period argument.
The sole field division in the trace argument is by two. The integer
matrix argument is valid independently of the field characteristic.

No algebra computation was executed. The mathematical verification is
the displayed identity derivations, cyclic reduction, matrix recurrence,
and the period check of Section 6. The accepted AR and Iyama inputs in
the general theorem remain precisely those already audited there.

## Canonical implications

The general mesh-normalization theorem is now proved/agent with elementary
arguments replacing every exceptional cohomology and socle calculation.
This completes the program's exceptional-input goal. The remaining
program task is to pass from the normalized graded projective corner
to the normed multiplicative basis, and audit the resulting complete
proof and its actual length. The manuscript is not revised here.
