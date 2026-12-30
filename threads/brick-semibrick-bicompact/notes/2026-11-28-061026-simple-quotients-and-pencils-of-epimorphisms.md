# Simple quotients and pencils of epimorphisms

Date: 2026-11-28T06:10:26+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let H be a locally coherent k-linear Grothendieck category over an infinite field. Fix a finitely presented object P. For an epimorphism u:P→Q to a finitely presented object and any v:P→Q, put

    E(u,v) = {λ∈k | v−λu is not epic}.

Count sizes in the nonnegative integers with ∞ adjoined. Thus an infinite set and an unbounded collection of finite cardinalities both have supremum ∞. For a simple S put D_S=End(S), acting on Hom(P,S) by postcomposition.

**Theorem.** The supremum of the sizes of E(u,v) equals both the supremum of the lengths of finite semisimple quotients of P and the sum

    Σ_S dim_{D_S} Hom(P,S)

over the simple isoclasses. Every finite subset of k of size at most this supremum occurs *exactly*. More generally, given independent rows P→S for each of finitely many simple types, arbitrary finitely many additional maps from finitely presented objects into their direct sum with the indicated multiplicities can be interpolated on a single finitely presented quotient of P. One may take this quotient to be a direct sum with the same multiplicities and realize matrix rank conditions on its summands.

## Interpolation on finite quotients

Choose distinct Sᵢ, finite positive integers rᵢ and rᵢ maps P→Sᵢ independent over Dᵢ for each i. The combined map a:P→V=⊕Sᵢ^rᵢ is epic. A proper image in the finite semisimple object V is killed by a nonzero map from V to one Sᵢ, which would give a dependence. The converse follows by the same row test. This proves the assertion about lengths of semisimple quotients.

Choose a finitely presented Pᵢ mapping onto each Sᵢ. The kernel is a directed union of finitely presented subobjects K. Indeed images of maps from finitely presented generators into Pᵢ are finitely presented by local coherence, and finite sums of such images are finitely presented. Hence Sᵢ is the directed colimit of the finitely presented quotients Pᵢ/K, with epic transition maps. Take the finite product of these indexing systems. Lift all components of a, and the components of the additional prescribed maps, to one stage. At that stage we have a map from P into a sum of the indicated powers. Its cokernel C is finitely presented. Its maps to the cokernels at all later stages are epic and their colimit is zero. Finite presentation of C makes one of these transition maps zero. Its target is therefore zero. At this last stage we have an epimorphism u:P→⊕Qᵢ^rᵢ with Qᵢ finitely presented and mapping onto Sᵢ. All the extra maps still lift at this stage.

Apply block scalar matrices to u. For arbitrary square k-matrices Lᵢ on the multiplicity spaces, taking v=(⊕Lᵢ)u makes E(u,v) the union of their eigenvalues in k. More generally for block matrices depending linearly on any number of scalar parameters, the exceptional locus is the union of their determinant loci. At a given parameter, row and column operations over k compute the cokernel as the sum of the Qᵢ with multiplicities equal to the coranks. This proves exact realization, including for a chosen finite subset when the supremum is infinite. The empty subset can use Q=0.

For the upper bound, a nonzero cokernel of v−λu is finitely presented and has a simple quotient. A nonzero finitely generated object has a maximal proper subobject by the directed-union criterion and Zorn's lemma. Thus for this λ some nonzero h:Q→S satisfies hv=λhu. Precomposition with u is injective. For distinct λ detected by the same S, the resulting vectors hu are independent over D_S. In fact a relation among them first gives the same relation among the h, and precomposing with v then gives the relation weighted by the λ. Iteration and the Vandermonde determinant give independence, also when D_S is noncommutative since the λ are central. Assigning each exceptional value to one detecting simple gives the upper bound.

## A fixed torsion pair of finite modules

