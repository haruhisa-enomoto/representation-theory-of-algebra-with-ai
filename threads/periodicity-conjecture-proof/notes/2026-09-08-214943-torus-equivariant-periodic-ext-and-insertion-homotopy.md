# A torus-equivariant periodic Ext model and its insertion homotopy

Date: 2026-09-08T21:49:43+09:00
Agent: /root/gsc_n2; independently audited by /root/boundedness_construction and /root
Status: proved/agent

This is a bounded comparison for the classical Periodicity problem. It
does not establish finite outer order. The higher-coherence construction in characteristic two is recorded
separately; the insertion identity here by itself proves only a cocycle
statement.

## 1. From a syzygy twist to a torus in positive characteristic

Let k be algebraically closed of characteristic p>0 and A a split basic
finite-dimensional k-algebra with an actual bimodule syzygy isomorphism

```text
Ω_(A^e)^n(A) ≅ _1 A_φ,      n>0.
```

Take the Jordan decomposition φ=φ_s φ_u of φ as an element of the
linear algebraic group Aut_k(A). Both factors belong to that group and
commute. A sufficiently large p-power kills the unipotent factor, since
it is a unipotent linear map on the finite-dimensional vector space A.
Thus φ^(p^a) is semisimple. The Zariski closure of the cyclic subgroup
it generates is a closed subgroup of a diagonal torus. A further power
kills the finite component group; its connected closure is a torus T.
Doubling once more makes the corresponding syzygy degree even and does
not change connectedness of the closure. Write the resulting data as

```text
Ω_(A^e)^N(A) ≅ _1 A_ψ,      N even,
T = closure(<ψ>),           T a torus in Aut_k(A).
```

Here iteration of the actual twisted syzygy isomorphism gives the
corresponding power ψ of φ. No arbitrary semisimple automorphism is
substituted for the given syzygy twist. A power of a Zariski-dense cyclic
subgroup of a torus remains dense, because the power map on a torus over
an algebraically closed field is surjective, including in characteristic p.

The self-injectivity needed below follows directly from the bimodule
resolution. Its short exact syzygy sequences split as left A-modules,
inductively starting with the left-projective module A. Tensoring on
the left with a right module M therefore gives an exact projective
sequence whose leftmost term is M_ψ. Indeed M⊗_A P is projective as a
right module for every projective A-bimodule P, since this is true for
P=A⊗_k A and passes to summands. Hence M_ψ is torsionless. Twisting is
bijective on the module category, so every finite right module is
torsionless. Every indecomposable injective embeds in a projective and
splits off. Counting indecomposable projectives and injectives then
shows that A is self-injective.

In the actual minimal-syzygy formulation a semisimple direct factor is
impossible: over the split field that factor is projective as a
bimodule and its positive syzygy is zero, whereas the corresponding
twisted regular factor is nonzero. Equivalently one may restrict all
Ext/Tate assertions below to the nonsemisimple blocks. No simple there
is projective.

## 2. Fixed idempotents and a rational DG model

The radical J is T-stable. Since T is connected, its action on
A/J≅k^r is trivial: the automorphism group of k^r is finite. Invariants
are exact for rational torus representations, even in characteristic p.
Consequently

```text
A^T → A/J
```

is surjective, with nilpotent kernel J∩A^T. Lift the complete orthogonal
idempotents of k^r inside the finite-dimensional algebra A^T. They are
primitive in A as well. Thus a copy R≅k^r of A/J can be chosen inside
A pointwise fixed by T. This avoids averaging idempotents, which would
not preserve their multiplication relations.

Use the relative normalized bar resolution with respect to R, and its
bar-cochain DG algebra computing RHom_A(R,R). The degree-q term is the
finite-dimensional dual of the appropriate R-balanced q-fold tensor
power of J; its differential is induced by multiplication in J and its
product by deconcatenation of the bar coalgebra. In particular every
degree is a rational T-representation and both operations are
T-equivariant. This is a nonnegative DG model for Ext_A^*(R,R).

