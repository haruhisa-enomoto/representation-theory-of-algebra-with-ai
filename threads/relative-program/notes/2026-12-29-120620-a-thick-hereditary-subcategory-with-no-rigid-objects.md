# A thick hereditary subcategory with no rigid objects

Date: 2026-12-29T12:06:20+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be basic finite-dimensional over an algebraically closed
field k. Given a sincere finite right A-module W, consider the
full subcategory of finite left modules

    X = {N | Tor₁ᴬ(L,N)=0 for every right submodule L⊆W}.

This is extension-closed. Equivalently W ⊗ d is injective for
a minimal projective presentation d:P₁→P₀ of N. Indeed injectivity
persists on submodules. Conversely a kernel element supported on
a submodule L of least length comes from L ⊗ ker d by Tor vanishing.
Minimality gives ker d ⊆ (rad A)P₁, so the element is supported on
L(rad A), a contradiction if nonzero.

**Theorem.** Suppose the left Hom-perpendicular of W fails to be
functorially finite. There is a finite right A-module Y such that

    D = {N∈X | Y ⊗ N=0}

is nonzero, hereditary with its induced exact structure, and thick
in the ambient module category. Here thick means closed under
summands and two out of three in short exact sequences. D is also
closed under all quotients that belong to X. Every nonzero object
has a nonsplit self-extension.

There are a right module U and a natural automorphism z of
E=U ⊗ − on D such that the underlying vector space on D has a
functorial flag with a fixed positive number of successive layers,
each naturally E. E is exact and detects injections and surjections.
All ordinary composition vectors in D are multiples by dim E of
one fixed vector.

There are |k| distinct indecomposables in D on whose arbitrary
finite sums **all quotients in X split**. They can be taken at
one fixed dimension with pairwise disjoint spectra of z. On their
additive closure any product of l radical maps is zero, where l is
the number of layers. More precisely, at every large prime m
different from the characteristic the general presentation of class
mθ specified below has the splitting property. Either it is
indecomposable or it is a sum of m indecomposables of E-dimension one.

Thus we obtain a hereditary exact category inside a module category.
Its simple objects need not be bricks in the ambient module category.
See the [return to the hull](2026-12-29-120620-recovering-a-subcategory-of-the-hull-by-a-torsion-radical.md) for its intrinsic consequences.

## 1. One test

We use the [existence theorem for a weight and a sincere submodule](2026-12-29-100121-one-tensor-test-by-equality-of-composition-vectors.md).
Write t for strict positivity on nonzero quotients for the resulting
primitive integral weight θ, F for nonpositivity on submodules, J
for the weight-zero part of F and H=F[1] ∗ t for the HRS heart.
Thus W∈F, some S⊆W is in J, and [S] is interior to the cone of
semistable classes in the hyperplane θ=0. The length category H/J[1]
has just one simple s of multiplicity function θ on the heart, with
infinite-dimensional endomorphism ring. Both signs occur.

For a right module R write K(R),C(R) for the kernel and cokernel
of R ⊗ d. Thus C(R)=R ⊗ N. A test on R asks for both to vanish.
We can require tests on any fixed finite list in J using a single
Y in J with [Y]=b[S] for a positive integer b. Subtract a small
rational multiple of the sum of the listed classes from [S],
express the result by a rational positive combination in the cone,
and clear denominators. Take Y containing the list as summands.

On X, testing Y amounts to C(Y)=0. Indeed Y ⊗ d is then onto,
whereas Sᵇ ⊗ d is injective, with the same source and target
dimensions. This proves the assertion and closure under X-quotients.

## 2. A flag on the module itself

