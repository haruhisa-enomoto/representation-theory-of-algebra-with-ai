# Simple summands of syzygies over one commutative ring of length nine

Date: 2027-01-01T09:20:41+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Results

Let k be any field and take the following two **fixed
commutative local Koszul algebras** over k.

    C = k[X₀,X₁]/(X₀,X₁)² ⊗ k[Y₀,Y₁]/(Y₀,Y₁)²,
    H = C ⋉ C^*,

where * is vector space dual and the second ring
uses the square-zero extension by the dualizing module.
The Hilbert functions are (1,4,4) and (1,8,8,1),
respectively. H is symmetric, in particular Gorenstein.
Use the grading putting (C_i)^* in degree 3−i of H.

For an arbitrary computable enumeration of finite
lists of integral polynomials, use its affine family
of linear maps from
[Free kernels recording arbitrary computations](2027-01-01-091730-free-kernels-recording-arbitrary-computations-over-two-free-algebras.md),
proved/agent. At each field point let m₁,m₂,… be the
positive degrees supplied there, strictly increasing
and with successive ratios tending to infinity if
the list enumeration is infinite. Take

    d_n = 1 if n=m_i and every polynomial of list i vanishes,
          0 otherwise,                F(z)=∑ d_n zⁿ.

There is one explicit integral affine family of
absolutely indecomposable graded C-modules P, also
used as H-modules by inflation, with the following
properties simultaneously over all fields.

* P has top of dimension v and radical of dimension u,
  generated in degree zero with radical square acting
  by zero. The socle is exactly the radical. Its graded
  endomorphisms are scalars, and distinct parameters
  give pairwise nonisomorphic modules.
* Over C the multiplicity of k as a direct summand of
  the minimal syzygy ΩⁿP is exactly d_n for each n≥1.
* Over either A=C or A=H, set J=rad A. For the **fixed**
  map f_A:k→(A/J²)^* dual to the residue projection,

      rank Ext_A^n(P,f_A) = d_n       (n≥1).                            (1)

  Over H this is also the rank on stable morphisms
  from ΩⁿP, an indecomposable at every shift. It tests
  the action of one morphism on an orbit in a fixed
  triangulated category.
* Writing B_A(Z;z) for the integer series of total
  Betti numbers of Z, one has

      B_A(P;z) = B_A(k;z) ( v − u z + (1+z)F(z) ),                     (2)
      B_C(k;z) = 1/(1−2z)²,       B_H(k;z) = 1/(1−8z+8z²−z³).

  The linearity defect of P over A is exactly
  sup({0}∪{n:d_n=1}). Its Ext into k is finitely
  generated over the Yoneda algebra exactly when F is
  a polynomial. Over each A the dual P^* has a **linear**
  resolution after a uniform grading shift, independently
  of every d_n.

Consequently the following hold even on these modules,
with data over the prime field of any fixed characteristic.

1. Testing existence of a positive syzygy with a simple
   summand over C is Σ⁰₁-complete. Testing that such a
   summand occurs at only finitely many indices is
   Σ⁰₂-complete. The corresponding statements for
   positive-degree nonvanishing of (1) hold over either
   ring.
2. Testing linearity is Π⁰₁-complete and testing finite
   linearity defect is Σ⁰₂-complete over either ring.
   The same latter completeness holds for finite generation
   of the Ext module, rationality, algebraicity and
   D-finiteness of the integer Betti series. Rationality
   and algebraicity of its reduction modulo any prime
   are again Σ⁰₂-complete.
3. Over ℚ these statements hold on a **single affine
   line of representations of fixed dimension**, at
   its nonnegative integer points. Even under a promise
   of finite defect, there is no recursive bound on the
   defect from the input. There is likewise no recursive
   bound on the last occurrence in either test of (1)
   or the syzygy test, when occurrences are finite.

Here and below a list that vanishes is counted at its
own index, including repetitions. The rings, the maps
f_A and the formulas (1)–(2) are independent of the
enumeration. The module sizes depend on the chosen
enumerator.


## 2. Trivial extensions

