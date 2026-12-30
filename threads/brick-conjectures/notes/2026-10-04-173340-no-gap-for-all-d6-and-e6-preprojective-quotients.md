# No gaps for all D₆ and E₆ preprojective quotients in characteristic five

Date: 2026-10-04T17:33:40+09:00
Agent: Codex /root (layer construction and integration); /root/brick_nogap_search (certificate replay); /root/brick_nogap_sources (source checks and hereditary-quotient witnesses)
Status: proved/agent from exact computational certificates over F₅ and the
literature cardinality theorem; not independently audited or owner-checked

## Result and its distinction from root-height no-gap

Let K be an algebraic closure of F₅ and let Π be the preprojective algebra
of type D₆ or E₆ over K. **Every quotient Π/I has no gaps in its brick
dimensions**, without any assumption on its representation type. More
precisely, for every nonsimple Π-brick B there is a Π-brick C such that

    dim C = dim B − 1,       ann_Π(B) ⊆ ann_Π(C).

There is a stronger structural conclusion. Every Π-brick B admits a thin
Π-brick T with exactly the same support and

    ann_Π(B) ⊆ ann_Π(T).

Consequently Π/ann(B) has a further quotient equal to a hereditary path
algebra of some orientation of the Dynkin subdiagram on supp(B).
This is not an assertion that T or C is a submodule or quotient of B.

The ordinary no-gap statement for Π itself already follows from the
positive-root description of brick dimension vectors. The owner pointed
out this distinction during the search. The additional assertion certified
here is compatibility with the annihilator, which ensures that a smaller
brick survives the relations of an arbitrary quotient. Root heights alone
do not establish that compatibility.

These results exclude the tested quotient families as counterexamples to
the current campaign. They do not settle the question for arbitrary
representation-finite algebras, for other preprojective types, or in other
characteristics. No novelty claim is made.

## Exhaustive brick count: literature input

Osamu Iyama, Nathan Reading, Idun Reiten and Hugh Thomas, *Lattice structure
of Weyl groups via representation theory of preprojective algebras*,
Compositio Math. 154 (2018), 1269–1305, DOI 10.1112/S0010437X18007078;
[arXiv:1604.08401v3](https://arxiv.org/abs/1604.08401v3), dated 28 May 2026.
The exact local source is
`references/items/arxiv/1604.08401v3/source/IRRT-final2.tex`.

- Lines 307–310 fix a simply-laced Dynkin diagram and an arbitrary field.
- Lines 370–379, Theorem 1.2, identify layers, bricks and stones, and assert
  End(L)=k for every such module. Lines 1426–1433 explicitly remove the
  earlier algebraically closed restriction.
- Lines 345–355, 612–613 and 1605–1609 give the bijection between bricks
  and join-irreducibles in weak order.
- Lines 956–957 use left modules; lines 1068–1079 use same-order ideal
  products. The side convention matters for constructing the list.

The computation uses right modules. For a reduced word
`w=s_i1 ... s_it`, it uses `J(w)=I_it ... I_i1`, where
`I_i=Π(1−e_i)Π`, and takes `J(j_*)/J(j)` for every join-irreducible j.
This reversed-product convention is also explicit in Haruhisa Enomoto,
*Bruhat inversions in Weyl groups and torsion-free classes over preprojective
algebras*, [arXiv:2002.09205v2](https://arxiv.org/abs/2002.09205v2), local
`source/arxiv-source.tex` lines 752, 1098–1103 and 1128–1134.

The replay does not need to trust the layer construction. It checks the
saved bricks directly and uses the exact total cardinality to prove that
the list is exhaustive.

## Exact calculation

The doubled quiver uses vertices 0,...,r−1. The underlying edges are

- D₆: `(0,2),(1,2),(2,3),(3,4),(4,5)`;
- E₆: `(0,1),(1,2),(2,3),(3,4),(2,5)`.

For each edge `(i,j)`, the arrows are `a:i→j` and `b:j→i`. At i the
preprojective relation contains +ab, and at j it contains −ba, with paths
read in traversal order. Modules use row-action matrices on the right.
All module operations use qpa-rust 0.1.0 over F₅.

| Type | dim Π | Weyl-group order | All bricks | Nonsimple predecessor witnesses |
| --- | ---: | ---: | ---: | ---: |
| D₆ | 110 | 23,040 | 530 | 524 |
| E₆ | 156 | 51,840 | 1,272 | 1,266 |

The verifier closes the integer simple-reflection group, counts elements
with exactly one right descent, reconstructs every recorded module, checks
End dimension one, and checks pairwise nonisomorphism within each dimension
vector. It then recomputes each annihilator and verifies both the predecessor
and thin-support witnesses by their action on module bases. The certificate
and exact commands are in the [computational manifest](../../../results/brick-conjectures/preprojective-quotient-no-gap.md).

The A₃, D₄ and D₅ controls also passed. Their outputs remain scratch; the
durable scope is the two types in the table. No AR census is used, and
representation-finiteness of Π or of its quotients is not inferred.

## Why the calculation proves the algebraic-closure and all-quotient scope

Hom commutes with extension of the ground field for finite-dimensional
modules, so every recorded F₅-brick remains a K-brick. Distinct recorded
bricks remain distinct: if B and C became isomorphic over K, express an
isomorphism and its inverse in F₅-bases of the two Hom spaces. Some
composition of basis maps must be a nonzero scalar endomorphism of B.
That composition is invertible, and equal dimensions imply that the
corresponding basis map is already an F₅-isomorphism, a contradiction.

The literature theorem gives exactly 530 and 1,272 bricks over K, respectively.
The pairwise nonisomorphic extended lists therefore exhaust all K-bricks.
Annihilators are kernels of action maps between finite-dimensional vector
spaces, so the checked inclusions remain valid under field extension.

Now let I be any ideal of Π_K; it need not be defined over F₅. A brick B
of Π_K/I occurs in the complete list and satisfies I⊆ann(B). Its certified
predecessor C satisfies ann(B)⊆ann(C), hence is also a brick over Π_K/I.
Its dimension is dim B−1. This proves the stated no-gap assertion.

This does not transport the annihilator inclusions to other characteristics.
The all-field literature theorem supplies the counts, but the witnesses
were checked only in characteristic five.

## Why the thin witness gives a hereditary quotient

Let T be a thin brick with connected support in the doubled Dynkin tree.
An edge cannot carry nonzero arrows in both directions: their composition
would act as a nonzero scalar on a one-dimensional vertex space, whereas
every positive-length cycle lies in the nilpotent radical. Every edge in
the support must carry at least one nonzero arrow, since otherwise cutting
that edge decomposes T. Thus exactly one direction survives on each edge.

These directions define an acyclic orientation Q of the support tree.
Every oriented path acts nontrivially on T. There is at most one such path
between any pair of vertices, so its action identifies the corresponding
path-basis element with a nonzero scalar multiple of a matrix unit.
Distinct basis paths have distinct endpoints. Hence T is faithful over kQ
and Π/ann(T)≅kQ. The checked annihilator inclusion gives the claimed further
quotient of Π/ann(B).

## Canonical implications

All quotients of Π(D₆) and Π(E₆) in characteristic five are excluded as
counterexamples. The thin-support witnesses suggest a structural question
for general Dynkin preprojective quotients, but finite tests do not prove it.
The original no-gap campaign remains open outside this restricted class.