We explain which finite tests suffice. This is the [pencil argument](2026-12-29-095710-lemma-two-by-a-pencil-of-extensions-and-a-trace.md#1-a-pencil-and-generation-by-short-exact-sequences)
with the flag kept in the ordinary vector space of N.

Take representatives V in t and U[1] in F[1] for s, and a pencil

    0 → U → Y_α → V → 0,       Y_α∈J for each nonzero class.

As in the cited argument, use two independent maps V→U[1] in the
Serre quotient represented on common modified representatives. Both
signs give representatives by lifting a simple subobject or quotient
from an ordinary simple of the corresponding sign, shifted for the
negative one. Testing the middle terms of the two basis classes gives
K(U)=C(V)=0 and two isomorphisms K(V)→C(U). Their ratio z acts on
E=C(U). For each fixed λ∈k one further semistable test makes z−λ
invertible by linearity of the connecting maps.

For any fixed list of right modules R we can require finitely many
more tests in J so that

    R in t  ⇒  C(R)=0 and K(R) has θ[R] successive layers E,
    R in F  ⇒  K(R)=0 and C(R) has −θ[R] successive layers E.

All flags are functorial for maps of presentations, with every
layer map the ordinary map on E. For the first base case R∈J
test R itself. At absolute weight one identify its representative
in the Serre quotient with the fixed one of opposite sign. By the
fraction formula, a map from the positive representative to the
shifted negative one is represented on a subobject of the first
and a quotient of the second, unchanged after localization. The
changes are ordinary surjections with kernels in J. An isomorphism
gives an ordinary extension with middle in J since the new positive
representative has no nonzero J[1]-subobject. Test those kernels and
that middle. This gives the claimed identifications by the snake lemma.

For larger weight lift a simple subobject of the image of R in t
or a simple quotient of the image of R[1] for R in F. The ordinary
maps have forms V′→R or R→U′ respectively, with V′ or U′ of absolute
weight one. In both cases the kernel lies in F and the cokernel in t
by ordinary cohomology. Their absolute weights sum to |θ[R]|−1.
Use induction on these two objects and the two exact sequences at
the image. For example for R→U′ with kernel B and cokernel T, we get

    K(R)=0,
    0 → K(T) → C(im) → E → 0,       0 → C(B) → C(R) → C(im) → 0.

For V′→R one gets C(R)=0 and the successive pieces E,C(B),K(T)
of K(R). This proves the assertion. For general R use its torsion
sequence, giving K(R)≅K(tR), C(R)≅C(R/tR).

Use this construction for the right regular module, its indecomposable
summands, all ordinary simples and W. The regular module gives (1)
of the [flag theorem](2026-12-29-120620-irreducibility-over-a-function-field-forces-splitting-on-all-powers.md) on N=C(A). These flags are natural for
module maps by lifting to presentations. In particular the value on
each indecomposable right projective gives a fixed multiple of dim E,
proving proportionality of composition vectors. On the ordinary simples
the differential vanishes by minimality. Thus the two projective
terms are disjoint and

    [P₁]−[P₀] = (dim E) θ

in tensor evaluation coordinates. A surjection or injection of modules
in D acts that way on E by the last or first layer. Conversely the
same follows by the flags. The flags on simple evaluations thus
give the corresponding surjection or injection on the tops of both
projective terms of any lift. Such maps of projectives are split
epic or split monic respectively by lifting inverses on tops and
nilpotence of the radical. On W we have the same flag statement for
C(W). All the tests just specified are included in Y.

## 3. Thickness and heredity

D is closed under extensions by Tor and right exactness, and under
summands. For a monomorphism in D lift to presentations. The term
maps are split monomorphisms by §2. Take their cokernel complex.
It presents the ordinary cokernel and passes the test on Y. Its
W-differential is injective since the map on C(W) is injective.
Hence the ordinary cokernel belongs to D. Removing redundant parts
of a presentation preserves the tests.

For an epimorphism in D take the kernel complex of a lift between
minimal presentations. The term maps are split epic. Again the
complex passes both tests. Its cokernel maps onto the ordinary
kernel. This is an isomorphism. Indeed on tensoring the complexes
with A the map on K(A) is onto by the flag of §2. This proves
thickness. E is exact on D by the flags and additivity of ordinary
dimension.

Here is the precise relation with complexes. In the homotopy category
of projectives use degrees −1,0 and the extension-closed subcategory
of complexes passing injectivity on W and bijectivity on Y. It
is extension-closed by the cohomology sequences. After removing
contractible summands every presentation is minimal by sincerity
of W, since any redundant relation would violate injectivity.
Cokernel is full by lifting and reflects isomorphisms by minimality.
It takes triangles within this subcategory to short exact sequences.
In fact E on the cokernels gives a short exact sequence by K(U)=0,
and §2 then gives injectivity on the ordinary first map. Exactness
elsewhere is ordinary cohomology.

Conversely every short exact sequence in D comes from a triangle
by the projective horseshoe construction. Thus for presentations
d_N,d_M of members of D there is a natural isomorphism

    Hom_K(d_N,d_M[1]) ≅ Ext¹_A(N,M).                               (2)

Indeed the map taking the cokernel sequence is compatible with
pushouts and pullbacks by maps of triangles and hence is linear.
If the sequence splits, lift a section and invert the resulting
composite by reflection of isomorphisms. This proves injectivity.
To see heredity of D, given an extension by the last term of a
short exact sequence, lift it to one by the middle term using (2)
and the vanishing of Hom into shift two for two-term complexes.
All middle objects remain in D. Thus Yoneda products of two
extensions vanish in D.

## 4. Irreducibility and self-extensions

Take the disjoint projectives of difference θ, and all maps between
their m-fold sums. The fixed tests pass on a nonempty open for all
large m by the [incidence estimate](2026-12-29-095710-lemma-two-by-a-pencil-of-extensions-and-a-trace.md#3-the-operator-on-a-general-presentation).
This works also with the extra test for z−λ for any fixed λ.
In particular D is nonzero and the number of layers on N is positive.
The modules, E, flags and z are rational on constant-rank opens,
since the constructions are kernels, cokernels and induced maps
of finite-dimensional vector spaces.

If some nonzero N were rigid, take an eigenvalue λ of z there.
All powers of its presentation have open orbit under basis changes
of the two projectives. Indeed the cokernel of the tangent map is
the left side of (2) for the power, hence zero. Explicitly the
tangent map at d takes (u,v) to u d−d v, exactly the homotopy
relations. Surjectivity implies dominance by the Jacobian criterion
on the smooth source and target. For a sufficiently large power
the orbit would meet the open with z−λ invertible, impossible.
This proves the asserted nonrigidity.

For all sufficiently large primes m different from the characteristic,
the characteristic polynomial of z is irreducible and separable over
the function field by the [determinant argument](2026-12-29-095710-lemma-two-by-a-pencil-of-extensions-and-a-trace.md#3-the-operator-on-a-general-presentation).
In brief, scalar matrices act with weight one on E and trivially on
the parameters under simultaneous conjugation of the m copies. A
rational equivariant subspace has dimension divisible by m by taking
a primitive polynomial generator of its determinant line. Thus the
kernel of an irreducible factor evaluated at z is all of E. The
operator is generically nonscalar by block sums and the extra tests,
so primeness gives the degree m. Apply the [flag theorem](2026-12-29-120620-irreducibility-over-a-function-field-forces-splitting-on-all-powers.md)
and choose |k| points with disjoint spectra. Each previously used
eigenvalue excludes a proper closed set, and fewer than |k| such
sets cannot cover an affine open over k by induction on the number
of coordinates.

Take one indecomposable summand per point. Spectra on these objects
are simple and pairwise disjoint. Every radical morphism between
them acts by zero on E. Between different objects this follows
from the spectra, and a radical endomorphism acts nilpotently and
commutes with a diagonal operator with distinct eigenvalues. Thus
each radical map lowers the flag by one, giving the uniform bound.
