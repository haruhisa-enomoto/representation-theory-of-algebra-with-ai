# Positive self-extensions recur after an exterior Hochschild deformation in characteristic p

Date: 2026-12-16T13:46:41+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

## 1. The assertion

Let k have characteristic p>0, R be a finite-dimensional ordinary algebra and X a nonzero finite module. Use the [exterior-linear deformation by a regular Hochschild class of odd degree q+1≥3](2026-12-06-113456-divided-powers-and-hochschild-transgression-in-positive-characteristic.md#the-hochschild-deformation-and-all-divided-derivatives). Write P for the derived self-algebra after inflation to this deformation, in the nonnegative bar model there. Then H*(P) is unbounded above. This conclusion needs **no finite generation hypothesis on the original self-Ext**. In particular this operation cannot give a self-orthogonal nonzero module in positive characteristic.

Here is a bound. Let m be the Loewy length of R after extension to an algebraic closure. For any integer a≥0 with p^a indexing the first chosen digit put

    W = (p^{2m}−1)p^a.

There is a j with

    q p^a ≤ j ≤ 3(q+1) W + 1,                Hʲ(P) ≠ 0.                  (1)

Thus the ratio of consecutive positive degrees with nonzero extensions is bounded in terms of q,p,m. To start above an integer b≥0 take the first power with q p^a>b. The constants are coarse. A nonvanishing bound is the point here.

More generally, take any nonnegative dg algebra P with nonzero unit in cohomology and a strict right comodule algebra structure for the polynomial Hopf algebra H=k[t] on a primitive of even degree q≥2. The assertion holds if

    O = Cobar(P,H,k)

has its diagonal in m layers of arbitrary exterior products, as in [the parameter argument](2026-12-16-132851-a-bound-on-simultaneous-infinitesimal-variations-excludes-divided-power-cochains.md). One may also take finitely many primitive variables of positive even degrees and use any one of them in (1). In the Hochschild application O is quasi-isomorphic to REnd_R(X) by the cited comparison. Its required bound holds after field extension, and field extension commutes with the bar computations for these finite modules and with the degreewise finite cobar. This identifies exactly the ordinary hypothesis used. We do not make this assertion for general changes of rings or arbitrary sphere models.

The underlying mechanism is a block of 2m high digits. A long gap in P makes its low part transparent to that block in the cobar. Taking a finite free resolution of the augmentation over the block turns it back into 2m truncated polynomial variables. Varying disjoint pairs then contradicts the bound. We prove this with a finite range throughout.

## 2. Isolating the block

Give the normalized cobar the cup product. In cosimplicial degree r it uses P⊗(H/k)^{⊗r}, with r added to internal degree. In multiplying a word of length r by a word of length s, apply the r-fold coaction to the second coefficient, multiply the resulting H-factors into the first r letters, multiply coefficients in order, and concatenate the remaining s letters, with totalization signs. This is the Alexander–Whitney product, using the last trivial cofaces on the first word and the first cofaces on the second. It gives an associative dg algebra, with the identities following from the comodule algebra laws. Use the augmentation ideals as the normalized letter spaces.

Let A be the finite subcoalgebra of H on

    t^{p^a i},            0≤i<p^{2m},

with no other variables involved. Its largest exponent is W. Put C=Cobar(k,A,k), the tensor algebra on reduced letters with differential from the reduced coproduct, each letter raised by one degree. By the primitive coproduct and the base-p binomial rule, H as coalgebra is the tensor of all its digit subcoalgebras. Thus one has a coalgebra projection θ:H→A killing every monomial involving other digits, with inclusion a section. These are coalgebra assertions. We do not assume A is a subalgebra. The unit coefficient gives a dg algebra map C→O since cup multiplication on those words is concatenation.

Suppose the range in (1) is empty of cohomology. Write b=q p^a−1, N=3(q+1)W+1. Take P′ to agree with P below b, to be the cycles in degree b and zero above b. This is a subcomodule complex since positive coaction exponents lower coefficient degree. Then

    O′=Cobar(P′,H,k) ⊂ O

is a C-bimodule inducing a cohomology isomorphism through degree N. Indeed P/P′ has no cohomology in degrees ≤N and in the cobar length filtration the letters only add positive degrees. The unit gives C→O′.

There is a strict C-bimodule retraction O′→C. Choose a linear functional on P′⁰ sending 1 to 1 and extend by zero to other degrees. Use it on the coefficient and θ on every letter. The only selected-variable exponents in a coaction on P′ are <p^a. A positive such exponent added to a multiple of p^a still has a nonzero lower digit, and other positive variables are also killed. Thus for each letter v of A and each monomial u occurring in that iterated coaction,

    θ(v u)=v ε(u).

This proves compatibility with the left action by the cup formula, and the right action is concatenation. The same observation for v=1 and the coalgebra projection prove compatibility with the differential.

Give C word weight by the sum of the exponents. Its differential preserves weight. Write C₀ for its quotient by all weights >3W. Then C₀ is zero in cochain degrees ≥N since each letter has degree q times its exponent plus one. In the derived category of C-bimodules there is a diagram

    C → O → C₀                                                     (2)

whose composite is the quotient. For detail, truncate O and O′ by killing all degrees above N and a complement of the cycles in degree N. Choose compatible complements, possible by extending a basis modulo cycles from the subcomplex. This is a bimodule quotient because C⁰=k and all other degrees are positive. The truncated inclusion is a quasi-isomorphism. Use its inverse after truncating O, then the retraction followed by the quotient, which factors through the truncation of O′. This proves (2).

## 3. A finite family of perfect objects over C

Write D=A^∨. It is the tensor of 2m truncated polynomial rings on even variables of degrees −qp^i for a≤i<a+2m. This follows by taking duals in the digit decomposition, or rescaling each basis of one digit by factorials below p. Let F=A⊗C be the twisted free right C-module resolving k. To fix signs take d_C[b] to be minus the sum of the two-letter terms from the reduced coproduct, and

    d_F(b⊗w)=Σ b₁⊗[b₂]w + b⊗d_C w,

where the sum omits b₂ of degree zero. All original coalgebra elements are even. The coproduct identity gives the square zero equation. A contracting homotopy off the augmentation sends b⊗[u]w to ε(b)u⊗w and vanishes on the empty word, as follows by cancellation of the reduced coproduct terms. The filtration by the exponent of b is finite semifree. Evaluation on the first factor of the coproduct acts by D on F, commuting with the differential, and gives a quasi-isomorphism

    D → E=End_C(F).

Indeed composing with F→k identifies these endomorphisms with Hom_C(F,k)=D on the nose, and Hom out of F preserves the quasi-isomorphism. Cocommutativity removes any opposite convention. All maps respect word weight, giving the b-cell weight its exponent and a matrix entry the coefficient weight plus the output cell weight minus the input cell weight. D has weights from −W to zero, and the whole of E has weights ≥−W.

Fold modulo 2. Pair the variables of D and take L=k(t₁,…,t_m), using new independent parameters. Form Y, the Koszul complex on the commuting endomorphisms x_i−t_i y_i of F_L, where x_i,y_i are the two letters of pair i in D. It has 2^m shifted copies of F_L. It is finite semifree over C_L by first filtering by subset size, then by the cell filtration of F. Matrix composition with the Koszul differential gives a perturbation δ₁ of the internal differential δ₀ on matrices over E_L. It increases length by one, length meaning the input subset size minus the output subset size. The parameter product on Y is, up to sign,

    Z=y₁⋯y_m  from the full subset to the empty subset.

On matrices over D_L this is nonzero in cohomology. In each pair a homotopy for the single derivative would put y_i in the ideal (x_i−t_i y_i). The tensor of their classes is nonzero over a field. The same holds in matrices over E_L by the finite length filtration.

We need a little more. The class still survives upon changing the coefficient bimodule from C to C₀. More generally for a C-bimodule V consider the complex

    M(V) = Hom_{C_L}(Y, Y⊗_{C_L} V_L).

It is just the twisted matrix complex with those coefficients. It is exact on quasi-isomorphisms by the finite free filtrations. Thus M(C) is the endomorphism complex just used and M(C)→M(C₀) kills the entries of coefficient weight >3W.

To see survival, split E onto D as a complex over k, weight by weight, using the displayed inclusion, a projection π and a degree −1 contracting homotopy h on the complement. Extend entrywise with shift signs. The retraction on the twisted complexes is

    π′=π Σ_{s≥0} (−δ₁ h)^s.

Here h vanishes on D and δ₁ preserves the subspace of matrices over D. For instance, writing the unperturbed splitting as D plus its contractible complement, the perturbed differential is upper triangular. On the complement perturb its contraction by the same finite series. Subtracting the off-diagonal differential composed with that contraction from the original projection gives π′. Equivalently use δ₀h+hδ₀=1−incl·π and telescope. This proves the chain map and retraction assertions.

An entry of coefficient weight >3W has endomorphism weight >2W. In any path in this formula, each of the 2m variables could occur at most once on each side, and on each side just one variable per pair can occur. The sum of the exponents of all 2m variables is ≤W, so the total possible loss is ≤2W. The homotopy preserves weight. Thus π′ kills the kernel of M(C)→M(C₀), since π kills positive weights. It descends to M(C₀) and still detects Z. This proves the desired finite-range assertion including any possible homotopies using the higher terms.

## 4. The contradiction

Extend Y to the right O_L-module Y⊗_{C_L} O_L. Its derived endomorphisms are computed by M(O), by adjunction and the finite semifree description. Its parameter product is the image of Z since extension commutes with the two-copy jet construction. By (2) and the preceding detection this product is nonzero. This contradicts the m-layer bound for O by [the parameter argument](2026-12-16-132851-a-bound-on-simultaneous-infinitesimal-variations-excludes-divided-power-cochains.md#2-a-lower-bound-by-changing-parameters), applied after folding. Hence (1).

This obstruction comes from the infinite sequence of primitive p-power letters in the additive group. At characteristic zero the polynomial coalgebra has a single primitive direction, and the selection of arbitrarily long digit blocks in §2 fails. The mechanism giving the [integral first difference](2026-12-16-131903-the-integral-axes-and-the-cubic-path-fibration-have-a-common-q-de-rham-model.md) does not require this additive coaction.
