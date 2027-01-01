# Lifting from a quotient, and an obstruction to using bricks

Date: 2027-01-01T02:59:06+09:00
Agent: OpenAI Codex /root/bypass with /root
Status: proved/agent. No independent audit or owner check.

Take an Artin algebra A and a sincere finite right module W.
Write V_A for the left Hom-perpendicular of W and X_A for the modules M
with Ext¹_A(L,M)=0 for all submodules L of W. If I annihilates W, put
B=A/I and R(M)=ann_M I. Then I lies in the radical by sincerity. In particular
R detects zero modules and a map inducing a monomorphism under R is monic.
Also any nonzero module receives a nonzero map from some L⊆W, by taking
a simple submodule and realizing it as a subquotient of W.

**Lifting.** R takes X_A onto X_B up to isomorphism. For a monomorphism
N→M with N in X_A, if R(N)→R(M) is an isomorphism, so is N→M. If
M is a sum of lifts of indecomposables Y_j in X_B, and R(N)→R(M)
splits, then N→M splits and N is isomorphic to a subsum of those lifts.
Consequently any family satisfying the splitting property on mixed sums
in X_B gives such a family in X_A, even taking multiple different lifts
of the same object. Each lift of an indecomposable is indecomposable.

Indeed Ext¹_B(L,RN)→Ext¹_A(L,N) is injective. Push out a B-extension
along RN→N. In the middle term of the pushout the I-annihilator is
precisely the original middle term, since it is killed by I and the
pushout is the sum of it and N with intersection RN. Any A-section
thus already splits the B-extension.

To lift Y in X_B take a minimal injective copresentation J⁰→J¹, meaning
the image is essential in J¹ and the kernel is Y. Take A-injective
envelopes Eⁱ of Jⁱ. Then R(Eⁱ)=Jⁱ by essentiality and B-injectivity
of Jⁱ. Extend the differential J⁰→J¹⊆E¹ to E⁰→E¹ and take its kernel M.
Certainly R(M)=Y. The map Hom_B(L,J⁰)→Hom_B(L,J¹) is onto for L⊆W.
For a map L→J¹ first restrict to the inverse image of the differential's
image and lift there using Ext¹_B(−,Y)=0 on submodules of L. Extend
the lift by injectivity of J⁰. The difference in J¹ has image disjoint
from the differential's image, hence zero by essentiality. The identical
Hom test over A now implies M belongs to X_A.

If R(N)→R(M) is an isomorphism, all maps L→M land in N. Since
Ext¹_A(L,N)=0, there are no nonzero maps L→M/N, forcing M=N.
If R(N)→⊕Y_j splits, project to a subsum giving an isomorphism on R(N).
Such a subsum exists by decomposing R(N) into indecomposables and taking
independent rows in each isomorphism type over the corresponding residue
division ring, modulo the categorical radical. Project the original map
to the corresponding subsum of lifts. The composite is monic and thus an
isomorphism by the preceding argument. Indecomposability follows since
R preserves sums and detects zero.

V_A consists of the modules M with M/MI in V_B. Thus a finite generator
under quotients for V_A yields one for V_B. The converse need not hold.

**No bricks.** Over any field k let C=k(1⇉2), with arrows a,b. Take A=C⊗k[ε]/(ε²),
and W=(k,k,1,0) inflated from C. Then V_A consists exactly of modules
with b onto. Indeed a nonzero map to W is given by a nonzero functional
on the second space killing b and ε, and if b is not onto the cokernel
has nonzero quotient modulo ε. There is no finite generator under
quotients. For a proposed generator E choose a k-linear section c of b_E.
For every map from E to the inflated (kⁿ,kⁿ,J_n,1), J_n a nilpotent Jordan
block, one has J_n f₂=f₂ a_E c. A fixed nonzero polynomial annihilating
a_E c therefore annihilates all these images, impossible for surjections
from sums of E for arbitrarily large n. A left V_A-approximation of A
would supply a finite generator, so V_A is not functorially finite.

