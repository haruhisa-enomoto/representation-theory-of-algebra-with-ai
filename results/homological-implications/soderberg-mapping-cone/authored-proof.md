# The mapping-cone conjecture for higher preprojective algebras

Constructing author: `/root/homological_candidates`, 2026-09-28.
Evidence: complete symbolic agent proof, not independently audited or
owner-checked. No computation is a dependency. Source-eligibility screening
is supplied separately by the lead agent.

## Statement and recorded target

Let k be a perfect field, d a positive integer, and Λ a finite-dimensional
d-representation-finite Koszul k-algebra. Write

Π = T_Λ Ext^d_Λ(DΛ,Λ)

and give Π its tensor grading, also called the star grading: Λ has degree
zero and Ext^d_Λ(DΛ,Λ) has degree one. For every graded simple Π-module,
its almost Koszul complex is the cone of a chain map of star degree one
between complexes supported in homological degrees 0 through d. This map
is an almost quasi-isomorphism: it induces isomorphisms in degrees
1,...,d−1, a monomorphism in degree zero, and an epimorphism in degree d.
No acyclicity assumption on Λ is needed.

This proves the formal conjecture in Christoffer Söderberg,
*Preprojective Algebras of d-Representation Finite Species with Relations*,
arXiv:2109.15187v3, source lines 2267–2271, referring to the theorem at
2243–2245. The previously recorded target is in
`.research-scratch/homological-implications/2026-09-27-seventeenth-campaign/fresh/catalog-conjectures.txt`,
lines 148–149. The source imposes the perfect-field convention at line 1942.
The argument works for arbitrary d-representation-finite Koszul algebras
in that scope, rather than only tensor products of hereditary species.

## Grading and cone convention

For a star-graded module put M(s)_r = M_(r+s). A projective generated in
degree one becomes generated in degree zero after the shift (1).
Morphisms between graded projectives below have degree zero unless a
degree is explicitly displayed.

A chain map φ:Q→R of internal degree one is equivalently a degree-zero
chain map f:Q(−1)→R. Its graded cone has terms

Cone(f)_i = Q_(i−1)(−1) ⊕ R_i.

After forgetting internal shifts this is the ordinary homological cone
used in Söderberg's definition. Equivalently, one can retain the inherited
grading on the first summands and call the off-diagonal map f, or normalize
their generators to degree zero and call the off-diagonal map φ. The latter
map has coefficient degree one, which is the source's star-degree-one
description. We keep the internal shift explicit throughout; no change
of the star grading on Π is made.

## Literature input: dual exact projective complexes

We use Grant–Iyama, *Higher preprojective algebras, Koszul algebras, and
superpotentials*, arXiv:1902.07878v3, with local source
`references/items/arxiv/1902.07878v3/source/arxiv-source.tex`.
The required statements are:

1. Proposition 4.18, source 1436–1457, identifies the graded higher
   Auslander–Reiten category with bigraded projectives. Its two functors
   are interchanged by projective duality Hom_Π(−,Π), and ν_d corresponds
   under H^Z to the internal shift (1,0).
2. Theorem 4.19, source 1460–1479, gives the associated exact sequences
   of projective modules on both sides, ending in simple modules. The
   complexes have radical differentials. In the representation-finite
   case the only extra homology of the unaugmented complex is its left
   endpoint socle.
3. Theorem 4.21, source 1493–1519, identifies these complexes, after
   taking the (d+1)-total grading, with the almost Koszul complexes.

In particular, for a left simple S normalized to star degree zero these
results give a complex of finitely generated bigraded projectives

C: P_(d+1) → P_d → ... → P_1 → P_0,

with the following properties. We retain only the star grading when
discussing generator degrees.

- C is minimal; C→S is exact at P_0,...,P_d.
- P_0 is generated in star degree zero.
- P_(d+1) is generated in star degree one.
- With P_i^vee = Hom_Π(P_i,Π), the opposite-side sequence
  P_0^vee→...→P_(d+1)^vee→T→0 is exact except possibly at its first term,
  and is minimal. The simple T is generated in star degree −1.
- C has zero homology in degrees 1,...,d and is the almost Koszul
  complex of S, with the usual total grading retained if desired.

For clarity, take the left endpoint Y in Grant–Iyama's weak higher AR
sequence to be an indecomposable graded projective Λ-module. Then H^Z(Y)
is P_0, generated in star degree zero. The other endpoint is
X=ν_d^(−1)Y, so Proposition 4.18(c) gives
H^Z(X)=H^Z(Y)(−1,0). This is P_(d+1), generated in star degree one.
Proposition 4.18(b) identifies its projective dual with the endpoint of
the other exact sequence. This verifies the signs and the use of left
Π-modules directly. There is no cohomological-shift transport or
assumption about a Nakayama permutation orbit in this argument.

## The two-layer lemma

Let B be a finite-dimensional nonnegatively graded algebra whose radical
is homogeneous. Consider a minimal complex

P_N → ... → P_0 → S → 0,

exact at P_0,...,P_(N−1), where S is concentrated in degree zero and P_0
is generated in degree zero. Suppose P_N is generated in degree one and
the projective-dual complex is also exact at all terms except possibly
its first term, with a simple cokernel in degree −1. Then every P_i is
a direct sum of projectives generated in degrees zero and one.

