# An E7 counterexample to the proposed extension criterion

Date: 2026-09-27T17:36:05+09:00
Agent: /root/paper_candidates (constructing proof and computation); /root (integration)

Status: proved/agent; preprint Conjecture 2 refuted; not independently audited or owner-checked.

The constructing author supplied the proof below. The integrating lead preserved
it without an independent proof recheck, following the owner's instruction.

## Target and source scope

Fang–Fourier–Reineke, *Cones from quantum groups to tropical flag varieties*,
arXiv:1911.11828v2, `source/arxiv-source.tex:526–528`, formally conjectures that
condition (3) of the preceding proposition is superfluous. The proposition
(lines 512–519) says that an object X is a nonsplit extension of an
indecomposable V by an indecomposable U precisely when three conditions hold:
the dimension vectors add, each indecomposable summand of X lies strictly
between U and V in the Auslander–Reiten order, and specified Hom inequalities
hold. The equivalence with middle terms of extensions is explicit in the
preceding lemma, lines 497–506. The order is the path order in the AR quiver,
not a chosen total enumeration (line 454). The standing hypothesis is an
arbitrary field and a Dynkin quiver of type A, D or E (lines 415–419).

The conjecture remains in the current arXiv version, but the published article
omits the entire lemma/proposition/conjecture passage. Root's source screen
records this omission and the absence of an explanation. This result addresses
the recorded preprint conjecture; it does not claim that the authors retained
it in their published article.

## Modules

Let k be any field. Take the quiver

```text
       1
       ↑ a
3 ←c— 2 ←b— 0 —d→ 4 —e→ 5 —f→ 6
```

Thus a:0→1, b:0→2, c:2→3, d:0→4, e:4→5 and f:5→6.
Its underlying graph is E7. Its path algebra has dimension 17 and global
dimension 1. We use right representations, row vectors, and path products in
traversal order. Equivalently, these are the usual covariant quiver
representations, so they match the source's representation-category wording.

For a connected vertex subset S, write k_S for the thin representation with
one-dimensional spaces at S, zero spaces elsewhere, and identity maps on every
arrow joining two vertices of S. Put

```text
U = k_{0,1,2,3,4,5,6},
A = k_{0,1,2,3,4},
B = k_{0,1,2,3},
Z = k_{0,2,4,5,6},
X = A ⊕ B ⊕ Z.
```

The remaining three representations are given below. Matrices not listed are
zero because one endpoint has dimension zero. Write column vectors as usual,
and put I = I₂.

| Object | Dimension vector in order 0,1,2,3,4,5,6 | a | b | c | d | e | f |
|---|---|---|---|---|---|---|---|
| V | (2,1,2,1,1,0,0) | (0,1)ᵗ | diag(−1,1) | (1,1)ᵗ | (1,0)ᵗ | 0 | 0 |
| T₁ | (2,1,1,0,2,2,1) | (1,0)ᵗ | (0,1)ᵗ | 0 | [[1,1],[0,1]] | I | (0,1)ᵗ |
| T₂ | (2,1,1,1,2,1,0) | (1,1)ᵗ | (1,0)ᵗ | [−1] | I | (0,1)ᵗ | 0 |

These definitions make sense in every characteristic, including two.

## Indecomposability

Each of U,A,B,Z has connected thin support, so an endomorphism is given by the
same scalar at every nonzero vertex. Hence its endomorphism ring is k.

For V, the central 2×2 endomorphism matrix preserves the kernels of a and d,
so it is diagonal. The invertible map b transports this same diagonal matrix
to vertex 2. Compatibility with c=(1,1)ᵗ forces its two diagonal entries to
agree. All remaining vertex maps are determined. Thus End(V)=k.

For T₁, a and b force the central endomorphism to be diagonal. The invertible
maps d and e determine the matrices at 4 and 5. The composite d e f is the
column (1,1)ᵗ; compatibility with it forces the two diagonal entries to agree.
The remaining maps are determined, giving End(T₁)=k.