Let A be a finite-dimensional k-algebra, (t,f) a torsion pair in finite left modules and (T,F)=(Gen t,t-perp) its extension to all modules. Use the HRS heart H in degrees −1 and 0. It is locally coherent and the small tilted heart consists of its finitely presented objects. Write G for the modules in F for which G[1] is simple, also called torsionfree almost torsion modules. For finite X take P=(X/tX)[1]. Its simple quotients are shifted simples G[1], since every quotient of P has ordinary degree-zero cohomology zero. The relevant Hom is Hom_A(X,G). [Saorín, §5](https://arxiv.org/abs/1605.02658v2) and [Sentieri, §2](https://arxiv.org/abs/2011.09253v1).

For finite Y and maps u,v:X→Y with coker u in t, define the exceptional scalars by coker(v−λu) outside t. The supremum for this test is exactly

    Σ_G dim_{End_A(G)} Hom_A(X,G).

Indeed passage to the ordinary torsionfree quotients of X and Y gives maps between their shifts in H. Such a map is epic precisely when its ordinary cokernel belongs to t, as follows from the tilted cohomology of its cone. Passing to the torsionfree quotients preserves this condition because the discarded image of tY is torsion. Conversely the finitely presented quotients constructed in the abstract proof have the form Y[1] with Y finite in f, and the maps lift to maps from X by precomposition with X→X/tX.

There is also a construction inside the particular Gᵢ. Regard a as an ordinary map X→V=⊕Gᵢ^rᵢ as in the row test. Then V/aX is in T. Let L be the product of the scalar matrix algebras Mat_(rᵢ)(k) acting on the multiplicity spaces. Choose a finite submodule Y of V containing L·aX and the images of any additional finite maps to be interpolated, such that Y/aX is in t. This is possible since V/aX is a directed union of finite torsion submodules. Put Z=L·Y. For each l in a basis of L the map Y→Z/Y induced by l kills aX. The images generate Z/Y, so Z/Y and Z/aX are in t. The matrix units give Z=⊕Eᵢ^rᵢ for finite submodules Eᵢ⊆Gᵢ. Thus one can interpolate arbitrary prescribed finite data while retaining the full scalar matrix actions. In particular for one G and r independent maps X→G there is a finite brick B in f and a map X→Bʳ with cokernel in t. Take any nonzero quotient B of E in f of least dimension. Every nonzero map from B to an object of f is monic, so B is a brick. The epimorphism Eʳ→Bʳ preserves the cokernel condition.

## Finite bounds and numerical torsion classes

At X=A the sum is the total endolength of the shifted simple modules. Over an algebraically closed field, if A is E-finite then this bound is finite at a given t precisely when t is functorially finite. For a functorially finite pair the tilted heart is a module category of a finite-dimensional algebra, with finitely many simple objects of finite ordinary dimension. In the other direction, a finite sum of endolengths allows only finitely many shifted simple types, and any infinite-dimensional term of finite endolength would be a generic brick. E-finiteness excludes those. Every finite module outside t maps nontrivially to one of the remaining finite modules G, since its nonzero torsionfree quotient shifted by one has a simple quotient. Therefore t is the left Hom-perpendicular to their finite direct sum, which is functorially finite under E-finiteness. [Fixed-algebra equivalences](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md) and [compact torsion pairs](2026-11-22-125003-ring-epimorphism-collapse-large-modules-t-structures-and-ziegler-spectrum.md).

For brick-finite A the least uniform bound on the original cyclic-quotient tests of Claim 250 is the largest sum of ordinary dimensions in a semibrick. The upper bound follows from the formula at t=T(Y/Aa), since its shifted simples are finite and mutually Hom-orthogonal. For the lower bound take any semibrick of finite bricks Bᵢ, set Y=⊕Bᵢ^(dim Bᵢ), and let a contain one basis of each Bᵢ across its copies. Evaluation at a is injective on maps Y→Bᵢ by orthogonality. Give each coordinate a different scalar and let b have the resulting rescaled entries. At each chosen scalar a coordinate projection detects the corresponding cyclic quotient outside T(Y/Aa). At every other scalar the diagonal change of coordinates identifies the quotient with Y/Aa.

A numerical torsion class illustrates why unbounded lengths of semisimple quotients need not give one infinite pencil. Take t defined by θ(Q)≥0 on every quotient Q, for a real additive weight θ. For a linear family w:X→Y, coker w is outside t exactly when some submodule N⊆Y contains wX and θ(Y/N)<0. For each of finitely many possible dimension vectors this incidence is closed over the projective submodule Grassmannian of Y. Its projection is closed over an algebraically closed field. Thus on any projective pencil with one point passing the test, the exceptional set is finite. The same proof works with strict positivity on nonzero quotients. For the three-arrow Kronecker algebra at the irrational weights (1+α,−1), the [explicit shifted simples](2026-11-18-120110-irrational-almost-torsion-bricks-for-the-three-arrow-kronecker-quiver.md) have infinite dimension and scalar endomorphisms. Even the sink simple X has infinite-dimensional Hom(X,G) there. At this one cut and this fixed source, every finite subset occurs exactly and every individual admissible pencil has a finite exceptional set.

## Canonical implications

Claim 253 identifies the exact bound seen at one torsion pair and preserves simultaneous matrix operations at finite stages. In a hypothetical counterexample the unbounded sizes at a non-functorially finite cut are realized already by finite pencils there. The irrational Kronecker example explains why, even at a single large simple, interpolating one more scalar at a time need never produce a pencil with infinitely many exceptional scalars. The implication from brick-infinitude alone is open.