We give a bar-complex argument for the trivial-extension
facts used here, including the module actions. The series
identity is the familiar formula for Poincaré series
over trivial extensions. All tensor products without
a subscript are over k. Grade Ext by cohomological
degree and, when appropriate, also by the internal degree
of the corresponding generator of a minimal resolution.
Products are spliced in traversal order.

Let B be any finite-dimensional commutative split local
algebra, with maximal ideal b. Take finite B-modules M
and L. Put

    R=B⋉M,       E_B=Ext_B^*(k,k),       N_B(L)=Ext_B^*(L,k).

Write Σ for raising the cohomological degree by one,
and T for the ordinary tensor algebra on a graded
vector space. Then

    E_R ≅ E_B ⊗ T(Σ N_B(M))                                         (3)
    N_R(L) ≅ N_B(L) ⊗_{E_B} E_R.                                   (4)

In (3) the isomorphism is one of graded vector spaces
and left E_B-modules, obtained by multiplication of the
displayed factors. The tensor words concatenate on the
right and E_B embeds via inflation. In (4), L is inflated,
and the isomorphism is of right E_R-modules via inflation
and multiplication. Both statements preserve all internal
degrees when the extension is graded, using the actual
degrees of M in R. In particular

    B_R(k;z) = B_B(k;z)/(1−z B_B(M;z)),
    B_R(L;z) = B_B(L;z) B_R(k;z)/B_B(k;z).                          (5)

Here is the proof. The dual normalized bar complex of B
is the differential graded algebra O=T(b^*) with all
letters in cohomological degree one, differential on
a letter dual to multiplication and extended as an odd
derivation. This choice of the common sign of the bar
boundary is immaterial. Its cohomology is E_B with
the indicated multiplication by the bar diagonal.
The module version is L^*⊗O, with the first differential
on L^* dual to the action L⊗b→L, using the compatible
alternating signs. Its cohomology is N_B(L) and
multiplication is the right module action. For R add
the letters M^* to O. Their differential comes from
b M and M b, since M²=0.

For a cohomologically homogeneous word w and a base
letter x∈b^*, set

    w ▷ x = w x − (−1)^|w| x w,

and extend to a right O-action by iteration. The
differential on a new letter m∈M^* is

    d m = ∑ m' ▷ x,                 m'⊗x summed from (M⊗b→M)^*(m).

Indeed both letters are odd and the two actions agree.
The differential of each base letter is a symmetric
quadratic tensor since B is commutative. For any such
tensor r, direct expansion gives

    w ▷ r = w r − r w.

This works for x² as well as xy+yx in every characteristic.
Consequently

    d(w ▷ a) = d(w) ▷ a + (−1)^|w| w ▷ d(a)

for all a in O, first for a letter by the preceding
identity and then for words by induction.

Multiplying a base word followed by iterated expressions
m ▷ a gives a vector space isomorphism

    O ⊗ T(M^*⊗O) → T(b^*⊕M^*).

For each fixed number of letters this is triangular on
the ordinary word basis. The leading term of m ▷ a
is m a, and every other term moves some base letters
to the left of m. Order by the sum over base letters
of the number of new letters preceding them. The leading
words are in bijection with all words by cutting just
before each new letter. By the differential formula
this is an isomorphism of complexes using the tensor
product differential, with the factor M^*⊗O beginning
in cohomological degree one. Its differential is the
module bar differential with the first term the dual
action and the remaining terms given by −d on O,
since m has degree one. Thus its cohomology is Σ N_B(M)
with the indicated right O-action descending to that
of E_B. Explicitly, the unshifted module complex with
first term the dual action and subsequent alternating
terms has the same matrices in these shifted degrees.
The sign convention can be fixed by taking positive
first multiplication on each bar complex. Taking
cohomology over the field gives (3). For L inflated,
the differential on L^* uses only the base letters,
so the identical decomposition begins with L^*⊗O in
place of O. This proves (4) by the same calculation.

For clarity about these signs, with d positive on
base letters in O, the differential on degree-zero
module generators in the right differential graded
module L^*⊗O can be taken as **minus** the dual
action, extending by the Leibniz rule with d. Its
negative gives the just-described alternating complex
with positive first multiplication. Passing from one
to the other changes neither cycles nor boundaries
nor multiplication on their quotients.