For T₂, b and the composite d e are the two coordinate columns. They force
the central endomorphism to be diagonal, and a=(1,1)ᵗ forces equal diagonal
entries. The remaining maps are determined since c=−1 and d=I are invertible
and all nonzero branch maps are surjective. Hence End(T₂)=k.

All seven objects are therefore indecomposable over every field.

## The required AR inequalities

There are nonzero quotient maps U→A, U→B and U→Z, given by identities on each
target's support. There are also nonzero maps A→V and B→V: at vertices 0 and 2
take the row (0,1), at vertices 1 and 3 take [1], and at all other vertices
take zero.

Finally there is a chain of nonzero maps

```text
Z → T₁ → T₂ → V.
```

Here are their complete nonzero vertex matrices; omitted matrices are zero.

| Map | Nonzero vertex matrices |
|---|---|
| Z→T₁ | 0:(0,1), 2:[1], 4:(0,1), 5:(0,1), 6:[1] |
| T₁→T₂ | 0:[[0,1],[0,0]], 1:[1], 4:[[0,1],[0,0]], 5:(1,0)ᵗ |
| T₂→V | 0:[[1,0],[0,0]], 2:(−1,0), 3:[1], 4:(1,0)ᵗ |

Direct multiplication verifies commutativity with the six arrow maps. Each
map is nonzero, and consecutive objects have different dimension vectors.

In a representation-finite category, every nonzero nonisomorphism between
indecomposables gives a path of irreducible maps: the categorical radical is
nilpotent, and its successive quotients are spanned by composites of
irreducibles. Thus every displayed nonzero map gives an AR path. A Dynkin
module category is representation-directed, so the paths between distinct
objects give strict comparisons. We conclude

```text
U ≺ A ≺ V,  U ≺ B ≺ V,  U ≺ Z ≺ T₁ ≺ T₂ ≺ V.
```

The composite of the last three maps need not be nonzero; only the existence
of the successive AR paths is used. This distinction is exactly what permits
the counterexample.

## Dimension equality and the extension obstruction

Adding the three thin dimension vectors gives

```text
dim X = (3,2,3,2,2,1,1) = dim U + dim V.
```

Nevertheless Hom(Z,U)=0. Indeed, compatibility with a:0→1 forces the map at
vertex 0 to vanish because Z₁=0 and U(a)=1. Compatibility with b,d,e,f then
forces all other potentially nonzero components to vanish.

Also Hom(Z,V)=0. If a morphism has central row (r,s), compatibility with a
and Z₁=0 gives s=0. Compatibility with b then makes its row at vertex 2 equal
to (−r,0). Compatibility with c and Z₃=0 gives −r=0. Its component at 4 also
vanishes by d, and the other common spaces are zero.

On the other hand, Hom(Z,X) is nonzero since Z is a direct summand of X.
(In fact it is one-dimensional: the same a argument gives Hom(Z,A)=
Hom(Z,B)=0 and End(Z)=k.) If a short exact sequence

```text
0 → U → X → V → 0
```

existed, left exactness of Hom(Z,−) would give an exact sequence

```text
0 → Hom(Z,U) → Hom(Z,X) → Hom(Z,V),
```

which is impossible. Thus conditions (1) and (2) hold while X is not an
extension of V by U at all. This refutes the formal preprint conjecture over
every field, in particular over every algebraically closed field and every
finite field.

No statement about generic Hall polynomial specialization is needed for the
obstruction. Over every finite field the relevant Hall count is zero because
the corresponding submodule does not exist, so the generic Hall polynomial
also vanishes. Since Hom(V,U)=Ext¹(U,V)=0 in the directed order, the reverse
Hall product has only the split middle term; X cannot appear in the
q-commutator either. The counterexample therefore also refutes the target in
its exact Hall-algebra phrasing.

## Source eligibility and publication history

