# Mesh column identities and the sibling census

Date: 2026-09-01T00:03:26+09:00

Agent: Claude (Fable 5)

## Scope and status

Two unconditional identities extending Claim 91's cross-column
monicity, a corollary for sibling pairs at type `(0,3)` meshes
(residue `(B)`), and the exact sibling census over the leak-relevant
families.  Also records the completed leak non-irreducibility count.

## 1. Column identities

**Proposition 1.**  Let `0 -> A -> B_1+B_2+B_3 -> X -> 0` be almost
split with upper arms `a_k` and lower arms `b_k`, and let `{i,j,l} =
{1,2,3}`.  Then `a_j` and `b_j` induce canonical isomorphisms

```text
ker(b_j)  ~  ker(a_i) intersect ker(a_l),
coker(a_j) ~  X / (im b_i + im b_l).
```

*Proof.*  The map `t -> a_j t` sends `ker(a_i) cap ker(a_l)` into
`ker(b_j)` because `b_j a_j = -(b_i a_i + b_l a_l)` kills it; it is
injective because a preimage of `0` lies in every `ker(a_k)`, hence
in `ker` of the total monomorphism.  For surjectivity compare
lengths: the epimorphism `(u,v) -> b_i u + b_l v` from `B_i + B_l`
onto `X/im(b_j)` has kernel the image of `(a_i, a_l)`, of length
`length(A) - length(ker a_i cap ker a_l)`, which combined with the
mesh length identity gives `length(ker b_j) = length(ker a_i cap
ker a_l)`.  The second identity: `b_j` induces `B_j -> X/(im b_i +
im b_l)`, epic by the mesh, with kernel `{u : b_j u in im b_i + im
b_l} = a_j(A)` by exactness, so the quotient is `coker(a_j)`.  ∎

Cross-column monicity (Claim 91(i)) is the corollary: `a_i` monic
makes the intersection `ker(a_i) cap ker(a_l) = 0`, so `b_j` is
monic, for both `j != i`.

**Corollary 2.**  At a type `(0,3)` mesh the three upper kernels
`K_k = ker(a_k)` are nonzero and pairwise intersect trivially, so
`K_i + K_l` is a direct sum inside `A` for every pair.  An upper epic
sibling pair with common kernel charge `k` therefore embeds `k + k`
into `A = tau X`.

## 2. Sibling census

A same-charge census over every three-middle mesh in the evidence
base (charges compared by the engine's iso-class indices): incidence
5 (50 meshes), incidence 6 (4,099), `s5` (143), relation corpus (31),
poset7 (1,911) — 6,234, the population of the collision census —
plus, found later the same night, 3,744 Dynkin meshes (1,280 in
D4-D8, 2,464 in E6-E8) that the collision census had not included:
9,978 in all.  The Dynkin chunks have no sibling pairs and no type
`(1,2)` meshes, so the counts below change only in the total.

```text
meshes with a lower monic same-charge pair      1
meshes with an upper epic same-charge pair      1
meshes with pairs of both polarities            0
meshes with a same-charge triple                0
```

The two sibling meshes are exactly the two collision meshes
(`s5_S5_11.12.32` mesh 10: one lower pair; `s5_S5_11.21.23` mesh 28:
one upper pair).  Both have type `(0,3)` — consistent with Theorem 3
of the refutation note (sibling rigidity), and sharper: no `(0,2)` or
`(1,3)` sibling mesh occurs.  Both are leak-free.  Every mesh type in
every family lies in Claim 91's allowed list, with the counts
symmetric under duality (incidence 6: 156/296/630/1924/11/630/296/156
across `(0,0),(0,1),(0,2),(0,3),(1,2),(1,3),(2,3),(3,3)`; poset7:
101/145/329/722/39/329/145/101).

**Consequences for the residues.**  Residue `(B)`'s configuration
(two or more sibling structures at one `(0,3)` mesh, or any
both-polarity combination) is empty in scope.  Combined with
Corollary 2, a `(0,3)` mesh with an upper epic sibling pair embeds
`k + k` into its translate end; the census suggests this doubling is
close to impossible.  At a `(0,2)` lower-sibling mesh the identities
force `(a_m, a_n): A -> B_m + B_n` epic with kernel `ker(b_l)`, i.e.

```text
0 -> ker(b_l) -> tau X -> B_m + B_n -> 0,
```

a strong structural constraint consistent with the census's absence
of `(0,2)` sibling meshes.

## 3. Leak non-irreducibility, completed count

Across every leaking port in the evidence base, the leaking quotient
(mono side) or kernel inclusion (epi side) is an AR arrow in `0`
cases:

```text
incidence 5:   6 leaks   (3 mono, 3 epi)    all non-irreducible
incidence 6:  50 leaks   (25 mono, 25 epi)  all non-irreducible
poset7:      224 leaks   (112 mono, 112 epi) all non-irreducible
other families: no leaks
total:       280 of 280 non-irreducible
```

The mono/epi counts agree family-by-family: the two escape forests
mirror each other's leak population exactly.

## Canonical implications

- Proposition 1 belongs with Claim 91 as the structural form of
  cross-column monicity.
- Residue `(B)` now needs `k + k` inside `tau X`: a `(0,3)` mesh with
  an upper epic sibling pair doubles a submodule of its translate
  end.  Squarefree-socle style constraints on `tau X` are the natural
  attack.
