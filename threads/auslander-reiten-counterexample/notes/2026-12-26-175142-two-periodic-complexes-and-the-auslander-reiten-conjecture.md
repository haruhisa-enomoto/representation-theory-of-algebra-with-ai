# Two-periodic complexes and the Auslander–Reiten conjecture

Date: 2026-12-26T17:51:42+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

This is a proof from projective resolutions. It assumes quiver
representations, tensor products, long exact sequences of Ext and
the interpretation of Ext by splicing exact sequences. All modules
are finite left modules over finite-dimensional algebras over k.

**Theorem.** In characteristic zero take any algebra

    B = B₀ ⊕ B₁ ⊕ ⋯,        B₀=k,       B≠k,

with multiplication respecting degrees, and suppose B is
self-injective. There is a construction from B of an ordinary
algebra Λ and a module C over it such that N=Ω³C is nonprojective
and

    Extⁱ_Λ(N,N) = Extⁱ_Λ(N,Λ) = 0       for all i>0.

Here Ω means the kernel of a projective cover. Thus N contradicts
the Auslander–Reiten conjecture. For example take B=k[z]/(z²)
with z in degree one. One may use k[z]/(z^b) for every b≥2,
an exterior algebra on any positive number of generators, or two
different inputs for the two copies used below.

Why use two-periodic complexes? A short
exact sequence represents a class of degree one. Tensor two such
classes x,y over k and their product xy has degree two. In the
category of two-periodic complexes there is a second, universal
class t of degree two, even over a field. An exact functor
on modules can extend to periodic complexes so as to replace
t by t+xy. We will compare two restrictions to a tensor product,
one using each choice of period. Their common extensions and the
failure of their images to span are both measured by

    (t+xy)^m − t^m = m xy t^{m−1}.

A separate calculation is needed for the regular module. We will
reduce it to one tensor product and show that this product
vanishes by the action on the socle of B.

## 1. Two restrictions to a tensor product

Write [U,V] for all the Ext groups from U to V, including Hom.
For the moment take two modules M_i over R_i such that

    [M_i,M_i] = k·1 ⊕ k·x_i,        |x_i|=1,
    Extʲ(M_i,R_i)=0                 for j≥2.                             (1)

We need a functorial first extension on one side. Specifically
suppose there is a natural exact sequence of exact functors
on R₁-modules

    0 → Id → E → Id → 0

whose value at M₁ represents x₁. The other extension can be any
representative 0→M₂→Y→M₂→0 of x₂. We produce all this data from
B in §5.

Write ⊠ for external tensor product over k. Put

    R₀=R₁⊗ₖR₂,       W=M₁⊠M₂,           x=x₁⊠1,     y=1⊠x₂.

Tensoring projective resolutions and applying Hom gives

    [W,W] = k·1 ⊕ k·x ⊕ k·y ⊕ k·xy.

Products use the usual signs of the tensor complex. In particular
x²=y²=0 and (xy)²=0. The two functors

    F₁(U)=U⊠M₂,                  F₂(V)=M₁⊠V

carry M₁,M₂ to W. The most basic way to compare the resulting
extensions of W is the difference of the two maps

    [M₁,M₁] ⊕ [M₂,M₂]  →  [W,W].

The kernel consists of common scalars and the cokernel is the
line spanned by xy. This computation explains the choice of the
two functors.

Here is the category in which a difference like this computes
self-extensions. Given exact functors F₁,F₂ as above, a diagram
has modules at the three vertices and maps

    F₁ U₁ → V ← F₂ U₂.

These are modules over the triangular algebra Γ with diagonal
R₁,R₂,R₀ and bottom row F₁(R₁), F₂(R₂), R₀. The first two entries
have right actions by functoriality on right multiplications.
For instance F₁(U)=F₁(R₁)⊗_{R₁}U by free presentations. Thus
ordinary multiplication by the bottom row gives precisely the
two structure maps. The same description works throughout for
any given pair of exact k-linear functors.

Write J_i for the operation of putting a module at end i together
with its image in the middle and the identity map. Write J₀ for
insertion just in the middle. Maps out of J_i are calculated by
looking at vertex i, also for i=0. These functors are exact and
take projectives to projectives, so the same rule holds for Ext
by inducing a projective resolution.

Let X have M₁,M₂ at the ends, W in the middle and both maps the
identifications. Then

    0 → J₀ W → J₁ M₁ ⊕ J₂ M₂ → X → 0                                   (2)

is exact, using w↦(w,−w) and addition in the middle. Mapping
(2) to X gives exactly the difference above, since restriction
of an extension from end i to the middle applies F_i. Thus each
kernel contributes to [X,X] in its degree and each cokernel one
degree later. In particular [X,X] consists of the identity and
one class in degree three. This is the calculation usually
described as the join of two circles.