In the case E_B is generated in degree one the algebra
in (3) therefore has the following interchange on
w∈Σ N_B(M) and x∈E_B¹,

    w x = w ▷ x + (−1)^|w| x w,                                     (6)

where ▷ on the right is the shifted module action.
This follows by choosing cycle representatives for the
two entries, using degree-one cycles among base letters.
The same identification by iterated commutators holds
for the action of an arbitrary element of E_B represented
by a cocycle in O, with the iteration extended linearly.
We will only need (6) when E_B is generated in degree one.

One further observation applies without degree-one
generation of E_B. If N_B(M) is generated by a given
set over E_B, then E_R is generated by E_B and that
set placed in the one-letter factor in (3). To see this,
one must know that applying ▷ by a cocycle a uses
only products with **cohomology** classes from E_B.
Give O the graded coproduct determined by making the
base letters primitive. This is a chain map since their
differentials are symmetric quadratic tensors, hence
primitive. The graded antipode S reversing words with
the usual signs, sending each letter to its negative,
is also a chain map, as can be checked on letters.
For homogeneous a one has

    w ▷ a = ∑ (−1)^{|w| |a₁|} S(a₁) w a₂,
                  where Δa=∑ a₁⊗a₂.                               (7)

This is (6) at the chain level on letters, extended
by direct multiplication on words with the graded
tensor signs. On cohomology the coproduct lands in
E_B⊗E_B by the field Künneth formula. Thus (7) proves
the assertion. Conversely E_R has E_B as a retract by
the ring maps.



## 3. The two Koszul rings

The square-zero ring B=k⊕k² with generators in degree
one has the linear resolution of k given by tensor
powers of its radical. The augmentation kernel is the
direct sum of two simples in degree one and the
resolution iterates this description. Its Yoneda algebra
is the free algebra on two degree-one generators by
the normalized bar complex. The shifted dual B^* with
top in degree zero has top of dimension two, radical
of dimension one, and first syzygy three simples in
degree one by the same inspection. Its series is

    2 + 3z/(1−2z) = (2−z)/(1−2z).

Tensoring these resolutions over k for the two factors
gives linear resolutions of k and the shifted C^* over
C. In particular C is Koszul with the stated series
and

    B_C(C^*;z) = (2−z)²/(1−2z)².
    D=E_C = k⟨x₀,x₁,y₀,y₁⟩/(y_j x_i + x_i y_j).

The last assertion follows either by the graded tensor
product or by dualizing the quadratic relations.
For a quick check in the bar complex, the duals to
the four products X_iY_j give the four displayed
relations. Diagonal classes are products of degree-one
classes by the bar degree constraint. All classes are
diagonal by Koszulness and the displayed quotient has
the same dimension series by the two-word basis.

The trace (a,φ)↦φ(1) on H gives a perfect symmetric
multiplication pairing and has top degree three.
The specified grading gives Hilbert function (1,8,8,1)
because C^* has dimensions 4,4,1 starting in degree one.
Equations (3)–(5) now give the formula for B_H(k;z).
All classes in E_H are diagonal, since C^* with generators
in degree one contributes label n+1 at degree n before
the suspension in (3). Hence H is Koszul too.


## 4. Modules and both directions of duality

Take the four matrices A_i,B_j from §4 of the free-kernel
note, using the negative sign in its algebra D. Write
u=dim U and v=dim V. Use a module P with degree-zero part
V^* and degree-one part U^*, with the X_i acting by
A_i^* and the Y_j by −B_j^*, killing U^*. All products
of two generators act by zero. The actions span U^*
by the joint-kernel assertion there. Also the images
of A₀ and A₁ together span V. In fact p=A₁(o),
and every other basis vector is reached as a coefficient
of an update as shown in §5 of that note. Such a
coefficient lies in the image of the corresponding
A_i. Consequently the socle is exactly U^*.
The endomorphism ring modulo the square-zero ideal
of maps from top to radical is the opposite of the
endomorphism ring of the arrow data. This follows by
writing endomorphisms relative to the two layers.
The absolute brick and orthogonality assertions there
prove all the claims about indecomposability and
distinction of parameters here, including on inflation.

In the exact sequence

    0 → U^* → P → V^* → 0

