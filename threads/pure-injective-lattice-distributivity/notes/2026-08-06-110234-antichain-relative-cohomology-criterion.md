# Perfect antichain modules via relative simplex cohomology

Date: 2026-08-06T11:02:34+09:00
Agent: Codex (GPT-5)

## Question and setup

Gottesman--Klász--Kleinau--Marczinzik ask when an antichain module over the
incidence algebra of a finite lattice is perfect
(arXiv:2511.03385v2, TeX lines 253--263). Their Boolean criterion answers the
question when the canonical antichain resolution is minimal. The following
criterion removes that hypothesis, at the cost of expressing the answer in
simplicial cohomology.

Let `L` be a finite lattice with minimum `m`, let `A=KL`, and use right
modules. For a nonempty antichain `C` not containing `m`, write

```text
M_C = P(m)/N_C.
```

For `y>m`, define the non-dominating complex

```text
K_y(C) = {S subseteq C : y is not <= join S}.
```

This is an abstract simplicial complex: if `y` is not below `join S`, it is
not below the join of any subset of `S`. Cohomology below is reduced
cohomology over the coefficient field `K`, including degree `-1`.

## Theorem

For every `y>m` and every `i>=1`, there is a natural vector-space
isomorphism

```text
Ext_A^i(M_C,P(y)) = reduced-H^{i-2}(K_y(C);K).                 (1)
```

Moreover `Ext_A^i(M_C,P(m))=0` for all `i>=0`, and
`Hom_A(M_C,A)=0`.

Define

```text
D_C(K) = {i>=1 : reduced-H^{i-2}(K_y(C);K) != 0 for some y>m}.
```

Then `D_C(K)` is nonempty and

```text
grade M_C = min D_C(K),       pd M_C = max D_C(K).             (2)
```

Consequently

```text
M_C is perfect  iff  D_C(K) is a singleton.                   (3)
```

Equivalently, all nonzero reduced cohomology groups of all the complexes
`K_y(C)` must be concentrated in one common dimension. This is an exact
field-sensitive combinatorial criterion for every nonzero antichain module,
whether or not its canonical resolution is minimal.

The excluded edge cases are immediate: `C` empty gives the projective module
`P(m)`, while `C={m}` gives the zero module.

## Proof

Iyama--Marczinzik's canonical resolution, recalled in
arXiv:2511.03385v2, TeX lines 300--310, is

```text
0 -> P_|C| -> ... -> P_1 -> P_0 -> M_C -> 0,
P_r = direct-sum_{S subseteq C, |S|=r} P(join S),
```

with the alternating simplex boundary. For right incidence-algebra modules,

```text
Hom_A(P(u),P(y)) = K  iff  y <= u,
```

and the canonical map between two nonzero such Hom spaces is the identity,
up to the boundary sign. Hence, after applying `Hom_A(-,P(y))`, the degree
`r` cochain space has basis

```text
{S subseteq C : |S|=r and y <= join S}.
```

Let `Delta_C` be the full simplex on `C`. The displayed cochain complex is
the augmented relative simplicial cochain complex

```text
reduced-C^{r-1}(Delta_C,K_y(C);K).
```

Since `Delta_C` is contractible, the long exact sequence of the pair gives,
for `y>m` and `i>=1`,

```text
reduced-H^{i-1}(Delta_C,K_y(C);K)
    = reduced-H^{i-2}(K_y(C);K),
```

which proves (1). For `y=m`, every subset satisfies `m<=join S`, so the Hom
complex is the full augmented simplex complex and is acyclic. In degree zero,
the same description shows `Hom_A(M_C,P(y))=0` for every `y`: for `y>m` its
degree-zero space is already zero, and for `y=m` the augmentation differential
is injective because `C` is nonempty. Thus `Hom_A(M_C,A)=0`.

Finally `A` is the direct sum of the `P(y)`, so (1) determines every
`Ext_A^i(M_C,A)`. The canonical resolution is finite, and standard top-Ext
nonvanishing for a nonzero finite-projective-dimension module shows that the
largest nonzero degree equals `pd M_C`. The smallest nonzero degree is the
definition of grade. This proves (2) and (3). ∎

## First genuinely nonminimal example

Let `L=M_3`, with three atoms `a,b,c`, and take `C={a,b,c}`. Then
`M_C=S(m)`. The antichain is not strong and its three-step canonical
resolution is not minimal. Nevertheless, `K_M(C)` is three isolated vertices,
so its only reduced cohomology is `reduced-H^0 = K^2`; each atom gives a
two-vertex version with the same cohomological degree. Therefore

```text
grade M_C = pd M_C = 2.
```

Thus the criterion detects perfect modules that lie strictly beyond the
paper's strong/Boolean theorem.

## Scope and literature boundary

The theorem gives a necessary-and-sufficient topological classification and a
finite decision procedure. It does not by itself turn the condition into a
short lattice-theoretic list. If the paper's question is interpreted as asking
for such a structural enumeration, simplifying the family of complexes
`K_y(C)` remains a further problem.

The formula was also checked as a consistency test over `GF(2)` and `GF(3)`
on all 166 nonzero antichain modules in all 24 lattices with at most six
elements. For each field, all 944 pairs `(M_C,P(y))` and every Ext degree in
the canonical resolution agreed with the relative simplex complex. Reproduce
with

```bash
uv run python experiments/pure-injective-lattice-distributivity/verify-antichain-cohomology.py \
  --nmax 6 --prime 2
uv run python experiments/pure-injective-lattice-distributivity/verify-antichain-cohomology.py \
  --nmax 6 --prime 3
```

The checker uses the `qpa-rust` Python binding with right modules and the
Hasse-quiver presentation with all parallel-path commutativity relations.

## Canonical implications

- The perfect-antichain question has an exact answer without a minimality
  assumption, in terms of concentration of reduced cohomology.
- Field dependence is isolated completely in the coefficient-field
  cohomology of the non-dominating complexes.
- The strong/Boolean theorem is the special case in which minimality fixes the
  projective dimension at `|C|` and the concentration condition reduces to
  Booleanity.