A brick M is killed by the central nilpotent ε. Take any nonzero
C-map h:L→M with L⊆W as supplied by sincerity. Make M⊕L an A-module
by letting ε act from L to M by h and by zero on M. This gives an
extension of L by M that cannot split since ε acts nontrivially.
Thus X_A contains no nonzero brick. This excludes using actual simple
objects of a full abelian subcategory as a universal solution.

For comparison take the quotient B=A/(ε,b), so W is the projective
on vertex 1 of the one-arrow quiver and X_B=mod B. For any λ in k
take the C-module T_λ=(k,k,λ,1). The lifts of S₂ given by
T_λ⊗k[ε]/(ε²) are in X_A. Indeed S₂ and W are the only nonzero
submodules of W, Ext¹_C(S₂,T_λ)=Ext¹_C(W,T_λ)=0 by surjectivity
of b on T_λ, and coinduction along C→A is exact and equals tensoring
with the dual numbers. The lifts are distinguished by their ε-socles.
Over infinite fields this gives an infinite compatible family from a
single simple object of the quotient.

**Reduction to a faithful W.** Let F_A=Filt Sub W, the torsion-free
class paired with V_A. Take I=t_V A, the largest right submodule of A
in V_A. It is a two-sided ideal by functoriality and annihilates W by
testing all maps A→W. Thus I is nilpotent. Now B=A/I lies in F_A,
hence in F_B by using the same filtration, and we can replace W by
W⊕B over B without changing V_B or X_B. In particular this W is faithful
and all objects of X_B have injective dimension at most one, since all
first syzygies lie in F_B and X_B is Ext¹-orthogonal to F_B.

Here V_A is functorially finite if and only if V_B is. We use the usual
criterion that a torsion class is functorially finite precisely when
generated under quotients by one finite module. Only ascent remains.
Write A_j=A/I^j and V_j=V_A∩mod A_j. Assuming V_{j−1} functorially
finite with generator E, take a projective cover P→E over A_j with
kernel K. Take a left V_{j−1}-approximation K→H by first dividing out
K I^{j−1}. Push out to get an extension of E by H with middle term
G∈V_j. For M in V_j the submodule MI belongs to V_{j−1}, being
annihilated by I^{j−1} and a quotient of a sum of copies of I. Also
M/MI lies in V_B. Lift each map E→M/MI to P→M and factor its restriction
K→MI through H. This produces a map G→M lifting the original map on E.
As E generates M/MI, sums of the G maps cover modulo MI and therefore
cover M by nilpotence. Thus V_j=Fac G, proving the induction. The
quotient lifting lemma above now gives the reduction.

The no-brick obstruction persists for faithful W. In the displayed example
every map M→A with M∈V_A vanishes. Its component at vertex 2 must land
in the image of b_A by surjectivity of b_M. But a_A is injective with
image disjoint from im b_A. Thus the component at vertex 1 vanishes,
hence so does the component at vertex 2. Therefore I=t_V A=0 and one
can append A to W without changing either V_A or X_A.

**All presentations of lifts.** For M in X_A apply R to its minimal
injective copresentation E⁰→E¹. Its kernel remains essential. R takes
injectives to B-injectives, and the new differential is onto on Hom
from all L⊆W as above. Its image is therefore essential, since any
simple submodule of R(E¹) receives a surjection from one of those L.
Thus this is a minimal injective copresentation of R(M). Conversely
every extension of the differential for Y as in the lifting proof is
minimal for the same reason. This describes all lifts by fixing the
two A-injective terms and extending one given B-differential. When
A belongs to F_A, all lifts of a given Y have the same composition
vector, since the A-copresentation is then a resolution.

For I=ann W one has B in F_A by embedding it in a sum of copies of
W. Consequently R is exact on short exact sequences with kernel in
X_A. Applying Hom_A(−,M) to I→A→B gives M/R(M)≅Hom_A(I,M) for
M in X_A. If I²=0, the latter is Hom_B(I,R(M)), with right action
by precomposition with the left B-action on I.