The full endomorphism DG algebra of an unbounded resolution is not a
suitable substitute without further care: its terms can contain
infinite products, which need not be rational T-representations. The
relative bar-cochain model avoids that issue degree by degree.

Split cycles, boundaries and complements in each degree in the category
of rational T-representations and R-bimodules. Both the torus action and
the vertex decomposition are semisimple. These splittings give an
equivariant contraction to cohomology, with the identity on R and the
usual normalized unit conditions. Homotopy transfer therefore gives a
minimal, strictly R-unital A-infinity structure on

```text
E = Ext_A^*(R,R),       E^0=R,
```

for which every m_d is strictly T-equivariant. The tree formulas use
only the equivariant multiplication, contraction and inclusion and
projection maps, proving this assertion for every arity. Thus the
induced action τ of ψ is a strict A-infinity automorphism in this model;
all its higher functor components can be taken to be zero.

This resolves the equivariant-transfer issue at the semisimple stage.
It does not imply that τ itself is the identity.

## 3. The periodicity class is invariant, and the total weight set is finite

Use the quotient identification R_ψ=R, rather than independent choices
at the simple summands. The actual bimodule-syzygy isomorphism gives a
common class η∈E^N. It is invertible in Tate Ext, and the established
twisted naturality relation is, with an appropriate fixed side
convention and N even,

```text
η x = τ(x) η.                                                 (1)
```

Replacing ψ by its inverse in the convention, if necessary, only
inverts the dense generator of the same torus. Positive Ext equals
positive Tate Ext for the self-injective algebra. Applying (1) to x=η
and cancelling the invertible η in Tate Ext gives τ(η)=η. Since ψ
generates a dense subgroup of T, η is T-invariant. Thus η can be taken
to be a weight vector of weight zero; no rescaling of its individual
simple components is needed.

Multiplication by η identifies E^q with E^(q+N) for every positive q.
These are T-equivariant identifications because η is invariant. Since
each E^q is finite-dimensional, the set of T-weights in the entire
graded algebra E is contained in the finite union of the weight sets
in E^0,...,E^N. It is therefore finite. The same is true of Tate Ext,
using invertibility of η to shift any degree into a fixed block.

This is a stronger condition than having an arbitrary action by
automorphisms on a graded algebra with a noncentral normal element.
It still permits a finite set of nonzero weights, with products among
some weight spaces forced to vanish. No argument here eliminates
those weights on E^1.

## 4. An exact higher-product commutator identity

For an ordinary graded algebra B containing an invertible even element
u, put τ=Ad(u). On Hochschild cochains use the conjugation action

```text
(τ* f)(x_1,...,x_r) = τ^(-1) f(τx_1,...,τx_r).
```

The insertion homotopy is

```text
(h f)(x_1,...,x_(r-1))
 = sum_(i=0)^(r-1) (-1)^i u^(-1)
   f(τx_1,...,τx_i,u,x_(i+1),...,x_(r-1)).
```

It lowers Hochschild arity by one and preserves internal degree. With
the standard graded Hochschild differential δ, the exact identity is

```text
δh + hδ = id - τ*.                                           (2)
```

This is the even-u specialization of the explicit inner-automorphism
homotopy in Jasso–Muro, main.tex lines 3992–4034, especially the
proposition labelled prop:inner_auto. The identity can also be checked
by expanding δ: adjacent inserted-u terms cancel, and the two end
terms are f and its conjugate. The source handles the odd-degree
signs too; the even period removes that additional sign here.

Apply this with B equal to the Tate Ext algebra and u=η. For an
operation m_d of internal degree 2-d, h(m_d) has arity d-1 and output
degree at least 1 on positive inputs. Thus its values are actually in
ordinary positive Ext. The insertion expression uses m_d only on
positive inputs; inverse multiplication by η uniquely returns the
result to positive Ext. No choice of higher operations on negative
Tate degrees is needed for this restricted formula. Strict R-unitality
makes the cochain vanish on inputs from R.

The same degree check applies to every term of the homotopy equation,
so (2) restricts to give

