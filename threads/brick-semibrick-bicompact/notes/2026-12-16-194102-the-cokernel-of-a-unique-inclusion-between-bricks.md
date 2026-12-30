# The cokernel of a unique inclusion between bricks

Date: 2026-12-16T19:41:02+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Work over an algebraically closed field k with finite left modules
over a finite-dimensional algebra B. Let K be a torsion class
satisfying the [equal-class test](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md).
Thus Hom(M,N)≠0 for 0≠M∈K and [M]=[N] in the ordinary
Grothendieck group. In E-finite type take K=mod B.

Suppose X⊂Y are nonzero members of K, with X proper and
Hom(X,Y) spanned by the inclusion. Assume Y is a brick. Take
any torsion class T⊆K∩{}^⊥Y containing C=Y/X. The largest
choice always works by brickness. In the application X is a
negative label and Y a positive label for a strictly separated
cut (t,f), and one can use T=t∩{}^⊥Y when t⊆K. In this case
membership in T is just membership in t for all modules shorter
than Y, since nonzero maps from t to Y are onto.

## The finite set and the extension formula

The actual T-submodules of C are determined by their composition
vectors. For two of them D₁,D₂,

    D₁⊆D₂   iff   [D₂]−[D₁] ∈ [T],

where [T] is the additive monoid of classes in T. In particular
there are only finitely many. The same assertions hold on replacing
C by any interval D₂/D₁ with D₁⊆D₂. Every T-submodule of such
an interval is preserved by every endomorphism of the interval.

Let V⊂W in Y be the inverse images of D₁⊂D₂, also allowing
V=X and W=Y. Then V,W are bricks and Hom(V,W)=k. Write
D=W/V. For every Z∈T with [D]−[Z]∈[T] the sequence
0→V→W→D→0 induces an isomorphism

    Hom(Z,D) → Ext¹(Z,V).                                         (1)

In particular Ext¹(D,V) is free of rank one as a right
End(D)-module. For a T-submodule Z⊆D the space on the left
of (1) is End(Z) via the inclusion.

Indeed each inverse image L has Hom(L,Y)=k, since L/X∈T
and restriction to X detects maps to Y. Hence L is a brick.
If [D₂]−[D₁]=[R] with R∈T, then V⊕R maps nontrivially to W by
the equal-class test. Composition to Y kills R and thus forces
V⊆W. The converse uses quotient closure. T-submodules of D
correspond to those in the interval since T is extension closed.
The finite set is invariant term by term under all automorphisms.
For example, for each endomorphism a the images under 1+sa of
a fixed submodule agree for infinitely many s∈k by finiteness,
so the common image contains the original submodule and its
a-image. This proves full invariance. The same argument applied
to an inclusion Z→D plus an arbitrary multiple of any map Z→D
shows that all maps land in Z.

For (1) take R∈T with [R]=[D]−[Z] and an arbitrary extension E
of Z by V. Then E⊕R has the class of W and is in K. A nonzero
map to W kills R and has nonzero restriction to V, since W⊆Y
and Z∈T. Rescale the restriction to the inclusion. The map on
quotients realizes the extension as a pullback. Injectivity
in (1) follows from Hom(Z,W)=0.

## Endomorphisms of every interval

For every nonzero D as above, A=End(D) is commutative. Either
dim A≤3 or A is local with radical square zero. Moreover

    dim A − 1 ≤ dim Ext¹(W,V).

Equality holds whenever Ext¹(W,V) has dimension at least two.
In particular that case has dim A≥3.

To see the dimension statements write π:W→D. Pull back the
extension in (1) by xπ for x∈A. The resulting linear map
A→Ext¹(W,V) has kernel k1, by the connecting sequence with
Hom(W,W)=k. For two independent classes in Ext¹(W,V) a nonzero
map between their middles exists by the equal-class test. Its
composite from V to W is nonzero, since otherwise the two end
scalars would have to vanish by independence and Hom(W,V)=0.
Here Hom(W,V)=0 follows by composition to W. Thus the second
extension admits a map to W restricting on V to the inclusion,
using a map in the direction from the second middle to the first.
It is the pullback by a map W→D. To see this last map factors
through π, use also a map from the first middle to the second.
It supplies a lift of V→W to the second middle, so that restriction
of the map W→D to V lifts through π to V→W. Such a lift is a
multiple of the inclusion, hence the restriction is zero. This
proves surjectivity if there are at least two independent classes.

We give the remaining argument, related to the
[plane test at a socle line](2026-11-27-080403-a-sharp-rank-two-bound-for-separating-extension-classes.md#reduction-to-free-submodules-of-local-rings).
For x∈A realize the pullback as

    E_x = { (p,q)∈W² : πq=xπp }.

The two projections span Hom(E_x,W), since the second restricts
on V to the inclusion and the first is the quotient with kernel
V. For any x,y∈A there is a nonzero map E_x→E_y by equal class.
Writing its two components as linear combinations of the
projections gives a nontrivial scalar relation

    c + d x = y(a + b x).

Consequently 1,x,y,yx are dependent.

Every direct summand of D belongs to T, so full invariance kills
the maps between distinct summands in a decomposition. Thus A
is a product of local algebras with residue k. In dimension at
most three each factor is commutative, since two-dimensional
radicals either have square zero or are generated by a single
element as nonunital algebras. Suppose dim A≥4. Then x²∈span(1,x)
for every x. Indeed for 1,x,y independent, use the dependence
above with y and with y+x and intersect over y. Two or more
factors are impossible. Three distinct scalar values already
contradict this quadratic identity. With two factors take x
equal to a nonzero radical element on one and 1 on the other.
For a single local algebra with radical J and J²≠0 choose x,y
in J independent modulo J² and with yx≠0, by intersecting two
nonempty open conditions. This violates the dependence. If
dim J/J²=1 instead, use x=z,y=z² for a generator z, since
the algebra is then k[z]/(z^m) with m≥4. This proves the claim.

## Application to opposite labels

The results apply to a unique inclusion U→P of a negative
label into a positive one whenever U∈K and t⊆K. They also apply
at a unique epimorphism by duality in E-finite type. At the
[minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
all sufficiently long negative labels lie in K. In particular
a one-dimensional Hom in the inclusion direction and at least
three independent reverse extensions force an indecomposable
cokernel with radical of square zero and dimension of that
radical exactly the reverse extension dimension. The argument
does not bound this dimension in the square-zero case.

This adds to Claim 116.
