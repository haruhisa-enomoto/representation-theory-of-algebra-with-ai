# The magnitude inequality for representation-directed algebras

Date: 2026-08-21T11:01:28+09:00
Agent: Codex (GPT-5)

## Result

Let `A` be a basic representation-finite, representation-directed bound path
algebra over an algebraically closed field.  Then

```text
chi(A-mod) >= rank(A).
```

More precisely, for every primitive idempotent deletion `B=A/Ae_aA`, the
new-arrow and new-mesh counts of Claim 5 satisfy

```text
c_E >= r_E.                                             (1)
```

The proof uses Scheuer's canonical two-sided decomposition of a simple
hammock, the standard almost-split-sequence formula for a one-point
extension, and the relative source/sink maps of Claim 8.

We use right modules below, as do Scheuer and Simson--Skowronski.  Passing to
opposite algebras does not change the numbers of vertices, arrows, meshes, or
simple modules.

## A Scheuer side for every new mesh

Fix `E=E(a)` and put `B=A/Ae_aA`.  Let

```text
0 -> M -> U -> N -> 0                                  (2)
```

be a new almost-split sequence in `B-mod`.  Claim 8 and its dual place

```text
p=tau_A^-(M) in H_E,              q=tau_A(N) in H_E
```

on the projective and injective hammock boundaries.  In Iyama II, Remark
6.3.3, apply rejection to the co-Artinian rejective subcategory `B-mod` of
`A-mod`.  The remark says that `(q,p)` is a Nakayama pair in the quotient
category `A-mod/[B-mod]`.  Claim 5 identifies this quotient with the mesh
category of `H_E`.  Consequently `p` and `q` are paired by the canonical
finite-hammock Nakayama bijection used in Claim 4.

Scheuer's Proposition 4.3 says that this bijection preserves his canonical
decomposition of the boundary poset into the coideal `S+` and the ideal
`S-`.  Thus (2) has a well-defined plus or minus type.

## Plus meshes produce a new arrow into their target

Assume that the slot of (2) lies in `S+`.  Use Scheuer's idempotents and put

```text
C=A_a^+=e_a^+ A e_a^+,          D=A^+=e^+ A e^+,
X=e_a A e^+.
```

Here `C=D[X]` is a one-point extension, and the supports of `e_a^+` and
`e^+` are closed under successors.  Proposition 3.4 and Proposition 4.3 give
a representative `p_+ in S(C,a)` and a representative
`q_+ in S'(C,a)` such that

```text
p=p_+,                 q=G_(e_a^+)^A(q_+),
```

where `G_(e_a^+)^A` is Scheuer's right-adjoint full embedding.  Proposition
3.4(7) gives

```text
M=tau_A(p) in ind-D.                                  (3)
```

Scheuer's Theorem 5.1 gives `tau_C^-(q_+) in ind-D`.  Proposition 2.2(b)
then transports this translate through the right-adjoint embedding:

```text
N=tau_A^-(q)
  =F_(e_a^+)^A(tau_C^-(q_+)) in ind-D,                (4)
```

where `F_(e_a^+)^A` is literal extension by zero on this
successor-closed support.

Both end terms of (2) are therefore `D`-modules.  Its middle term is a
`D`-module as well, componentwise, and (2) is almost split in `D-mod`: any
nonretraction or nonsection in the full subcategory `D-mod` factors through
the same maps.

Now take the ambient almost-split sequence

```text
0 -> q -> V -> N -> 0.                                (5)
```

Restriction along `e_a^+` is exact and turns (5) into

```text
0 -> q_+ -> V e_a^+ -> N -> 0.                        (6)
```

Sequence (6) is almost split in `C-mod`.  Indeed, a nonretraction to `N` in
`C-mod`, included into `A-mod` by the successor-closed support, factors
through (5), and restriction gives the required factorization through (6).
Its kernel `q_+` is indecomposable, so no nonzero redundant summand can occur.

Write `f:M->U` for the first map in (2).  The standard one-point-extension
formula, Simson--Skowronski III, Theorem XV.1.6, identifies (6) with

```text
0 -> (Hom_D(X,M), M, 1)
  -> (Hom_D(X,M), U, Hom_D(X,f))
  -> N -> 0.                                           (7)
```

The first term is `q_+`, so `Hom_D(X,M)` is nonzero.  Since `f` is a
monomorphism, `Hom_D(X,f)` is injective.  Decompose the middle term of (7)
in `C-mod`.  Some indecomposable summand

```text
W=(W_0,W_1,phi_W)
```