We now use the same kind of diagram on periodic complexes.
The degree of the cokernel, two, determines the period to use.

## 2. How an exact functor can move a period

A two-periodic complex over A is

    V₀ → V₁ → V₀

repeated, with both composites zero. Use all chain maps.
This is an ordinary module over A⊗D, where D has arrows
0→1→0 with both paths of length two zero. Write S U for the
stalk U at zero and D_i U for the disk having U at both
positions, the arrow starting at i the identity, the other zero.
A map out of D_i U is specified by a map out of U at position i.
Thus D_i takes projectives to projectives. There is an exact
sequence

    0 → S U → D₁ U → D₀ U → S U → 0.                                    (3)

Call its class t_U, or just t. For U=k over k, repeating this
sequence is a projective resolution over D. Applying Hom to S k
gives k in each even degree and zero in each odd degree. Splicing
by (3) advances by one period. Tensoring that resolution with a
projective resolution over A therefore gives

    [S U,S V] = [U,V][t],                |t|=2.                          (4)

The variable commutes with coefficients because its degree is
even. The maps on coefficients are represented by stalks.

Consider any exact F:A-mod→A′-mod and any two-extension of F
through exact functors,

    0 → F ─i→ E₁ ─b→ E₀ ─p→ F → 0.                                    (5)

**Rule.** There is an exact functor T on two-periodic complexes,
from A to A′, taking S U to S F U and acting on (4) by F on
the coefficients and

    t_U ↦ t_{F U} + the value of (5) at U.                               (6)

Here is the entire construction. We prescribe the images of
the two disks in (3), writing each periodic complex starting
at position zero. Dependence on U is suppressed.

    T D₀ = W₀ = (E₀ ─1→ E₀ ─0→ E₀),
    T D₁ = W₁ = (E₁ ─b→ E₀ ─ip→ E₁).

The map W₁→W₀ is (b,1). Its kernel is S F by i, its cokernel
S F by p. Use the map (ip,0) in the other direction, obtained
by going through S F. Both W₀ and W₁ are acyclic, meaning
that all kernels equal the corresponding images.

To justify the prescription, evaluate at A and take the sum of
the two columns W₀(A),W₁(A). Right multiplications supply the
right A-action, and the two column maps supply the right action
of D. The composites vanish and the actions commute. Each row
across the two columns is an exact repeating sequence of right
A-modules. At position zero it is (5) repeated through F, and
at position one it alternates the identity and zero. These rows
split into right disks with projective right A-coefficients.
Indeed exact functors are tensor with bimodules projective on
the right, by free presentations and exactness. The sequence
(5) on A splits step by step on the right, starting at p.
Thus the bimodule just given is projective over A⊗D on the
right. Tensor with it to obtain T. This sends the two disks
to the prescribed columns, by presentations over A. Taking
the cokernel of the disk map gives the claimed action on
stalks.

To prove (6) apply T to (3). In degree two (4) has just two
summands. Evaluation at position zero reads the coefficient
extension, which is (5). The coefficient of the period is read
by the two successive connecting maps on homology of periodic
complexes. For (3) these give the identity. For an extension
represented entirely by stalks they give zero. In our two
columns lift a vector along p at position zero of W₀. Apply
the identity arrow there, lift by the identity at position
one of W₁ and return by ip. After identifying the kernel by
i this recovers the vector. Thus the period coefficient is
the identity. This proves the rule.

## 3. The module with no positive self-extensions

Apply (5) to the first functor of §1, using

    0 → U⊠M₂ → E(U)⊠M₂ → U⊠Y → U⊠M₂ → 0.                              (7)

The middle map projects and then includes. This is a splice
of the two first extensions, so its value on M₁ gives xy,
up to the choice of sign of a generator. Use the resulting
T₁ on the first arrow. On the second take T₂ to be F₂
applied term by term, which leaves the period unchanged.

The algebra Λ of the theorem is now specified by §1. The
diagonal algebras are R₁⊗D, R₂⊗D, R₀⊗D and the two functors
are T₁,T₂. The module C has the three stalks S M₁, S M₂, S W,
with their identity comparisons. Use primes for induction
in this new diagram. The analogue of (2) is

    0 → J′₀ S W → J′₁ S M₁ ⊕ J′₂ S M₂ → C → 0.                           (8)

Mapping into C, the difference map of §1 becomes

    (k⊕kx)[t] ⊕ (k⊕ky)[t] → (k⊕kx⊕ky⊕kxy)[t],
    (p+x u, q+y v)         ↦ p−q + x u−y v + xy p′,

where p,q,u,v are polynomials. Indeed p(t+xy)=p(t)+xy p′(t)
and x(xy)=0. In characteristic zero this map is onto. Given
the desired coefficient of xy, first choose an antiderivative
p, then use q for the scalar coefficient. The kernel consists
of the common constants, by the same derivative test. Hence

    End_Λ(C)=k,                 Extⁱ_Λ(C,C)=0  for all i>0.               (9)

