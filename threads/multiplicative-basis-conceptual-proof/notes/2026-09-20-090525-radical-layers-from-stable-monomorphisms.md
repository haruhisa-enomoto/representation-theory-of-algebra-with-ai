Date: 2026-09-20T09:05:25+09:00
Agent: Codex (GPT-6)
Status: proved/agent; author-side proof checks, without an independent audit.

# Radical layers from monomorphisms and almost split maps

For a representation-finite algebra, the passage from its module category
to the graded mesh category needs only the argument below. It replaces
the invocation of Iyama's general radical-layers and graded-category
theorems. The mathematical mechanism is a specialization of his
complementary-summand construction, not a new graded-mesh theorem.

The useful simplification is that stability of **being a monomorphism**
under a radical-square perturbation suffices. We do not need stability
of the map's isomorphism class, the existence and uniqueness theorem for
general ladders, completions, or the formalism of τ-species.

## 1. Setting and a complementary summand

Let A be a representation-finite finite-dimensional algebra over an
algebraically closed field. Work in mod A with its categorical radical J.
All objects below may be finite direct sums of indecomposables. The
radical is nilpotent, and a map whose reduction modulo J is invertible
is invertible. For the block matrices in this note, write compositions
explicitly as f∘g, meaning first g and then f. Path words in the mesh
presentation retain the repository's left-to-right convention.

For each object Y let p:E→Y be the direct sum of the minimal right
almost split maps at its indecomposable labels. At a projective label this
is rad P→P. Thus p is radical and

```text
p∘J^n(W,E)=J^(n+1)(W,Y)                         (n≥0).       (1)
```

The inclusion i:T→E of its kernel is radical. On the nonzero
indecomposable summands of T it is the left map of an almost split
sequence. Consequently

```text
J²(T,Z) = {q∘i : q∈J(E,Z)}.                                  (2)
```

For (2), factor the first radical factor of each product through the
appropriate left almost split map. The second radical factor makes q
radical. The reverse inclusion follows from i∈J. Projective summands
of Y contribute zero to T and cause no exception.

Consider a radical map a:U→Y with the property

```text
a+h is a monomorphism for every h∈J²(U,Y).                    (3)
```

In particular a itself is monic. Every left map of an almost split
sequence satisfies (3): by (2), a+h=(1+q)∘a with q radical.

**Complement lemma.** There is a decomposition E=V⊕U in which

```text
p=(f,a),       i=(b,c)^t:T→V⊕U,
```

and b:T→V is radical and again satisfies (3).

**Proof.** Factor a=p∘u. Reduction modulo J and ordinary block
elimination put u in the form diag(1,r), with r radical. If its source
has a nonzero remaining summand U'', the corresponding part of a is
p''∘r∈J². Subtracting this part gives a radical-square perturbation
of a which is zero on U'', contradicting (3). Thus u is a split
monomorphism, giving the asserted decomposition. Since a and i are
monic, projection of i to V is monic: b(t)=0 implies
a(c(t))=0, then c(t)=0 and t=0.

Given h∈J²(T,V), write h=q∘i by (2), with q=(q_V,q_U)
radical. The block automorphism

```text
L = [ 1+q_V   q_U ]
    [   0      1  ]
```

satisfies L∘i=(b+h,c)^t. The U-component of p∘L^(-1) is

```text
a' = a − f∘(1+q_V)^(-1)∘q_U.
```

Its difference from a is in J², so a' is monic. The kernel of
p∘L^(-1) is L∘i. The same projection argument therefore shows
b+h monic. This proves (3) for b. ∎

No assertion that a+h is isomorphic to a was used. In the block
elimination, splitting the invertible part of u is valid for arbitrary
multiplicities: modulo J it is row and column reduction over the
residue fields of the indecomposable labels, followed by eliminating
off-diagonal blocks using the invertible block.

## 2. One induction on the radical degree

**Radical-layer lemma.** Every a satisfying (3) obeys, for every W and n≥1,

```text
{z:W→U : a∘z∈J^n(W,Y)} = J^(n−1)(W,U).                    (4)
```

**Proof.** Prove the assertion simultaneously for all maps satisfying
(3), by induction on n. For n=1 it follows from a∈J. The inclusion
from right to left is always immediate.

Suppose a∘z∈J^(n+1)(W,Y). Use the complement lemma and (1) to
write

```text
a∘z = f∘v + a∘u,       v∈J^n(W,V), u∈J^n(W,U).
```