the first term is in degree one. The Ext connecting
map into k is the right D-linear map of that note,

    Φ: U⊗D → V⊗D,                   Φ=∑ A_i x_i − ∑ B_j y_j.

Indeed its degree-zero inputs give the pushouts by
the linear forms on U^*, with extension classes read
off from the four actions. Splicing gives the same
map in all degrees. Let K and Q be its kernel and
cokernel, with the source graded before giving Φ its
degree-one shift. By the cited free-kernel theorem

    K ≅ ⨁_{n:d_n=1} D⟨n⟩,                                         (8)

where ⟨n⟩ puts the free generator in degree n.
At cohomological degree n the classes from the top
have label n and the classes detected on the radical
have label n+1. This splits the long exact sequence
by internal degrees, giving

    N_C(P) ≅ Q ⊕ K

as graded right D-modules. Here Q is generated in
degree zero and K has labels one higher than its
cohomological degrees. In particular

    0 → K⟨1⟩ → U⊗D⟨1⟩ → V⊗D → Q → 0                                (9)

is a minimal free resolution over D, possibly with
infinitely many generators in the first term, since
all occurring n in (8) are at least two. Its dimension
series gives (2) for C.

For the dual shifted to start in degree zero, write
P^∨ with top U and radical V. The analogous matrix
has coefficients A_i^* and −B_j^*. It is **injective**
in every degree. Indeed, on a homogeneous source
of degree h, consider the terms of largest x-word
length a with any nonzero coefficients. At output
x-length a+1 only the x-terms on these components
contribute. They cannot vanish since A₀^* and A₁^*
have joint kernel zero and the first x-bit distinguishes
the two terms. Thus its kernel contributes nothing,
so P^∨ is linear and

    B_C(P^∨;z) = (u−v z) B_C(k;z).

Now (3)–(4) give all these conclusions over H as well.
The two summands of N_C(P) are simply induced along
D⊆E_H, and this is exact by the left freeness in (3).
The second summand is free with the same generator
degrees. All extra Yoneda factors lie on the diagonal.
In particular (2) and the asserted linearity of the
dual hold also over H.

We will also use the following observation. If a module
generated in degree zero over a standard graded
algebra has a linear resolution, then its Ext into
k is generated in degree zero over the Yoneda algebra.
Indeed in the normalized module bar complex a class
of label n at homological degree n is represented
by a functional on the degree-zero module part
and n letters of degree one. These functionals
are spanned by products of the degree-zero and
degree-one classes, since positive letters already
have their minimum total degree. This proves the
claim.


## 5. The linear part and the occurrence tests

Let F_• be a minimal graded free resolution of P over
A=C or H. Denote the A-free summands generated in
degree n in F_n by L_n and those in degree n+1 by
T_n, with a choice of homogeneous bases. These exhaust
the terms by §4. The L_n form a subcomplex L_•, since
maps from L_n to T_{n−1} would have entries of degree
zero and minimality forces zero there. Write T_• for
the quotient complex. Both complexes have linear
differentials. The linear part of F_•, obtained by
retaining just the entries of degree one, is their
direct sum. Equivalently one can take the associated
graded complex for the radical filtration shifted
at each homological degree. This gives the same
linear part, disregarding the separate internal shifts
of the summands.

Recall how to read these linear entries from splicing.
Multiplication by a class x∈Ext_A¹(k,k) on Ext_A^{n−1}(P,k)
is the connecting map for the extension of k by k
with radical action x∈(J/J²)^*. Lift a representative
out of F_{n−1} to the middle term using its chosen
top vector. Applying the differential out of F_n
then evaluates x precisely on the linear entries.
Thus the matrices of linear entries are dual to
the multiplication by the degree-one classes,
with source and target indexes dualized. Choices
of a uniform sign have no effect on the isomorphism
type of the complexes.

By (8) and its induced version, the part corresponding
to T_• is free as a right E_A-module, with one generator
for each index n with d_n=1. The preceding description
of linear matrices identifies T_• with the direct sum
of the minimal **linear resolutions of k** placed
at those indices, with the corresponding internal
shifts. One applies exactly the same description to
the free module E_A arising from the resolution of k.
At each homological degree only finitely many of these
summands occur. It follows that dim H_n(T_•)=d_n.
The homology sequence of

    0 → L_• → F_• → T_• → 0