The target is Fang–Fourier–Reineke, *Cones from quantum groups to tropical
flag varieties*, [arXiv:1911.11828v2](https://arxiv.org/abs/1911.11828v2),
Conjecture 2 in §4.3. The formal conjecture is at
`source/arxiv-source.tex:526–528`, with Proposition 1 at 512–519 and
the Auslander–Reiten path-order convention at 454. The field is arbitrary
in the preprint's quiver-representation setup. The target concerns modules
over finite-dimensional Dynkin path algebras; it is distinct from the
paper's quantum-degree-cone Conjecture 1.

The official arXiv landing page still lists v2, dated December 4, 2019,
as the latest version on September 27, 2026. The original local source
archive has SHA256
`65134dc007ef036ef74156d7a5843ddff2e9829f36504a00de8a940846eabf96`.

**The journal version omits this conjecture.** The published article is
[Journal of Algebraic Combinatorics 54 (2021), 815–835](https://link.springer.com/article/10.1007/s10801-021-01022-0),
DOI `10.1007/s10801-021-01022-0`. Its §4.3 omits the whole preprint
sequence comprising the degeneration lemma, Proposition 1 and Conjecture 2,
and proceeds directly from the commutator special cases to §4.4.
Neither an explanation for the omission nor a resolution of the omitted
assertion was found there. Accordingly this result refutes the formally
recorded **preprint** conjecture; it does not assert that the published
article maintains it as an open conjecture.

The forward-citation query resolved the correct paper in both providers:
Semantic Scholar returned all 4 reported records in one page, and OpenAlex
all 2 in one page, merging to 4 records. The identifiable followups were:

- Fang–Gorsky, *Exact structures and degeneration of Hall algebras*,
  arXiv:2005.12130 (downloaded source identifies v1): the FFR-related
  degeneration discussion contains no located resolution of this assertion.
- Röhrich, *Dual imaginary vectors, tight monomial cones and quantum
  Frobenius morphism*, arXiv:2607.06487v1: the citation concerns tight
  monomial cones and canonical bases.
- Balla–Fang, *Tropical symplectic flag varieties: a Lie-theoretic approach*,
  arXiv:2302.10118v1: the citation concerns type-A Auslander–Reiten
  sequence facets.

A fourth Semantic Scholar record, titled only `: a` with authors Balla and
Fang, has no year or persistent identifier in the returned metadata. It
was not certified as a duplicate, and no mathematical conclusion is drawn
from it. Focused public searches by authors, extension assertion and the
word `superfluous` found no earlier exact resolution. Internal searches
of the ledgers, claim catalogs, settled index and notes found no prior
allocation or closure of this exact assertion.

This screen does not certify publication priority. The journal omission,
the incomplete fourth citation record, and scholarly-graph coverage are
explicit limits. The raw query and source comparison are preserved in
`data/homological-implications/ffr-extension-counterexample/forward-citations.json`
and `source-eligibility.json` in the same directory.

## Author-run computational certificate

The constructing author ran the QPA preflight, then generated and replayed a
fixed certificate over F_3 using source-faithful Python QPA, qpa-rust 0.1.0
and Python 3.12.11. Both runs passed. It checks the seven specified brick
modules, eight explicit nonzero comparison maps, the 17-dimensional algebra,
the dimension-vector equality and the Hom dimensions 0,0,1 for
Hom(Z,U), Hom(Z,V), Hom(Z,X). The arbitrary-field result is the symbolic
argument above; it is not inferred from a finite-field calculation.

The [reproduction manifest](../../../results/homological-implications/ffr-extension-counterexample.md)
records exact commands, hashes and local data paths. The integrating lead
did not rerun the mathematical computation or independently recheck the proof.

## Canonical implications

- Add homological-implications:203: dimension equality and strict AR-interval
  placement do not characterize extension middle terms, already for E7.
- Record the formal preprint Conjecture 2 as refuted at constructing-agent
  evidence level, with its omission from the journal version made explicit.
- Complete the fifteenth resolution campaign. Independent audits and owner
  checking remain deferred; no manuscript or separately owned target is changed.