The map (v,u−z)^t lies in ker p. Thus it equals (b,c)^t∘t for
some t:W→T. Since b∘t=v∈J^n and b satisfies (3), the induction
hypothesis gives t∈J^(n−1)(W,T). Now c∈J, so u−z=c∘t∈J^n,
and consequently z∈J^n. ∎

The simultaneous induction is the reason no sequence of ladders has
to be constructed. Each induction step uses only one complement and
the same already established assertion at the previous degree.

For an almost split sequence

```text
0→U --a→ E --p→ X→0,
```

(1) and (4) give exact sequences

```text
0→J^(n−1)(W,U) --a∘−→ J^n(W,E)
  --p∘−→ J^(n+1)(W,X)→0                     (n≥1).
```

The corresponding sequence for n=0 is the usual representable
sequence 0→Hom(W,U)→Hom(W,E)→J(W,X)→0. Taking successive
quotients gives the graded exact sequence

```text
0→C(W,U)⟨2⟩→C(W,E)⟨1⟩→C(W,X)→S_X(W)→0,                  (5)
```

where C=gr_J(mod A), and ⟨d⟩ increases degree by d. At total
degree one, the required kernel is zero because
p^(-1)(J²(W,X))=J(W,E): subtract a lift in J(W,E) using (1),
and use Im Hom(W,a)⊆J(W,E). This also explicitly checks the
bottom degree of (5).

At a projective label p:rad P→P is monic. Equation (1) and
monicity identify its radical layers directly, giving the boundary
sequence

```text
0→C(W,rad P)⟨1⟩→C(W,P)→S_P(W)→0.                         (6)
```

Apply the same proof in the opposite module category, identified by
k-duality with mod A^op, for the left sequences and the injective
boundary. This proves all the strictness statements used in the
graded reconstruction, in every characteristic.

## 3. The mesh relations generate the full graded ideal

Choose bases of J/J² and let Q be the resulting quiver. Nilpotence of
J shows that paths in these initial arrows span C in each degree.
The almost split sequence at X supplies its quadratic mesh r_X,
and (5) implies that r_X vanishes in C.

The resulting surjection kQ/(r_X)→C is injective by induction on
path degree. For a homogeneous relation ending at X, write it as a
sum of paths followed by their final arrows into X. The images of
the prefixes form a vector in the kernel of the final-arrow map in
(5). It therefore comes from a morphism to τX of degree two less.
Lift that morphism to paths and subtract its product with r_X.
Every remaining prefix is a relation of strictly lower degree, so
belongs to the mesh ideal by induction. At a projective label (6)
says that every prefix was already zero, with no mesh to subtract.
The induction starts in degrees zero and one, where the map is an
isomorphism by construction.

Thus C is precisely the quadratic mesh category, and its left and
right mesh complexes are exact, including the projective and injective
boundaries. Square-freeness of the ordinary Auslander–Reiten quiver
makes the relation coefficients scalars after choosing the arrow
bases; the radical-layer argument itself does not need square-freeness.

## 4. Provenance and checks

The retained source previously was Osamu Iyama, *τ-Categories I:
Ladders*, Algebras and Representation Theory 8 (2005), 297–321,
doi:10.1007/s10468-005-0968-5, Theorems 5.2 and 9.2 with 9.2.1.
The local catalog item is `external:iyama-tau-categories-i`; the
page-delimited derivative is
`references/derived/text/iyama-tau-categories-i.txt`.

Section 3.3 of that paper uses stability of the isomorphism class
under J²; Sections 3.6 and 4.2 use complementary summands and radical
induction. The proof above retains the elementary mechanism, weakens
the auxiliary property to (3), and proves only the module-category
statement required here. It does not import any assertion from those
sections: all maps, factorizations and inductions needed for the stated
scope are supplied above. The source is provenance, not an additional
prerequisite for this replacement.

Author-side checks covered the invertible-block reduction with repeated
indecomposable summands, the factorization (2), the matrix inverse and
signs, the simultaneous induction, the lowest graded degrees, zero
kernel at projective labels, the dual injective boundary, and generation
of the mesh ideal. This is a proof check, not a computer verification or
an independent review. No data output was produced.

## Canonical implications

The research proof can now establish its graded-mesh input directly
from ordinary almost split sequences and finite Krull–Schmidt linear
algebra. This applies to both the independent non-two route and the
common reconstruction. Its use of Iyama's general τ-category theorem
is eliminated. The universal walk cover, periodic calculations and
characteristic-two coefficient arguments are separate dependencies and
are not changed by this lemma.