gives dim H_n(L_•)=d_{n+1} for n>0. Thus the linearity
defect, the supremum of indices of nonzero homology
of the linear part, is as stated. The degree-zero
homology is nonzero since P is nonzero. The Ext
generation criterion also follows from (8), since
Q and its induced version are generated in degree zero.

We check the two occurrence tests. At n≥1 the kernel
of the linear part of the differential on the top of
F_n has dimension d_n. Indeed its dual is the cokernel
of multiplication by degree-one classes from degree
n−1. This equals the space of new generators in degree
n of N_A(P), since E_A is generated in degree one.
For the map (1), dualize Tor and use the projection
A/J²→k. A class in the top of F_n lifts to a cycle
modulo J² exactly when those linear entries vanish
on it. Boundaries have zero image in the top by
minimality. Hence the image rank is exactly d_n,
proving (1).

For C one has soc C=J². Put Y=ΩⁿP⊆J F_{n−1}.
The differential identifies the top of F_n with
the top of Y. The image of soc Y in that top
consists precisely of the classes annihilated by
the linear entries just used. Indeed an element
of Y lies in soc Y exactly when it lies in J²F_{n−1},
and changes by JY cannot affect membership there.
The dimension of the image of soc Y in its top
is the multiplicity of k as a direct summand.
Lift a basis of that image in the socle and project
the top onto its span to split off all those copies.
This proves the assertion on syzygies of P.

Over H, selfinjectivity identifies (1) with the rank
of the map

    Hom_st(ΩⁿP,k) → Hom_st(ΩⁿP,(H/J²)^*),

where Hom_st denotes morphisms modulo those factoring
through projectives. Indeed dimension shifting gives
the quotient by maps extending to the preceding
projective, and these are exactly the maps factoring
through projectives by injectivity. In this stable
category Ω is an autoequivalence, with inverse obtained
from an injective envelope. Thus each shift remains
indecomposable since P is indecomposable and nonprojective.
A minimal syzygy has no projective summand, since
such a summand would split out of the ambient projective
while lying in its radical. In particular the positive
syzygies are indecomposable even as modules.


## 6. Series and decision bounds

If infinitely many d_n are nonzero the exponents
in F have successive ratios tending to infinity.
The unit circle is a natural boundary for F and hence
for (2) after meromorphic continuation in the open
disk, by the elementary Fourier argument in
[the earlier fixed-algebra construction, §7](2027-01-01-090828-a-fixed-three-simple-koszul-algebra-that-reads-arbitrary-enumerations-in-its-betti-numbers.md#7-natural-boundary-and-decisions),
proved/agent. In particular the integer series is
not D-finite, and is transcendental. Over **any**
coefficient field the formal series F is transcendental
in this case. Indeed a nonzero polynomial equation
G(z,F)=0 would make G(z,F_j) divisible by z^{a_{j+1}}
for each truncation through the j-th nonzero exponent
a_j. Its degree is at most deg_z G+a_j deg_F G, so
for all large j the polynomial G(z,F_j) vanishes.
This gives infinitely many distinct roots in the
rational function field. Formula (2) transfers this
transcendence to all reductions as well. With finitely
many nonzero d_n the series are rational over every
coefficient field.

The lower bounds now follow from the exact enumeration
tests in §6 of the free-kernel note, including the
one fixed affine line over ℚ. For the promises about
bounds, arrange a single print on halting and none
otherwise, using one program per input or the common
line with a parameter for each program. A recursive
bound on the last occurrence or the finite defect
would decide halting by inspecting finitely many
degrees. All the upper bounds use finite linear
algebra in each degree over the prime field. One
computes the minimal resolutions, the images of
socles in tops, the linear part and the maps (1)
in each degree. Finite generation of N_A(P) asks for
a bound after which every degree is obtained from
the preceding one by multiplication by E_A¹.
Linearity and finiteness of the linearity defect
use respectively a universal test and a bound
followed by a universal test. Rationality, algebraicity
and D-finiteness ask for nonzero finite equations
followed by checking all coefficients, as explained
in the same earlier note. For reductions use the
finite coefficient field in the polynomial tests.
This proves the claimed upper bounds.
