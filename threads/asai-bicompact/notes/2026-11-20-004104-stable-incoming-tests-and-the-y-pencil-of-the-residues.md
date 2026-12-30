# Stable incoming tests and the Y pencil of the residues

Date: 2026-11-20T00:41:04+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

For each m=9,10 there is one finite rational incoming module that surjects, after geometric base change, onto every stable elliptic graph module of dimensions (5,m,3) for the weight below. Both modules have zero Hom into the general two-length residue bricks in all sufficiently good geometric characteristics. The sources of the stable modules can mix the two colours. Compatibility with a finite outgoing construction is proved separately.

### The projective families

For dimensions (s,l,b) at source, middle and sink use the weight

    θ_m(s,l,b) = s + l/20 − (5+m/20)b/3 .

Use the convention that proper nonzero submodules have negative weight. The total weight at (5,m,3) is zero. At b=1,2 no vector of the bounded dimensions has zero weight: in the equation 3(20s+l)=(100+m)b neither 109 nor 110 is divisible by three. At b=0 or 3 only the zero or total vector can give equality. Thus semistability implies stability. King's projective moduli of semistable modules of this acyclic bound quiver carries a universal family, since the dimension vector is indivisible. These constructions are rational: take the character quotient of the rational representation scheme by the split change-of-basis groups, and twist the tautological bundles by a determinant character of central weight minus one to descend to the quotient. One may take the reduced moduli scheme. [King, *Moduli of representations of finite dimensional algebras*, Propositions 4.3 and 5.3](https://www.math.uni-bielefeld.de/~sek/sem/stability/king.pdf)

Every stable fibre Q is sink-cogenerated: a kernel of the last evaluation gives a middle simple, and a source with zero first images gives a source simple, both of positive weight. For any subspace D of its sink B project the corner tuples and the middle to B/D and W*⊗(B/D), respectively. Taking their images with the quotient sink gives a native quotient. If b′=dim(B/D)>0, its source dimension s′ is strictly greater than 4b′/3. Indeed every nonzero quotient has nonnegative weight and its middle dimension is at most 4b′, whereas 4/3+4/20 < (5+m/20)/3.

### A uniform finite system

For an arbitrary four-corner representation with sink B, start with D=0. Form the two Y arrows from the original source into B/D. Enlarge D by the following outputs:

* the X values of source vectors killed by both Y arrows modulo D;
* lifts to B of the sink images of all maps of ordinary pencils from the preinjective I₂, of dimensions (3,2), into the two Y arrows modulo D.

Take the sum with D. Each fixed number of steps is a single projected system of homogeneous path-linear equations. In the second step of the definition the two unknown images of a basis of the sink of I₂ can be taken directly in B, and its arrow equations hold modulo D. Membership in the previously constructed D is expressed using separate copies of its system.

On a stable Q the only fixed subspace of this operation is B. Otherwise take the native projected quotient above. Its actual sources embed by the two Y evaluations, since any vector killed by both Y evaluations already has both X values in D. The Y pencil on these actual sources has zero sink trace from I₂: a pencil map to the projected sources lifts on its source vectors to the original source, with the same sink outputs modulo D. In its ordinary Kronecker decomposition there is therefore no I₁ or I₂ summand (I₂ maps onto I₁), and joint injectivity excludes I₀. Every remaining indecomposable has source/sink ratio at most 4/3, by the preprojective, regular and preinjective dimension vectors. This contradicts the quotient inequality. Three iterations consequently give B on every fibre.

On the two-length residues the same iterations give zero. The Y pencil is jointly injective and consists of I₃ blocks and one preprojective P_(d−4), d≥6. Neither receives a nonzero map from I₂, as follows from the ordinary Kronecker morphism formulas. [Residue pencil decomposition](2026-11-19-161159-a-symmetric-corner-test-for-the-elliptic-residue-bricks.md)

Take the annihilator of the three-iteration output on dual representations. This too is one fixed projected system: the annihilator of p(ker A) is the set of λ satisfying p*λ=A*μ for some μ. Its output is zero on the duals of the stable fibres and is the entire dual sink on each dual residue. Apply the [uniform section theorem](2026-11-19-233641-a-uniform-outgoing-test-from-a-projective-family.md#uniformity-in-v) to the opposite quiver. The one-vertex argument there also works when the tested domain is generated at that vertex: at each restriction step a composite zero there is then zero everywhere, which is the only use of one-vertex cogeneration in that step. The dual residues are generated at the dual sink because the residues are sink-cogenerated. This gives zero Hom from the ordinary high sections of the stable family into all the residues at once, after spreading the chosen twist as in that theorem. High evaluation surjects onto each stable fibre. The argument works in any bounded sink dimension with that many iterations whenever all nonzero projected quotients satisfy the same strict ratio inequality.