has `W_0!=0`.  Injectivity of the structure map implies `W_1!=0` and, more
strongly, gives a nonzero map `X->W_1`.  Thus `W_1` has nonzero support at a
successor of `a`.

Since `V e_a^+` is the direct sum of the restrictions of the indecomposable
summands of `V`, there is an indecomposable hammock summand `Y` of `V` whose
restriction contains `W`.  The standard submodule `(0,W_1,0)` of `W`
extends by zero to a nonzero `B`-submodule of `Y`: the support of `e^+` is
closed under successors.  Hence the maximal `B`-submodule `R(Y)` is nonzero
and has nonzero successor support.

Choose an indecomposable summand `Z` of `R(Y)` with nonzero successor
support.  Scheuer's Lemma 3.1 places `Z` in `ind-D`, and it cannot belong to
`ind-A^-`.  The dual relative-AR identity of Claim 8 says that the summands of
`R(Y)` are precisely the new irreducible predecessors contributed by the
hammock summand `Y` in the sink map at `N`.  Therefore

```text
Z -> N
```

is a new `B`-arrow.  Its unique entering-boundary marker
`tau_A^-(Z)` lies in `S+` by Proposition 3.4(7).  We have proved:

```text
Every plus-type new mesh has a new arrow ending at its target,
and that arrow can be chosen with an S+ source marker.       (8)
```

## Minus meshes and the injection

Apply the preceding argument to `A^op`.  Scheuer's ideal side becomes the
coideal side and the one-point coextension `A_a^-` becomes a one-point
extension.  Reversing arrows gives

```text
Every minus-type new mesh has a new arrow starting at its source.        (9)
```

The source marker of the arrow in (9) is the `S-` marker `p` of that mesh.

Choose one arrow as in (8) for every plus mesh and one as in (9) for every
minus mesh.  This is an injection from new meshes to new arrows:

- distinct plus meshes have distinct targets;
- distinct minus meshes have distinct sources; and
- an arrow chosen for a plus mesh has an `S+` source marker, while an arrow
  chosen for a minus mesh has an `S-` source marker.  The entering marker of
  a new-arrow source is unique, so the two chosen sets are disjoint.

This proves (1).

## Induction on rank

Claims 3 and 5 give

```text
S(A)-S(B)=e(H_E)+c_E-r_E,
S(Lambda)=chi(Lambda-mod)-rank(Lambda).
```

Ringel--Vossieck hammock theory gives `e(H_E)>=0`, and (1) gives
`c_E-r_E>=0`.  Primitive quotients of a representation-directed algebra are
again representation-directed and representation-finite.  Induction on rank
therefore proves `S(A)>=0`.

The equality characterization remains open in the directed class.  The
source paper already proves that representation-finite special biserial
algebras have equality; the missing implication is that zero surplus forces
`beta(A)<=2`.

## Source and risk audit

- Scheuer, *The Canonical Decomposition of the Poset of a Hammock*:
  Proposition 2.2, Proposition 3.4, Proposition 4.3, and Theorem 5.1,
  published pages 234--239.  Reusable extraction:
  `references/derived/text/scheuer-canonical-hammock-decomposition.txt`,
  lines 89--135, 140--260, and 293--429.  The load-bearing functor and
  diagram directions were checked against rendered pages 3--5 and 7--8.
- Iyama, *Tau-categories II: Nakayama pairs and rejective subcategories*,
  Remark 6.3.3, extraction
  `references/derived/text/iyama-tau-categories-II.txt`, lines 1728--1737.
  The bar over the quotient category in the statement was checked visually
  on published page 470.
- Simson--Skowronski, *Elements of the Representation Theory of Associative
  Algebras*, Volume 3, Theorem XV.1.6, targeted extraction
  `references/derived/text/simson-skowronski-elements-iii-chapter-xv1.txt`,
  lines 1059--1109.
- Ringel--Vossieck's relative source/sink theorem enters through Claim 8.

The main risk in this proof is confusing Scheuer's dual-boundary embedding
with literal extension by zero.  Proposition 4.3 uses the right adjoint on
that boundary.  The proof above does not identify it with inclusion: it first
restricts the ambient almost-split sequence to `C`, then applies the
one-point-extension formula there, and finally uses the successor-closed
submodule to return to the relative sink map in `B-mod`.

The exact 373-deletion directed diagnostic had no failure of (8), (9), or the
disjoint side labels.  That finite check is a control on the categorical
argument, not part of the proof.

## Canonical implications

- Record the representation-directed magnitude inequality as proved/agent.
- Replace the directed inequality obstruction by the directed equality
  implication `S(A)=0 => beta(A)<=2`.
- Keep the full conjecture open for representation-finite algebras with
  oriented cycles.
