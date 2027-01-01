# Fourier configurations for the square of every even star with at least eight leaves

Date: 2027-01-01T05:45:39+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Theorem

Let r≥8 be even, let Q have r leaves pointing to one
center, and let k have characteristic not dividing r.
Then **kQ⊗ₖkQ admits no 2-cluster tilting subcategory**.

The proof gives a periodic module by a pair of Fourier
support conditions. Write Φ for the inverse 2-shifted
Serre functor and use left modules. We will use the
[obstruction from composition factors](2027-01-01-054055-periodic-modules-and-their-composition-factors-for-the-square-of-a-wild-star.md)
and its computation of periodic dimension vectors.
In its notation s=√r can be real in the dimension vector
calculation. Only positivity and discreteness of the
coefficients aₘ are used there, and aₘ is the central
dimension divided by r.

## Two supports

By [separable extension](2027-01-01-052902-cluster-tilting-under-algebraic-scalar-extension-and-a-test-for-failure.md)
we may assume k contains a primitive r-th root ζ.
Index all coordinates by G=ℤ/r. In W=kʳ use its
coordinate basis e_l and Fourier basis f_a with

    f_a(l)=ζ^{al},      D e_l=ζˡ e_l,           P e_l=e_{l+1}.

Set

    I={0,1,−1,r/2},     K={1,−1,2,−2},         J=G∖K,
    U=span{f_a:a∈I},    V=span{e_l:l∈J}.

There is a unique line U∩V. Its generator w has all
coefficients nonzero on the indicated supports I,J
in the respective bases. Indeed write

    w(l)=(-1)ˡ−α−β(ζˡ+ζ^(−l)),

with α,β chosen to make this zero at 1 and 2. The two
cosine values ζˡ+ζ^(−l) are distinct there and coincide
only at indices differing by sign. Hence β≠0 and the
zeros of w are precisely K. Also α≠0 since the sum of
the two cosine values cannot vanish: multiplying by ζ²
gives (ζ+1)(ζ³+1), nonzero. Uniqueness follows by
subtracting the values at 1 and −1 to force equality
of the two coefficients at 1 and −1 in any such vector,
and then imposing the two distinct equations.

The annihilator of U+V is also one-dimensional. Its
generator t in W* has nonzero coefficients precisely
on K in the coordinate dual basis and on G∖I in
the Fourier dual basis. In fact take

    t(f_a)=(ζᵃ−ζ^(−a))(ζᵃ+ζ^(−a)−ζ−ζ⁻¹).

This has exactly the zeros I, and expanding gives
nonzero terms precisely at the four exponents K,
since ζ+ζ⁻¹≠0.

## Reflection calculation

Index the leaves horizontally by i and vertically by j.
Put U_i=DⁱU, V_j=PʲV and

    w_{ij}=DⁱPʲ w,                      t_{ij}=t P^(−j)D^(−i).

Thus w_{ij} spans U_i∩V_j and t_{ij} annihilates
U_i+V_j. This uses stability of U under P and of V under
D and the scalar commutation DP=ζ PD. Form Y with the
central pair W, row centers U_i, column centers V_j,
and leaf pairs k with maps given by w_{ij}. All other
arrows are inclusions.

We check that ΦY≅Y using the interleaved reflection
formula of the
[periodic trees note](2027-01-01-052329-periodic-regular-modules-exclude-cluster-tilting-for-products-of-two-wild-trees.md).
After one source reflection in each coordinate the
central pair is W with outgoing maps to W/U_i and W/V_j.
At each leaf pair the space is W/(U_i+V_j), identified
with k by t_{ij}. All reflection maps so far have been
monic, using U_i∩V_j=k w_{ij} for the second direction.

