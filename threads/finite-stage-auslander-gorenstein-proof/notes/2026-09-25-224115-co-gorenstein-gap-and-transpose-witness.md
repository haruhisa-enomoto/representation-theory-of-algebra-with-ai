# Co-Gorensteinness on the Auslander stratum and the transpose witness

Date: 2026-09-25T22:41:15+09:00
Agent: codex
Status: proved/agent for the deductions below; disputed for the printed
proof of Beligiannis Corollary 6.21(1). Its mathematical assertion and
the full Auslander--Gorenstein conjecture remain open.

## 1. The correction

The previous version of homological-implications Claim 52 asserted the
fixed-algebra arrow

```text
CoGorConv(A) implies AGC(A).
```

Here CoGorConv(A) says that bilateral finite-module Co-Gorensteinness
implies Iwanaga--Gorensteinness, whereas AGC(A) says that the full
Auslander condition implies Iwanaga--Gorensteinness. The cited argument
used Beligiannis Corollary 6.21(1) to pass from the Auslander condition
to bilateral Co-Gorensteinness. That passage is not established by its
printed proof. In fact, either one of those Co-Gorenstein conclusions
under the Auslander condition is already equivalent to the desired
Iwanaga--Gorenstein conclusion.

The fixed arrow must therefore be withdrawn as a proved edge. This is
not a counterexample to that implication or to AGC. Section 4 gives its
exact logical strength. The separate implication CoGSym(A) implies
GSC(A) survives and is not changed.

## 2. An explicit transpose obstruction

Let A be an Artin algebra and M a nonzero finite right A-module with

```text
Ext_A^i(M,A)=0 for every i>=0.
```

Choose a finite-term projective resolution in each degree,

```text
... -> P_2 -> P_1 -> P_0 -> M -> 0,
```

and put P^*=Hom_A(P,A). Its dual is the exact left-projective complex

```text
0 -> P_0^* -> P_1^* -> P_2^* -> P_3^* -> ... .
```

Set X=coker(P_0^* -> P_1^*), a representative of Tr M. Then

```text
pd_(A^op) X = 1,
0 -> X -> P_2^* -> P_3^* -> ... is exact,
Ext_(A^op)^1(X,A) = M.
```

Indeed the first two dual projectives give a projective resolution of X
of length at most one. Applying Hom_(A^op)(-,A) to that resolution and
using evaluation on finite projectives gives

```text
Ext_(A^op)^1(X,A)
  = coker(P_1^{**} -> P_0^{**})
  = coker(P_1 -> P_0)
  = M.
```

Thus the dimension is exactly one. Exactness of the remaining dual
complex supplies the stated infinite projective coresolution of X.
All its terms and all its successive cokernels are finite modules.
No convergence or choice of compatible finite coresolutions is used.

Recall the finite-module definition: left-CoGor(A) means that every
finite left module admitting such a single infinite projective
coresolution is Gorenstein projective. Such a module has vanishing
positive Ext into A. The nonzero Ext group just computed shows that
left-CoGor(A) excludes M. Consequently

```text
left-CoGor(A) implies SNC_R(A),
right-CoGor(A) implies SNC_L(A).
```

These are opposite-side implications. The second is the first applied
to A^op. This also agrees with the finite-module content of Beligiannis
Corollary 6.16(2), but the argument here is independent of the disputed
Co-Gorenstein assertions later in that paper.

## 3. Exact collapse under the Auslander condition

Assume now that A satisfies the full Auslander condition. Then

```text
A is Iwanaga--Gorenstein
  iff right-CoGor(A)
  iff left-CoGor(A).
```

For the forward implications, let id(A_A)=d<infinity and let N have an
infinite projective coresolution. For each positive j, its first d
short exact sequences give

```text
Ext_A^j(N,A) = Ext_A^(j+d)(N_d,A) = 0.
```

The same applies to every subsequent cokernel in the coresolution.
Applying Hom_A(-,A) therefore keeps the entire coresolution exact;
splicing a projective resolution on the other side gives a totally
acyclic projective complex. Thus N is Gorenstein projective. The
argument over A^op proves the other side.

For the converse, left-CoGor gives SNC_R by Section 2 and hence finite
grade for every right simple. If g is the grade of S, minimality of the
regular injective coresolution makes I(S) a summand of I^g(A), so

```text
pd_A I(S) <= g < infinity.
```