```text
m_d - τ* m_d = δ h(m_d) + h(δ m_d).                          (3)
```

In particular, whenever m_d is the first globally nonzero higher
operation, δm_d=0 by the Stasheff identities and

```text
m_d - τ* m_d = δ h(m_d).                                    (4)
```

Thus its Hochschild class is automatically τ-invariant; that
invariance supplies no independent torsion constraint. In the strict
torus-equivariant model τ*m_d=m_d, so h(m_d) is a Hochschild cocycle
of bidegree (d-1,2-d). For a later operation the exact residual term
is h(δm_d), where δm_d is the signed sum of compositions of lower
higher operations. It cannot simply be omitted.

For d=3 the cocycle has the concrete expression

```text
h(m_3)(x,y) = η^(-1)[
  m_3(η,x,y) - m_3(τx,η,y) + m_3(τx,τy,η)].                (5)
```

The fact that (5) is a cocycle does not yet say it is zero or a
Hochschild boundary. Strict compatibility of τ with m_3 is weaker
than strict higher naturality of multiplication by η.

## 5. Exact source comparison and established boundary

The checked primary source is Gustavo Jasso and Fernando Muro,
*The Derived Auslander–Iyama Correspondence*, with appendix by Bernhard
Keller, arXiv:2208.14413v6. The versioned source is
`references/items/arxiv/2208.14413v6/source/main.tex`.

- Lines 240–282 discuss the first sparse higher product as a Hochschild
  cocycle and the Hochschild–Massey differential.
- Lines 518–579 construct a doubly infinite skew graded model and
  identify a restricted universal Massey product as a twisted Tate
  unit under their cluster-tilting hypotheses.
- Lines 3992–4034 give the automorphism action and explicit insertion
  homotopy (2); lines 4057–4125 give the invariance of the universal
  Massey class under the stated sparse hypotheses.

The doubly infinite skew model in that paper is not itself a
nonnegative Ext algebra of an ordinary finite-dimensional algebra. Its
twisted unit does not untwist the algebra. The use of (2) here is the
explicit cochain formula, together with a separate positivity check
that returns the relevant cochains to ordinary Ext.

The fully checked package is therefore: a torus-equivariant minimal
model, an invariant canonical normal class, finitely many total Ext
weights, and the insertion identity (3). It gives structural
constraints on a putative nontrivial semisimple twist. It does not
prove that a power of the twist is inner.

## Morita scope and inner vertex rescaling

The split-basic formulation is sufficient for the field-wide target.
An ordinary Morita equivalence between A and its basic algebra induces
an exact equivalence of their bimodule categories. It sends the regular
bimodule to the regular bimodule and preserves projective covers, hence
actual minimal syzygies. A twisted regular bimodule is invertible; its
image is an invertible bimodule over the basic algebra. Its left module
is the direct sum of all indecomposable projectives once, since an
invertible bimodule permutes those projectives. It is therefore left
regular and has the form of a regular bimodule with an automorphism
twist. Periodicity transports back through the same exact equivalence.

The action to eliminate is the outer action. An inner automorphism can
scale arrows by infinite-order scalars, so a specified twist need not
have finite order in Aut(A) even when A is already periodic. If a
pointwise idempotent-fixing torus has arrow weights of the form
chi_j chi_i^(-1), with one character chi_i at each vertex, divide its
action by conjugation with the corresponding diagonal unit. The two
actions commute. Their quotient is again a semisimple torus action,
fixes A/J and J/J², and hence fixes every radical-graded piece. Each
of its linear operators is both semisimple and unipotent, so is the
identity. Thus such vertex weights make the whole torus action inner.
This argument uses the precise choice of arrow orientation only to
choose chi or its inverse.

## Canonical implications

A power of the actual twist supplies a strictly equivariant Ext model
with an invariant normal period class and finite total weight support.
The insertion identity gives a concrete higher-product commutator
cocycle. Finite outer order is not established; it still requires
control of the arrow weights modulo inner vertex rescaling.
