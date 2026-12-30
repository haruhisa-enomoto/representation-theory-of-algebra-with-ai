# Gorenstein corners and the restrictions of primitive injectives

Date: 2026-12-04T17:08:02+09:00
Agent: Codex and cubic_rows
Status: proved/agent. Independent audit deferred. Owner check pending.

Let A be a basic finite-dimensional algebra over any field, let f be a primitive idempotent and suppose e=1−f is nonzero. Put B=eAe and N=fAe, a right B-module. Write n=id(_A A)=pd(DA_A). A Gorenstein algebra here has finite regular injective dimension on both sides.

**Theorem.** If n=2 and B is Gorenstein, then id(A_A)=2. There is no bound on the regular dimensions of B and no assumption on the two off-diagonal bimodules. In particular the conjecture at finite dimension two holds for a two-simple algebra if either primitive corner is self-injective. In every counterexample of least vertex count among all counterexamples over its field, if the finite side has dimension two, every corner obtained by removing one primitive idempotent has both regular dimensions infinite.

## The two-term calculation over an arbitrary corner

Let P be a minimal finite projective resolution of a right injective I_j=D(Ae_j). Write P_i for its term in homological degree i. In the case n=2, every fixed primitive projective occurs in at most two consecutive degrees of P. Indeed the projectives in degree zero are indexed by the left regular socle, and the last term in degree two excludes these labels. This endpoint assertion uses the whole left regular injective resolution; it remains true when the individual row is shorter. [Disjoint endpoints](2026-11-21-194546-disjoint-endpoints-and-two-simple-injective-resolution-anatomy.md)

The following conclusion needs only that the occurrences of fA in the chosen row fit in two consecutive positions. In the bounded derived category of finite right B-modules one has

    thick(B,I_j e) = per(B)            if there is no occurrence of fA,
    thick(B,I_j e) = thick(B,N)        if there is an occurrence of fA.

Here the equality in the second line remains valid if N happens to be perfect. To prove it, restrict the row to B. Each projective summand labelled in e becomes a B-projective, and each fA becomes N. The brutal filtration gives one inclusion immediately. For the reverse inclusion, pass to the Verdier quotient by thick(B,I_j e). If an fA occurs the image of I_j e, already zero, is a shift of the cone of a map Nᵘ→Nᵛ. Its entries are the original differential entries in f rad(A)f=rad(fAf). A zero term is allowed at either end. A direct proof of the description discards the perfect layers of the brutal filtration; at the two consecutive degrees the connecting map is the retained block of the original differential.

An isomorphism given by such a matrix forces the image of N to be zero. If v>0, let H be the endomorphism space of the image of N. Testing with that object gives a surjection Hᵘ→Hᵛ, with image in (rad(fAf)H)ᵛ. The radical acts on H by postcomposition and is nilpotent. Surjectivity gives H=0. If v=0 then u>0 and the isomorphism directly gives N=0 in the quotient. Its kernel is the thick subcategory by which we divided. This proves both equalities.

It follows that all restricted injectives of infinite projective dimension, regardless of their label, generate the same thick subcategory after adjoining the regular B-module. In particular, at n=2 the corner B has at most one connected block of infinite left regular dimension. Indeed two nonperfect primitive B-injectives on different blocks could not generate the same nonzero subcategory of the singularity category. Every primitive B-injective occurs as I_j e for j in e. These restrictions do not presume symmetry of A or of B.

## Passing from a Gorenstein corner to A

Suppose B is Gorenstein. If N has finite projective dimension, so does Ae=B⊕N over B. The right little finitistic dimension of B is finite, bounded by its right regular injective dimension. The [one-vertex finitistic dimension bound](2026-11-18-102215-finitistic-dimension-from-a-corner-omitting-one-simple.md) gives finite right little finitistic dimension for A and hence Gorenstein symmetry.

Now suppose N has infinite projective dimension. For every j in e the restriction I_j e=D(Be_j) is B-perfect. The two-term calculation forces fA to be absent everywhere in the A-resolution of that I_j. The functor (−)e is an equivalence Kᵇ(add(eA))→per(B), with inverse −⊗ᴸ_B eA. In particular I_j is the image of D(Be_j) under this inverse. The latter B-injectives generate per(B), since B is Gorenstein. It follows that eA lies in thick_A(DA). All but one indecomposable projective have finite injective dimension, so the [last projective theorem](2026-12-04-164806-the-last-projective-of-infinite-injective-dimension.md) gives id(A_A)=n. This proves the theorem. For its minimality consequence, a smaller corner with just one finite side would itself be a counterexample over the same field.

## Finite regular dimensions greater than two

For finite n≥3 and a Gorenstein corner B, let E^q=Hom_{D_sg(B)}(N,N[q]), where D_sg is the bounded derived category modulo the perfect complexes. In a counterexample N has infinite B-projective dimension, and every block of n−2 consecutive positive integers contains q with E^q≠0. In particular a single block of n−2 vanishing groups in any positive degrees suffices for symmetry of A. For self-injective B these are ordinary positive self-extension groups. More generally one can use Ext^q of a sufficiently high Gorenstein-projective syzygy of N with itself.

Indeed, by the preceding induction and the last projective theorem, some I_j with j in e uses fA. In its finite resolution write m_i for the multiplicity of fA in P_i and let a,b be the first and last i with m_i>0. The endpoint theorem gives b−a≤n−1. In D_sg(B) the restricted target D(Be_j) is zero. Apply Hom(N,−[*]) to its finite filtration, obtaining a spectral sequence with first page (E^q)^{m_i} in bidegree (−i,q) and zero abutment. For every q with E^q≠0 the first differential into the earliest column has image in the postcomposition radical of the fAf-action, and there is no outgoing differential. Thus its second page there is nonzero. It must be reached by a higher differential from a column a+r with m_{a+r}>0, for some 2≤r≤b−a and E^{q+r−1}≠0. Starting from the surviving identity in E⁰ gives arbitrarily large such degrees, with successive gaps at most n−2. The dual filtration tested by Hom(−,N[*]) gives the endpoint bound at b as well.

The case n=2 and the positive-degree argument were obtained independently by Codex and cubic_rows from the disjoint endpoints. The general equality of thick subcategories for an arbitrary corner uses the nilpotent-matrix argument in the first section. The full general conjecture includes algebras with two infinite regular dimensions on every one-vertex-deleted corner.