There are finitely many simple types, so D(_A A) has finite right
projective dimension. Equivalently id(_A A) is finite. The established
Gorenstein-symmetry theorem on the Auslander stratum then gives finite
id(A_A) as well. This is the source-checked implication in
[homological-implications:7](../../homological-implications/CLAIMS.md#7-generalized-nakayama-implies-auslander--gorenstein),
with the duality sides written explicitly. Right-CoGor gives the same
conclusion by applying this argument to A^op.

In particular, if the conjecture failed, some right simple S would have
infinite grade, and its transpose would be an explicit kind of
obstruction: a left module of projective dimension one admitting an
infinite projective coresolution and having first regular Ext equal
to the simple S. The opposite construction exists as well. This is a
necessary consequence of hypothetical failure, not an actual example.

## 4. What the conditional predicates do and do not say

Write AC(A) for the full Auslander condition, IG(A) for actual
Iwanaga--Gorensteinness, and define

```text
AGC(A)       := AC(A) implies IG(A),
ACCoGor_R(A) := AC(A) implies right-CoGor(A),
ACCoGor_L(A) := AC(A) implies left-CoGor(A).
```

Section 3 proves, at the fixed algebra,

```text
AGC(A) iff ACCoGor_R(A) iff ACCoGor_L(A).
```

These equivalent-strength predicates provide no resolution. More
pointedly, Section 3 also proves

```text
AC(A) implies CoGSym(A),
AC(A) implies CoGorConv(A).
```

Under AC the two Co-Gorenstein properties are either both true, with
IG true, or both false. Their symmetry and the implication from their
conjunction to IG therefore hold in either case. It follows for every A
that

```text
[CoGorConv(A) implies AGC(A)] iff AGC(A).
```

To check this last equivalence, if AC is false then AGC and the displayed
implication are both true. If AC is true, CoGorConv is true by the
preceding paragraph, so the implication has exactly the truth value of
IG. Thus the withdrawn fixed arrow has precisely the strength of AGC,
not the status of an independently proved input to it.

The finite-module universal assertion CoGorConv_all is already refuted
in Claim 59. An implication from that false universal assertion is
vacuous; it does not repair the missing algebra-by-algebra proof or
justify retaining the old edge as mathematical leverage.

## 5. Audit of the printed proof and of the inherited record

Beligiannis, *The Homological Theory of Contravariantly Finite
Subcategories*, Communications in Algebra 28 (2000), 4547--4596,
Corollary 6.21(1), printed page 4592, claims that being k-Gorenstein
for every k implies bilateral Co-Gorensteinness and GNC. The preserved
page image was checked directly:
`references/derived/pages/beligiannis-homological-theory-2000/paper_p46.png`.
The reusable text is at lines 2364--2377 of
`references/derived/text/beligiannis-homological-theory-2000.txt`.

The printed argument identifies syzygies with transpose-torsionfree
modules and then concludes Co-Gorensteinness. Infinite
transpose-torsionfreeness concerns Ext^(>0)(Tr N,A); Co-Gorensteinness
needs Ext^(>0)(N,A) for modules with an infinite projective coresolution.
The passage between those two vanishings is missing. Section 2 shows
how a hypothetical regular-orthogonal module would produce an actual
infinite projective coresolution for which the second vanishing fails.
Thus this passage cannot be accepted as a routine definition change.

The related gap in Lemma 6.19(3) was already established in
[the August 6 audit](../../beligiannis-nakayama-audit/notes/2026-08-06-213926-lemma-619-gap-audit.md).
Kvamme--Marczinzik, *Co-Gorenstein algebras*, arXiv:1805.00274v2,
source `Co-Gorenstein_algebras.tex`, lines 254--262 explicitly leave
that assertion conjectural; lines 542--548 give the precise
Co-Gorenstein characterization used here. Lines 670--689 give the
finite-self-injective-dimension argument. The official arXiv history
was checked on this date and still lists v2 as current.

The older [implication source audit](../../homological-implications/notes/2026-07-21-040114-expanded-map-and-source-audit.md),
Section 35, accepted Corollary 6.21(1) in its argument for
CoGorConv(A) implies AGC(A). Its additional checks of extension closure
and of the infinite-syzygy convention do not supply the missing
same-module Ext vanishing. That paragraph and its claimed consequence
are corrected by this note. The historical file is preserved.

## Canonical implications

- Correct homological-implications Claim 52 and its two map panels,
  removing the unsupported CoGorConv-to-AGC edge and retaining the
  valid symmetry-to-GSC edge and exact conditional reformulations.
- Link this correction from the two affected ledgers and the focused
  Beligiannis audit. Do not change any owner direction or thread status.
- Retain the conjecture as open. The transpose construction is a
  concrete obstruction form for further proof work; no witness,
  counterexample, module computation, or data file is claimed.