In characteristic p>0 the common p-th powers already give a
positive kernel. This is exactly where this proof uses the
characteristic.

The projective dimension of C is infinite. Restricting to
the first end takes projectives to projectives and gives
S M₁, which already over D is a nonempty sum of copies of
the nonprojective periodic simple S k.

## 4. The regular module and the third syzygy

There is one further test on each input. Write

    U_i = Ext¹_{R_i}(M_i,R_i),            L_i = U_i ⊗_{R_i} M_i.       (10)

Here U_i is a right module by multiplication on the regular
module. Assume L₁=L₂=0. Section 5 will verify this assumption.

### Maps into projectives

For an acyclic two-periodic complex V over A put ZV=ker(V₀→V₁).
There are natural isomorphisms

    Extʲ_{A⊗D}(S M,V) = Extʲ_A(M,ZV).                                   (11)

For Hom this just says the image lies in the cycles. For a
projective M all positive groups on the left vanish, by applying
Hom from the repeated disks of (3) and using acyclicity.
Resolving an arbitrary M by projectives and inserting stalks
now computes the left side by (11) in degree zero. Equivalently
use the short exact sequences of successive syzygies of M.

Every projective Λ-module is a summand of sums of

    J′_i D_j R_i       (i=0,1,2,    j=0,1).

Each entry is acyclic by §2. For j=0 the cycles at zero vanish
everywhere. For j=1 the cycles in the middle are, respectively,

    R₀,                 R₁⊠M₂,                 M₁⊠R₂.

In particular for W₁ in §2 the cycles are the image of i, a
copy of F. These identifications respect right multiplication
by the corresponding R_i.

Mapping (8) into these projectives and using (11) gives

    [C,J′_i D₀ R_i]=0,                  Ext^{>3}_Λ(C,Λ)=0.               (12)

Indeed the end calculations vanish above one by (1). The
middle calculations vanish above two by tensoring the two
resolutions and using (1). The long exact sequence adds at
most one degree. In degree three the middle calculation in
degree two gives the entire result. Write U=Ext³_Λ(C,Λ).
Its components as a right module at position one, listed
in order i=0,1,2, are therefore

    U₁⊠U₂,        U₁⊗ₖ k x₂,        k x₁⊗ₖ U₂.                           (13)

For the ends only the corresponding R_i acts. All components
of U at position zero vanish.

### What the last obstruction is

Write K_j=Ωʲ C, K₀=C, and take the cover sequences

    0 → K_{j+1} → Q_j → K_j → 0.

The cover Q₀ uses only disks starting at zero. Indeed induce
the disks starting at zero on projective covers of M₁,M₂.
This maps onto C, including in the middle by exactness and
the identity comparisons. The cover is a summand. Its entries
are disks starting at zero, also in the middle. Thus [C,Q₀]=0
by (12).

Put N=K₃. The short exact sequences now give

    Ext^{≥2}(C,K₁)=0,
    Extʲ(C,Q₁) → Extʲ(C,K₂)      is an isomorphism for j≥3,
    Ext^{j+1}(C,K₃) = coker(Extʲ(C,Q₂) → Extʲ(C,Q₁))   for j≥3.

For the first line use (9), for the last use (12). Now
shifting the first variable three times give

    Ext^{>0}(N,Λ)=0,        Ext^{>1}(N,N)=0,
    Ext¹(N,N) = U ⊗_Λ K₁.                                               (14)

For the last equality, Ext³(C,Q)=U⊗_Λ Q for each finite
projective Q, by additivity starting with the regular module.
Take the cokernel using Q₂→Q₁→K₁→0.

To calculate that tensor product it suffices for vanishing to
use the three diagonal algebras R_i⊗D. Tensoring over Λ imposes
further relations on their direct sum. At every vertex the
arrow from position zero to one of Q₀ is an isomorphism.
The module C has zero in position one. Consequently the
cokernel of the arrow 0→1 on K₁ is precisely the module of C
at zero, namely W,M₁,M₂ respectively. Since U is supported at
one, tensoring over the diagonal uses exactly these cokernels.
By (13) the three contributions are

    L₁⊗ₖ L₂,           L₁⊗ₖ k x₂,           k x₁⊗ₖ L₂.

They vanish since L₁=L₂=0. This proves all the required
vanishings. The infinite projective dimension in §3 proves
nonprojectivity of N. The choice three comes from the two
degree-one bounds on the factors and one step in (8).

## 5. The input from a graded self-injective algebra

Take B as in the theorem. Choose q=2, or any element of k*
of infinite order, and let σ multiply elements of degree j
by q^j. Write T V for V with its action precomposed by σ.
Let K=B/B_{>0}=k be the simple. It satisfies T K=K.

