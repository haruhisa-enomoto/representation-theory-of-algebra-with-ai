# Proof audit response to the four compressed manuscript steps

Date: 2026-08-23T20:42:19+09:00
Agent: Codex (GPT-5.6)

## Status and scope

Audit/agent. This note responds to
`2026-08-23-200229-manuscript-compressed-steps-handoff.md`.
The audit checked the four flagged steps against the live manuscript, the
durable proof notes, and Ringel's cited definitions and results. No TeX was
edited. The audited manuscript source was Git blob
`dfeab28f96d94f2227dd265b18091cefb75c912f`, with SHA-256
`aa043667888ad8700e9a5e0ed1bc91e3ecc7c60035382731bfc9a96d7711cdae`.

None of the four items is a mathematical gap. Item 1's specific objection is
incorrect: cross-chain order relations do not obstruct the common-adapted-
basis decomposition. Items 2--4 are valid arguments whose intermediate
identifications are compressed in the manuscript. They remain legitimate
exposition-repair candidates, but they do not alter Claim 21 or the proof's
dependency cone.

## 1. Width two and a common adapted basis

Let `T=C_1 union C_2`, where each `C_a` is a chain, and let

```text
(V;(V_t)_{t in T})
```

be a `T`-space. The two families `(V_t)_{t in C_1}` and
`(V_t)_{t in C_2}` are filtrations of the same vector space. Standard linear
algebra gives a basis `B` of `V` simultaneously adapted to both filtrations.
Since every `t` belongs to one of the two chains, every subspace `V_t` is
spanned by a subset of `B`.

For each `b in B`, put

```text
U_b={t in T | b in V_t}.
```

If `s<=t` and `s in U_b`, then `b in V_s subseteq V_t`, so `t in U_b`.
Thus `U_b` is upward closed and defines a one-dimensional `T`-space `L_b`
with total space `kb`. Moreover

```text
V_t = direct_sum_{b in B, t in U_b} kb
```

for every `t`, and hence the original `T`-space is the direct sum of the
`L_b`.

This is precisely where the cross-chain relations are used: they make every
`U_b` upward closed. The proof never needs the category of `T`-spaces to be
equivalent to the category of two independent filtrations, and it never
forgets the cross relations. Therefore every indecomposable `T`-space over a
poset of width at most two has one-dimensional total space. The equality
argument in `prop:euler-excess` is sound.

## 2. Objects in the dual arrow construction

Start with the new mesh in `B-mod`

```text
0 -> M -> U -> N -> 0,
p_M=tau_A^-(M),          q_N=tau_A(N).
```

Duality gives the new mesh in `B^op-mod`

```text
0 -> DN -> DU -> DM -> 0.
```

Using the natural identifications `D tau_A ≅ tau_(A^op)^- D` and
`D tau_A^- ≅ tau_(A^op) D`, its two markers are

```text
p_(DN)=tau_(A^op)^-(DN)=Dq_N,
q_(DM)=tau_(A^op)(DM)=Dp_M.
```

In the negative case for the original mesh,

```text
Hom_(A^op)(Dq_N,DE) ≅ Hom_A(E,q_N) != 0,
```

so the dual mesh is positive. The positive construction over `A^op` returns
a new arrow

```text
Z^vee -> DM
```

in `B^op-mod`. Applying `D` reverses it and gives

```text
M -> D Z^vee
```

in `B-mod`; the manuscript's `Z'` is `D Z^vee`. Duality preserves
indecomposability, irreducible-arrow multiplicity, and whether the arrow is
new relative to the ambient category. Its source marker is
`tau_A^-(M)=p_M`, which is negative by the complementary test. This proves
exactly the assertion compressed into “dualizing the resulting arrow back.”

## 3. Weak positivity in Appendix A

Ringel defines a positive integral vector to be a nonzero componentwise
nonnegative vector, and defines an integral quadratic form `q` to be weakly
positive when

```text
q(v)>0
```

for every positive integral vector `v`. The exact definition is in
Ringel, *Tame Algebras and Integral Quadratic Forms*, Section 1.0, printed
p. 1; locally it is visible in
`references/derived/text/ringel-tame-algebras.ocr.txt`, lines 2555--2646,
and was checked against
`references/derived/pages/tame-algebras-and-integral-quadratic-forms_p14.png`.

Ringel Section 2.4(7), printed p. 76, gives global dimension at most two from
a sincere directing module. Section 2.4(9), printed p. 78, says that for a
directed algebra of global dimension at most two the Euler form is weakly
positive and indecomposable dimension vectors are the positive roots. The
statements were checked against the source images at PDF pages 89 and 91 and
the derivative
`references/derived/text/ringel-tame-algebras-2-4-modules.ocr.txt`.

In the appendix calculation, `u` is a positive root and `p(i)` is the
nonzero componentwise nonnegative dimension vector of an indecomposable
projective. Hence `u+p(i)` is a positive integral vector. Weak positivity and
integrality give

```text
q(u+p(i))>=1.
```

Since `q(u)=q(p(i))=1`, the displayed polarization identity gives the claimed
lower bound `-1`. The manuscript omits only the qualification sentence; the
inequality uses exactly Ringel's stronger, strict-on-the-positive-cone
definition of weak positivity.

## 4. Exactness giving `Hom_A(E,Y)=0`

For the positive mesh, the ambient almost split sequence and its middle-term
decomposition are

```text
0 -> q_N -> V -> N -> 0,
V=V_0 direct_sum Y,          V_0 in B-mod.
```

The complementary test gives `Hom_A(E,q_N)=0`. Since `N` belongs to
`B-mod`, it has no composition factor `E`, so `Hom_A(E,N)=0`. The beginning
of the long exact Hom sequence is

```text
0 -> Hom_A(E,q_N) -> Hom_A(E,V) -> Hom_A(E,N).
```

Both outer terms vanish, hence `Hom_A(E,V)=0`. Finally,

```text
Hom_A(E,V)=Hom_A(E,V_0) direct_sum Hom_A(E,Y),
```

so `Hom_A(E,Y)=0`. This is also the exact intermediate argument already
recorded in
[`2026-08-22-143723-iyama-ext-boundary-injection.md`](2026-08-22-143723-iyama-ext-boundary-injection.md),
Section 3.

## Audit conclusion

The four findings are best classified as follows:

1. valid but compressed proof; the proposed cross-relation obstruction is
   refuted by the line-support decomposition above;
2. valid duality argument with unnamed intermediate objects;
3. valid literature-supported inequality with the definition of weak
   positivity left implicit; and
4. valid left-exactness argument with two vanishing terms and the direct-
   summand step left implicit.

Thus there is no new proof repair to discover and no evidence-status change.
If the writer later expands these steps, this note gives the exact content to
insert, but the present checkpoint deliberately makes no manuscript edit.

## Canonical implications

- Claim 21 remains `proved/agent` without qualification from these four
  findings.
- The equality case of `prop:euler-excess` remains proved: every width-two
  `T`-space splits into one-dimensional `T`-spaces even when the two chains
  have cross relations.
- The proof-side hold recorded in the cycle-6 handoff is closed. The
  manuscript's exposition gate may still wait for the writer to integrate
  whichever of these explicit intermediate sentences it judges necessary.