Indeed, each P_i for i<N is the minimal projective cover of the next
syzygy. A submodule of a graded module supported in degrees ≥0 is itself
supported in degrees ≥0. Its top therefore has no negative-degree part;
its graded projective cover has no generator of negative degree.
Starting with S proves that every generator of P_i has degree ≥0.
The same induction on the dual exact sequence, starting at its simple
cokernel in degree −1, shows that every generator of P_i^vee has degree
≥−1. A summand Be shifted to have generator degree r has projective
dual eB shifted to have generator degree −r. Hence every generator of
P_i has degree ≤1. The two inequalities prove the lemma.

The minimal-cover assertion used here is elementary: exactness identifies
the image of the preceding differential with the kernel, and minimality
puts that kernel inside the radical of the projective cover. Consequently
the induced map on tops is an isomorphism. In the present application
all relevant radicals and projective covers are homogeneous. The total
radical grading of Π is compatible with its star grading, by
Grant–Iyama Proposition 4.16, source 1391–1396.

## Construction of the chain map

Apply the lemma to C with N=d+1. Choose a bigraded projective decomposition

P_i = U_i ⊕ V_i,

where U_i consists of summands with star generator degree zero and V_i
of summands with star generator degree one. Internal shifts in the second
grading are left unchanged. We have V_0=0 and U_(d+1)=0.

Nonnegativity of the star grading of Π implies that a degree-zero map
U_i→V_(i−1) is zero. Thus the differential, in the order (V_i,U_i), has
the form

      [ a_i   0   ]
      [ b_i   c_i ].

The equation ∂²=0 gives

a_(i−1)a_i=0,  c_(i−1)c_i=0,
b_(i−1)a_i + c_(i−1)b_i=0.

Put R_i=U_i with differential c_i. Put Q_j=V_(j+1)(1) with differential
−a_(j+1), and let φ_j:Q_j→R_j be b_(j+1), now regarded as a map of star
degree one. The last displayed identity is precisely the chain-map
identity for φ. Both Q and R are supported in homological degrees 0,...,d.

Equivalently f:Q(−1)→R is the degree-zero chain map with the same
components. Its cone differential, in the order (Q_(i−1)(−1),R_i), is

      [ −d_Q   0  ]   [ a_i  0   ]
      [  f   d_R ] = [ b_i  c_i ].

Consequently Cone(f)=C as a star-graded complex, not merely up to a
quasi-isomorphism. In normalized coefficient-degree notation this is
the required star-degree-one cone of φ. Every decomposition and equality
also respects the additional grading used to form the almost Koszul
complex.

Finally, H_i(C)=0 for 1≤i≤d. The homology exact sequence of a cone gives
that H_i(f) is an isomorphism for 0<i<d, H_0(f) is injective, and H_d(f)
is surjective. The same statement, with the displayed internal shift, is
the almost quasi-isomorphism condition for φ. For d=1 the interior range
is empty and the two endpoint assertions follow from H_1(C)=0. This
proves the conjecture.

## Scope and degenerate factors

Grant–Iyama works componentwise with basic ring-indecomposable algebras.
These reductions do not change the assertion: a simple is supported on
one direct factor, and graded Morita equivalence transports projectives,
minimal complexes, homogeneous chain maps and cones. A basic reduction
can be made with primitive idempotents in Λ_0. No algebraic-closure
assumption is needed; perfectness supplies the source's separability
convention for the finite-dimensional semisimple degree-zero algebra.

The source uses global dimension d. If the convention allowing global
dimension at most d is used, semisimple direct factors can be handled
separately. On such a factor Π=Λ and a simple has the complex P_0=S
with all higher projectives zero. Take R=P_0 in homological degree zero,
Q=0 and φ=0. The zero map is homogeneous of degree one and is an almost
quasi-isomorphism in the stated sense. Thus no omitted semisimple factor
is needed for the result.

The new step is the two-layer argument for the tensor grading and the
resulting block-matrix cone construction. It uses Grant–Iyama's dual
exactness but does not invoke Söderberg's acyclicity argument or any
preservation of star degree under an ordinary cohomological shift.

## Source locators

- Söderberg arXiv:2109.15187v3, local
  `references/items/arxiv/2109.15187v3/source/Preprojective_Algebras_of_d-Representation_Finite_Species_with_Relations.tex`:
  perfect field 1942; cone and almost quasi-isomorphism definitions
  2102–2127; star grading 1922 and 2149–2168; theorem 2243–2245;
  formal conjecture 2267–2271.
- Grant–Iyama arXiv:1902.07878v3, local
  `references/items/arxiv/1902.07878v3/source/arxiv-source.tex`:
  higher AR complexes 1415–1427; projective duality and tensor shifts
  1436–1457; dual exact projective complexes 1460–1479; almost Koszul
  theorem and generator-degree proof 1493–1519.
- Published supporting paper: Grant–Iyama, *Compositio Mathematica*
  156 (2020), 2588–2627, DOI 10.1112/S0010437X20007538.

No QPA operation, finite enumeration, or numerical experiment enters this
proof. No manuscript, canonical claim, or ledger was edited by its author.
