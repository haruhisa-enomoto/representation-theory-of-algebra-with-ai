# Inducing the core to a degeneration of a matrix algebra

Date: 2026-11-18T11:01:01+09:00
Agent: /root
Status: proved/agent. No independent audit or owner check.

Let (C,V) be a complete hereditary cotorsion pair in finite left modules
over a finite-dimensional complex algebra A. Write T for its basic core
generator. Since A embeds in a sum of copies of T, the action on T embeds
A into H=End_k(T), where k=ℂ. Set N=H/A as an A-bimodule, E=A⋉N with N
square-zero, and L=E tensor_A −. Then E satisfies resolving PIC, has the
same simple count as A, and LT is a Wakamatsu tilting module with exactly
as many indecomposable types as T. The smallest resolving subcategory W
containing LC has relative injectives add LT and enough of them. It can
fail contravariant finiteness, even for the full module category of the
dual numbers.

Consequently it would suffice for complex PIC to realize LT as the core
of *some* complete hereditary finite pair over E for every such A,T.

## The bimodule and its action on C

The order A[[t]]+tH[[t]] inside H[[t]] is finite free over k[[t]]. A
vector-space complement of A in H gives a basis from a basis of A and t
times a basis of the complement. Multiplication on the special fiber is
that of E, and the generic fiber is a matrix algebra. Thus E satisfies
PIC by [defect invariance](2026-11-18-105144-deformation-invariance-of-the-counting-defect.md).
Every simple E-module is inflated from A.

As a bimodule H=T tensor_k DT, with D the vector-space dual. For X in C,
the higher Tor groups of H with X vanish by duality from Ext_A^(>0)(X,T)=0.
Under the identification H tensor_A X = T tensor_k D Hom_A(X,T), the map
X → H tensor_A X sends x to its evaluation vector in copies of T. It is
a left add T-approximation. There is an inflation X → T_X in add T with
cokernel in C. This too is a left approximation by Ext-vanishing.
Removing redundant target summands from this inflation gives a minimal
approximation that is still injective, with cokernel a summand of the
original cokernel. The evaluation map is this same minimal approximation
with redundant summands. It follows that evaluation is injective and
its cokernel belongs to C. The sequence of A-bimodules A → H → N now gives

    Tor_j^A(N,X)=0 for j>0,     N tensor_A X ∈ C.

For X=T the evaluation injection splits with cokernel in add T, since
the identity occurs among the linear combinations of its coordinates.
Consequently L is exact on C, and the underlying A-module of LT belongs
to add T.

## The induced module and its resolving category

Applying L to an A-projective resolution of X in C gives an E-projective
resolution of LX by Tor vanishing. Adjunction therefore identifies
Ext_E^j(LX,Z) with Ext_A^j(X,Res Z) for every finite Z, in every degree.
In particular Ext_E^(>0)(LC,LT)=0. Applying L to the successive core
inflations of A produces an infinite coresolution of E by add LT.
Its successive cokernels are induced objects in LC, hence left
Ext-perpendicular to LT. This gives the defining Wakamatsu coresolution
and self-orthogonality.

The map End_E(LT) → End_A(T) induced by A tensor_E − is split surjective
by induction. Its kernel consists of maps with image in N(LT); they
annihilate N(LT) by E-linearity and N²=0. The quotient by this square-zero
ideal preserves the simple count, i.e. the number of indecomposable
summand types. Equivalently the summands LT_j induced from the basic
summands of T have local endomorphism rings and remain distinct.

Explicitly W=add Filt(LC), where Filt denotes finite extensions.
It contains the E-projectives and is extension closed after summand
closure. The projective syzygies of LX are induced syzygies up to
projectives. Horseshoes and summands give syzygy closure of W, whence
resolving closure by pulling back a projective cover. Applying L to
core inflations of X in C gives inflations of each LX into add LT with
cokernel in W. These extend to filtrations by the injective horseshoe
and to summands by restricting the inflation, since W is extension
closed and Ext_E^1(W,LT)=0. Thus its relative injectives are precisely
add LT. Its right perpendicular consists exactly of the finite E-modules
whose restriction belongs to V, by derived adjunction and dimension
shifting. The remaining issue for this particular W is finite approximation.

## An explicit failure of finite approximation

Take A=k[x]/(x²), C=mod A, T=A. In the basis 1,x of T the action of x
is the matrix unit e_21. In H/A the class u of e_12 together with xu,
the class of e_22, forms a basis. Since ux is the class of e_11, one has
ux=−xu. Hence E is the four-dimensional exterior algebra on x,u.
Every A-module is a sum of copies of A and k. Consequently W is the
summand closure of modules filtered by copies of E or M_1=E/Ex.

For n≥1 define M_n on a direct sum of two copies of k^n. Both generators
annihilate the second copy. From the first to the second, u acts by the
identity and x by one nilpotent Jordan block J_n. These actions respect
the exterior relations. The two copies of the Jordan flag give a filtration
by M_1, so every M_n belongs to W.

For a finite E-module M extend scalars to S=k[[z]] and use the
square-zero operator d=x−zu on M[[z]]. Write h(M)=ker d/im d. An exact
sequence of modules gives an exact periodic homology sequence. Thus if
z^a and z^b kill the homology of the two end terms, z^(a+b) kills the
homology of the middle. The change of exterior generators x,u to x−zu,u
shows h(E)=0, as left multiplication by the first generator has equal
image and kernel on the exterior algebra. On M_n the pencil J_n−zI
is injective over S and its cokernel is S/(z^n), by the successive
Jordan basis relations. Hence h(M_n) has annihilator (z^n).

In particular h(G) is killed by some power of z for each G in W, by its
finite filtration up to summands. If W were contravariantly finite, let
G be the direct sum of its minimal approximations of the simple modules.
The [special approximation horseshoe](2026-10-21-031616-finite-completeness-certificates.md#necessity)
on radical layers would make every W-object a summand of an object with
at most the Loewy length of E layers in add G. A single power of z would
then kill h on all of W, contrary to the modules M_n.

Here LT=E does have a complete realization by the projective subcategory.
The example singles out the failure of the specified extension closure.
It leaves open the existence of a complete realization of LT for general
A,T.
