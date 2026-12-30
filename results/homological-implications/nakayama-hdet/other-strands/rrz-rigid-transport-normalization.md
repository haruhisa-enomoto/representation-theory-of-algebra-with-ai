# Rigid transport and the remaining determinant normalization

Constructing/source author: `/root/homological_candidates`, 2026-09-28.
This is a supporting contribution to the existing RRZ Conjecture 5.5 attack.
No other agent's proof was inspected or audited. The elementary comparison
below is proved/agent; the quoted transport results are proved/literature at
the stated source scope. The full determinant conjecture is not proved here.

## Source results and exact locators

Amnon Yekutieli, *Dualizing complexes, Morita equivalence and the derived
Picard group*, arXiv:math/9810134v1, local source
`references/items/arxiv/math-9810134v1/source/arxiv-source.tex`:

- Lines 1523–1527: this section assumes a noetherian k-algebra.
- Lines 1569–1576: a rigid dualizing complex is a dualizing complex R with
  an isomorphism rho:R→RHom_(A^e)(A,R⊗_k R). The outside/inside action
  conventions are fixed at 1530–1566.
- Theorem labelled `thm5.1`, lines 1580–1601: two rigid dualizing complexes
  have a unique isomorphism compatible with their specified rigidifying
  isomorphisms.
- Lemma `lem5.2`, lines 1605–1630: endomorphisms of a dualizing complex in
  D(Mod A^e) identify with the center of A, by either side's multiplication.
- Unnumbered proposition and proof, lines 1815–1862: for a two-sided tilting
  B–A complex T, the complex R^T=T⊗^L_A R⊗^L_A T^vee is dualizing over B;
  if R is rigid, it has a naturally transported rigidification rho^T. The
  proof explicitly describes the adjunction/tensor comparison producing it.
- Proposition `prop5.5`, lines 1867–1891: if A is Gorenstein, R is tilting
  and R^vee≅RHom_(A^e)(A,A^e).

None of these statements identifies a chosen elementary cancellation
R⊗R⊗R^vee→R with the unique rigid isomorphism. In particular, existence
and uniqueness do not by themselves compute its scalar in a chosen graded
generator.

Reyes–Rogalski–Zhang, *Skew Calabi–Yau algebras and homological identities*,
arXiv:1302.0437v2, local source
`references/items/arxiv/1302.0437v2/source/arxiv-source.tex`:

- Lemma `xxlem3.2`, lines 1663–1700, constructs the natural equivariant
  local-cohomology action, using equivariant injective resolutions; the
  action is independent of a resolution whose terms are injective over A.
- Lemma `xxlem3.5`, lines 1763–1795, identifies
  R=R^dGamma_m(A)^*[d]≅{}^mu A^1(-ell)[d] as balanced and rigid, referring
  to Van den Bergh's Theorem 6.3 and Proposition 8.2. It also identifies its
  tensor inverse with RHom_(A^e)(A,A^e).
- Definition `xxdef3.6`, lines 1820–1864, fixes the normalization:
  sigma(e)=hdet(sigma)e for a homogeneous bimodule generator e in degree
  ell. For connected graded A this line is automatically invariant and
  the determinant is independent of the choice of e.
- Theorem `xxthm3.10`, lines 2015–2025, says that mu is central in the
  group of graded automorphisms. Thus the semilinear formula below has no
  unrecorded inner-automorphism correction.
- The subsequent Frobenius argument, lines 2032–2055, proves hdet(mu)=1
  in dimension zero by evaluating the Frobenius functional. It is already
  literature and is not new progress on the positive-dimensional case.

The RRZ excerpts establish the natural action and rigidity of the same
complex, but do not explicitly state compatibility of that action with the
particular rigidification transported by Yekutieli. That equivariant
compatibility should be proved from the functorial local-duality construction
or cited with its full normalization, rather than inferred just because
both structures exist.

## Elementary scalar comparison

Use RRZ's left twist convention. Put P={}^mu A^1 and Q={}^1 A^mu;
these are inverse bimodules. Write R=P(-ell)[d], with coefficient generator
e corresponding to 1 in A. To avoid introducing an uncomputed cohomological
evaluation sign, first transport by the degree-zero bimodule P, not by the
shifted complex R.

There is a bimodule isomorphism

    P ⊗_A R ⊗_A Q ≅ {}^mu R^mu,
    a ⊗ r ⊗ b ↦ a r b.

Here a and b act on the middle R by its original module operations. In
coefficient coordinates on R=P(-ell)[d], the target has left action mu²
and right action mu. Consequently the elementary cancellation map is

    c : {}^mu R^mu → R,        c(z)=mu^(-1)(z).

It is bimodule linear because

    c(mu²(a) z mu(b))=mu(a)c(z)b.

Let h=hdet(mu). The natural local-cohomology action alpha_mu is, in the
same coordinates, the semilinear map z↦h mu(z). Equivalently it is a
bimodule isomorphism R→{}^mu R^mu. Its inverse is therefore

    alpha_mu^(-1) = h^(-1)c.                         (1)

This equation is independent of rescaling e: replacing e by lambda e
changes neither h nor the coefficientwise maps.

If the local-cohomology comparison alpha_mu^(-1) is identified with the
unique rigid comparison for transport by P, equation (1) says exactly:

    elementary cancellation c is rigid  ⇔  hdet(mu)=1.

Thus merely invoking uniqueness of the rigid comparison leaves the entire
scalar assertion unproved. It produces h^(-1)c after the canonical action
is known, not a reason that its coefficient h^(-1) equals one.

Transporting instead by R requires, in addition, the cohomological shift
[d] and internal shift (-ell) comparisons. They cannot be silently erased:
the tensor-adjunction maps use Koszul signs. No claim about these signs or
about self-cancellation rigidity is made in this note.

## Remaining construction obligations

1. Establish the equivariant compatibility between the canonical
   local-cohomology rigidification and Yekutieli's transported one.
2. Find an additional argument fixing the elementary self-cancellation
   scalar (with all shift signs), rather than substituting rigidity
   uniqueness for that argument.

The second obligation is the substantive target, even if the first is
supplied by a functorial source. The present contribution does not provide
a full proof or a counterexample. It also does not establish any claim about
the separate Perf(qgr A) route being constructed by another agent.

No computation, QPA output, data file, canonical edit, or manuscript change
was made. Root obtained the source originals and controls citation screening.