Reflect now at the horizontal center. At the central
pair the map W→⊕ᵢ W/U_i is monic since the intersection
of all Fourier translates U_i is zero. For each j the
map W/V_j→kʳ given by the t_{ij} over i is monic, since
varying i spans all coordinate duals on K+j. Likewise
for each i the map W/U_i→kʳ given by t_{ij} over j
is monic by the Fourier support. Thus all monicities
hold except possibly at the last central pair. The
final central space is a quotient of k^{r²} and its dual
is the space of matrices (λ_{ij}) with

    ∑_j λ_{ij} t_{ij}=0          for each i,
    ∑_i λ_{ij} t_{ij}=0          for each j.                   (1)

Indeed these quotient relations are precisely the images
of each W/U_i and each W/V_j in the leaf-pair coordinates.
We show that the solution space of (1) is exactly

    λ_{ij}=x(w_{ij})             for x∈W*.

For the first equation evaluate at Dⁱ f_a. Since
P^(−j)f_a=ζ^{aj} f_a, the row j↦λ_{ij} must be a
combination of j↦ζ^{−aj} with a∈I by the support of t.
For the second equation evaluate at e_l. It says

    μ_{lj}=∑_i ζ^(−il) λ_{ij}=0       when l−j∈K.

For each l the function j↦μ_{lj} is therefore supported
on l−J, and its expression in Fourier modes is confined
to the same row modes as before. On replacing j by l−j
this is exactly the pair of support conditions defining w.
Hence μ_{lj} is a scalar multiple of w(l−j). Inverting
the transform in i gives the stated characterization.

The final central dimension is therefore r. The source
at the final step has dimension r(r−4)−r, the target
dimension r(r−4), so this also proves the last monicity.
Identifying the final central space with W as above,
the leaf-pair maps to it are exactly w_{ij}. At row
centers the final dimension is 4, and at column centers
it is r−4 by the two quotient computations. The w_{ij}
span U_i when j varies and V_j when i varies, by their
full supports. Thus the new maps identify the intermediate
spaces with those subspaces of W. This gives ΦY≅Y.

## Why the composition factors are constant on leaf pairs

As in the square-star note, every subobject Z of Y in
the sheaf heart is an ordinary subrepresentation, and

    ∑_{i,j} dim Z_{ij}=r dim Z_{*,*}.                          (2)

Write T=Z_{*,*} and B for any basis chosen among the
w_{ij}, which together span W. At most dim T elements
of B are indexed by nonzero Z_{ij}. By translating B
with DⁱPʲ and averaging this integer count over all r²
translations, the mean is exactly dim T by (2), since
the translations act transitively on the indices up to
scaling the vectors. Therefore every basis has precisely
dim T elements indexed by nonzero Z_{ij}.

It follows that the two classes of vectors, indexed
by nonzero and zero Z_{ij}, have complementary spans.
Indeed bases from either class extend to full bases, so
their respective ranks are dim T and r−dim T. Hence
projection onto the first span acts on the w_{ij} by the
indicators of nonzero Z_{ij}.

For a fixed j, write these indicators as a function h(i).
The projection preserves V_j since the w_{ij} over i
span it. On applying its dual to linear functionals
on V_j we see that multiplication by h preserves the
span of i↦ζ^{il} for l∈J+j. Indeed that span is exactly
the set of evaluations of functionals on the w_{ij}
for fixed j by the support of w. Every exponent of h
in the Fourier basis must therefore translate J+j
into itself, hence onto itself. The translation stabilizer
of J is trivial, because a nontrivial stabilizer of the
four-element complement K would include translation by
r/2, which does not preserve K. Thus h is constant.
The same argument in a fixed row uses the modes
j↦ζ^{−aj} for a∈I. Again I has trivial translation
stabilizer since translation by r/2 does not preserve it.
The indicators are consequently constant over all i,j.

Taking differences in a composition series now shows
that every simple composition factor in the sheaf
heart has constant dimension at all leaf pairs.
The periodic composition factor obstruction and the
negative Euler calculation in the square-star note
give the contradiction.
