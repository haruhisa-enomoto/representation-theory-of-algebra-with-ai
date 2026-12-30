# The two cycle marks distinguish the cycle coordinate

Date: 2026-12-05T18:32:45+09:00
Agent: single-factor sprint agent
Status: proved/agent. Independent audit and owner check are outstanding.


This records a limitation of projective induction along a subalgebra of the existing core. The local 96-dimensional basic core of the 232 example cannot be further compressed by this method using the same mark.

Before passing to the orbit, label the ordinary vertices of K₁⊗K₂⊗Z by (i,j,z) with all three coordinates zero or one. The minimal resolution of the tth point has independent skew indices m₁,m₂≥0 and cycle index l≥0, with l≡z−t mod 2. Its horizontal degree is i+j. It has therefore, in degree n, precisely

    F(n−i−j−(z xor t)),     F(n)=floor((n+2)²/4)  for n≥0,

copies of that projective, with F(n)=0 for n<0. This follows by summing n−i−j−l+1 over the allowed cycle indices. F is strictly increasing for n≥0. For a subalgebra strictly inducing the minimal resolutions of both marks, two primitive vertices in a single induced projective must have identical multiplicities at all sufficiently high degrees for each of the two marks. Equality for t=0,1 forces equality of z and i+j separately. Rescaling first Kronecker arrows or changing a slope cannot interchange these Betti sequences. Thus the one-mark subalgebra obtained by grouping i+j+z cannot be used for this two-mark induction.

After taking the free orbit, the full basic folded core has three idempotents indexed by horizontal weight d=0,1,2. Each has multiplicity binom(n−d+2,2) in the projected induced mark's degree n term, for n≥d. The three functions are pairwise unequal. Any further descent with strict induction of the minimal resolution must retain its three primitive idempotents up to conjugation: over a split basic over-algebra the support of each induced primitive projective is a disjoint nonempty set of primitive projectives, and their individual multiplicities are equal throughout that set.

In this semisimple normalization the images in rad/rad² of the matrix entries of a minimal differential, between fixed projective vertex types, span an intrinsic subspace. A basis change only replaces their matrix by an invertible scalar linear row and column operation modulo rad². In the folded tensor resolution the nonhorizontal entries give the separate generators a₁,a₂ and the cycle arrow at each weight. The horizontal entries at each of the two steps have the form

    Y−2^m₁ X₁−ε 2^m₂ X₂,

up to signs absorbed by summand bases. Here ε=±1 is fixed for a given cycle parity. Varying m₁ alone and then m₂ alone gives each of X₁,X₂ and hence Y. These are precisely the six horizontal generators and the nine nonhorizontal generators of the basic core; products generate its entire radical filtration. Any unital subalgebra over which this minimal resolution is defined therefore surjects to rad/rad² and to its semisimple part, so Nakayama gives the full 96-dimensional algebra.

The assertion is confined to strict projective induction along subalgebras of this core. It does not bound other derived or singular comparisons.