Compare the identity of B-modules with T by taking diagrams

    (V,W, f:V→W, g:T V→W).

This is the same triangular construction as in §1 with two
parallel arrows from one end. Write R for its algebra and
M=(K,K,1,1). Write J for induction from the first vertex,
so J V=(V,V⊕T V) with the inclusions, and J′ for induction
just at the second vertex. There is a short exact sequence
of diagrams over B,

    0 → J′(K⊕K) → J K ⊕ J′ K → M → 0.                                 (15)

At the second vertex the surjection adds the three copies
and the kernel sends (v,w) to (v,w,−v−w). As in §1 the
inductions are exact and preserve projectives. Mapping (15)
into a diagram (V,W,f,g) therefore gives the comparison

    [K,V] ⊕ [K,W] → [K,W] ⊕ [K,W],
    (u,v)          ↦ (f u−v, g T(u)−v).                                (16)

### The self-extensions and the functorial class

For target M the difference of the two outputs in (16) is
u−T(u) on [K,K]. On degree zero T acts identically. On all
positive degrees it has no fixed vectors. Indeed choose a
graded minimal projective resolution of K, by lifting homogeneous
bases modulo the radical B_{>0} at each step. Each kernel lies
in the radical times the preceding projective. Thus all the
generators in positive steps have strictly positive internal
degrees. The map from the resolution to its twist multiplying
a vector of degree j by q^j is B-linear and lifts the identity
of K. Hom into K has zero differentials by minimality. A map
reading a generator of degree j therefore has eigenvalue q^j
under T, as claimed.

So (16) has one-dimensional kernel and cokernel in degree
zero and is invertible in every positive degree. It follows
from (15) that [M,M] consists of one line in degrees zero
and one. To obtain the natural self-extension of the identity
functor double both entries of a variable diagram, using

    ( f  0 )                  ( g  g )
    ( 0  f )       and        ( 0  g )

as arrows, and double maps diagonally. Inclusion of the first
copy and projection to the second give the required sequence
of exact functors. At M the sequence does not split. A splitting
would use identical sections at the two vertices by the first
arrow, which is impossible by the extra entry on the second.
This gives the generator required for (7).

### Why the tensor in (10) vanishes

The two projective columns J B and J′ B have injective B-modules
at their vertices since B is self-injective. Equation (16)
therefore gives zero Ext above one into R.

It remains to know the right R-module U₀=Ext¹_R(M,R).
Let z span the left socle of B. This is a line since B
is local and its indecomposable projective is injective.
The top nonzero graded part is in the socle, so z has a
degree s>0. Compute U₀ by the cokernels of (16) in degree zero.

* For target J′ B the answer is two copies of k z modulo the
  diagonal. Use the difference of the two coordinates.
* For target J B the two outputs take values in the socle
  of B⊕T B. Subtracting them removes v and leaves the quotient
  of k z⊕k z by the line (z,−z), coming from u. Thus the
  classes of (z,0) and (0,z) are equal and nonzero.

The two projective maps J′ B→J B corresponding to the arrows
take 1 to (1,0) and (0,1) in B⊕T B. On z these maps take
values (z,0) and (0,σ z)=(0,q^s z). Hence right multiplication
on U₀ by the two arrows acts between its two lines by

    1,        q^s.

On M both act by 1. In U₀⊗_R M there is initially at most
one generator from each vertex. The first arrow identifies
them and the second identifies one with q^s times the other.
Since q^s≠1 they both vanish. This proves the vanishing in (10). Use this
construction twice, and §§1–4 prove the theorem.

## 6. Relation to the other proofs

The [graded input](../CLAIMS.md#25-graded-self-injective-algebras-supply-circle-modules),
the [join](../CLAIMS.md#26-self-extensions-and-the-regular-dual-of-a-join)
and the ordinary comparison of [two periods](2026-12-25-123731-a-commuting-square-adds-a-yoneda-product-to-a-period.md)
were already available. The point here is to connect them through
a general rule for exact functors and to reduce the regular test
for this family to the two actions on the socle. No calculation
of a third Hochschild cohomology group, of a singularity category
or of tensor products of unbounded complexes enters this proof.

[All even periods](2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#1-what-is-classified) admit a classification
of the changes made by exact functors. The [general criterion](2026-12-26-162315-affine-changes-of-a-period-and-the-action-on-the-last-extension.md#1-statement)
also explains why the argument with the two terms in §3 cannot
work in positive characteristic. There is a different construction
for [a unit of infinite order](2026-12-26-162315-relative-self-extensions-as-the-self-extensions-of-one-module.md#4-odd-spheres-and-fields-with-a-unit-of-infinite-order).
It requires extra algebra. The last computation of this note, by
itself, does not fix the derivative in characteristic p.
