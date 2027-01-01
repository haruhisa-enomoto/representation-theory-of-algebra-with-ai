# From the snake lemma to a common flag without a tilted heart

Date: 2027-01-01T02:31:03+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is an ordinary module argument replacing §6 of the
[missing generator proof](2026-12-31-195036-the-missing-projective-generator-and-a-category-of-maps-between-projectives.md).
It also gives the stronger flag on the module itself. The key
point is that an interval in a lattice of images has a two-term
complex for a representative. One can check a comparison generically
and make it valid on **all** inputs by testing just the ordinary
homology of its cone. No derived or tilted category is needed.

## 1. The rank calculation used

Work over an algebraically closed field with finite right modules
over a basic finite-dimensional algebra. For a primitive integral
weight a of both signs choose disjoint right projectives P,Q with
a=[Q]−[P], evaluated by dimensions of Hom into modules. For maps
f:Pᵐ → Qᵐ write

    K(X) = ker f(X),   C(X) = coker f(X),   f(X):Hom(Qᵐ,X) → Hom(Pᵐ,X).

Use the same letters for any projective map when specified.
We call X plus if all quotients have nonnegative weight and minus
if all submodules have nonpositive weight. Write J for their
intersection. Suppose the classes in J span the hyperplane a=0.

**Flag theorem.** There is a minus module R of weight −1. For
any finite list of modules X we can prescribe finitely many tests
Y∈J such that, for **every** projective map f inverting these Y,
the following hold with E=C(R).

* K(X) and C(X) have natural flags with successive layers E.
  Their respective numbers of layers are
  max{a(L) | L⊆X} and max{−a(X/L) | L⊆X}.
* In particular C(X)=0 on listed plus modules and K(X)=0 on
  listed minus modules. The flag on C(A)=coker f* for the regular
  module A is functorial for maps of the left module cokernels,
  where * denotes projective duality.

Here flags and identifications are natural in the input presentation
for each fixed X. The maps of presentations have the variance
induced by duality *. In particular E=R ⊗ coker f*. All constructions
are kernels, images, quotients, and inversions of isomorphisms of
finite vector spaces.

Call an assertion generic if for all sufficiently large m it holds
on a nonempty open of f. Finite lists can be imposed together.
Generically C vanishes on any given plus module and K on any given
minus module. For the latter, filter off the largest weight-zero
submodule, with its simple factors in J. On each resulting piece
all nonzero proper submodules have negative weight. For a kernel
vector Qᵐ → X with image L, projectivize the vector. For a fixed L
there are at most m dim Hom(Q,L)−1 parameters, and the equation
imposes m dim Hom(P,L) conditions by projectivity. Varying L adds
at most (dim X)² parameters, and adds none when L=X. Thus the
excess is negative for large m. Injectivity passes to extensions.
Dualize for plus. The largest weight-zero submodule exists by
addition and J is a length abelian subcategory by the weight
inequalities on kernels and images.

Take tX the smallest submodule attaining the maximum weight in X
(intersect maximizers). It is plus with strictly positive weight
on nonzero quotients, X/tX is minus, and t is functorial since
there are no maps from strict plus to minus. By the snake lemma

    K(tX) ≅ K(X),                    C(X) ≅ C(X/tX)

generically. This proves the generic dimension formulas, multiplied
by m. In particular generic inversion is equivalent to membership
in J.

## 2. The two lattices

Inside K(X) take all images of K(B) → K(X) for fixed module maps
B → X. Inside C(X) take all kernels of C(X) → C(B) for X → B.
Use generic equality and inclusion, with maps fixed independently
of m. These are modular lattices of finite height. For K, sums
use direct sums and intersections use pullbacks since K is left
exact. Dually C is right exact. Comparisons stabilize since the
dimensions of images are differences of generic dimensions by
left or right exactness. Every strict step has dimension at least
m. All finite lattice calculations can be made simultaneously on
a nonempty open. The maps K(u),C(u) carry these subspaces to such
subspaces by both image and inverse image, using compositions,
pullbacks and pushouts.

For a short exact sequence X → Y → Z the same holds for

    ∂ : K(Z) → C(X).

Indeed the image of an image is a kernel by pulling back the
sequence and the snake lemma. The inverse image of a kernel is
an image by pushing out. Thus the six-term exact sequence uses
these lattices throughout.

## 3. Giving each simple interval a label

For a bounded cochain complex M of ordinary modules evaluate
Hom(Qᵐ,M) → Hom(Pᵐ,M) as a total complex with columns in degrees
0,1. On a single module this gives K in degree 0 and C in degree 1.
Use as labels bounded complexes up to zigzags of chain maps inducing
generic isomorphisms on evaluated cohomology. Two elementary facts
will be crucial.

* A complex evaluates to an acyclic complex generically exactly
  when its ordinary homologies are in J. Indeed this says the map
  between the two columns induces isomorphisms on homology, and
  both projectives commute with homology under Hom.
* Hence **each finite zigzag works for all f inverting a finite list
  in J**. Take ordinary homologies of the mapping cones. The same
  column argument works for arbitrary projective terms.

For an interval U⊆V in K(X), take B plus mapping to X with image V
on K, by replacing a representative by its t part. Represent the
inverse image of U in K(B) by A → B with A plus and kernel minus.
Indeed take a pullback, take its t part, then divide out t of the
kernel. This last operation preserves the desired image, since
C of the removed submodule vanishes generically. Label the interval by

    [ A → B ]    in degrees −1,0.

Generically the only evaluated cohomology is V/U in degree zero,
since K(A) → K(B) is injective. Dually for U⊆V in C(X) take
X → B with B minus and kernel U on C, then B → D with D minus,
cokernel plus, representing the image of V in C(B) as a kernel.
Use [ B → D ] in degrees −1,0. Again the only evaluated cohomology
is V/U in degree zero.

Here are details that make the label independent of choices and
compatible with refinement. If K(u) induces an isomorphism of
interval quotients, carrying each endpoint into the corresponding
one, compare two models A → B and A′ → B′. Take the t part B″
of the pullback of B and B′ over the target module, using u for
the first map. On K this gives all pairs with the same image.
It covers K(B) since the upper endpoints correspond by inclusion.
Over B″ take the simultaneous pullback of A and A′ along the two
projections, then its t part. It gives exactly the preimage of
the lower endpoint on K by the lower inclusion. Divide out t of
its kernel over B″. The maps to A,A′ survive since their kernels
over B,B′ are minus. We have a common model mapping to the two,
inducing the given isomorphism on quotients. This includes identity
comparisons and transpositions of intervals in the modular lattice.
Dualize for C (dualizing a two-term model reverses its terms with
the same degree convention).

For ∂ take an interval V/U mapping isomorphically onto its image
interval. Pull the extension back to B plus representing V and
push out to D minus killing precisely ∂U on C. Write the result

    D → M → B.

The two models are tM → B and D → M/tM. Indeed K(tM) gives the
kernel of the new connecting map on K(B), and C(M/tM) computes
its cokernel from C(D). The first kernel on modules is minus as
a submodule of D and the second cokernel is plus as a quotient of B.
The models have the common complex

    tM ⊕ D → M

mapping to both by projection and quotient (use the sum of the
inclusions). Both maps are ordinary quasi-isomorphisms by cancelling
an identity, so give equal labels.

## 4. The one label and the actual flag

Write k(X),c(X) for the formal sums of the labels of the successive
covers on a maximal chain in each lattice. The sums are independent
of the chain by the modular lattice Jordan–Hölder argument. Explicitly,
two distinct first atoms have join covering both, with the opposite
intervals identified by transposition. Induct above the atoms and
their join. For any map of the six-term sequence the interval above
its kernel corresponds to the interval below its image by image
and inverse image, with matching labels by §3. Consequently

    [X] ↦ k(X)−c(X)

is additive on short exact sequences, with values in the free
abelian group on labels of covers. It kills J.

Every label occurs alone, up to sign, as such a difference.
For a K-cover with model A → B put L=ker, T=coker. Then L is
minus, T plus. In its quotient K(B)/K(A) the intermediate subspace
from K(im(A → B)) gives successive pieces C(L) and K(T) by the
snake lemma. Only one is nonzero. It is a whole simple interval
in its own lattice, since the connecting map or the map to K(T)
transports all intermediate subspaces by inverse image. Its label
is the same by §3. Dually for a C-cover. Whole intervals of plus
or minus objects have models [0 → T] or [L → 0].

The image thus spans the free group. Since J spans a hyperplane
there is exactly one label (some weight is nonzero). Its dimension
divided by m is one by primitivity of a, since signed dimensions
recover a on every X. Both signs occur, so the label has both a
plus representative [0 → T] and a minus representative [R → 0].
In particular a(R)=−1.

For clarity we verify transfer from the generic calculation to all
inputs. If X is plus with K(X) a simple interval, [0 → X] has
the same label as [R → 0]. Impose the finite tests of §3 for that
zigzag. Evaluated cohomology on the first is in degrees 0,1 and
on the second in −1,0. Thus C(X)=0 and K(X)≅C(R) naturally for
**every** input passing the tests. Use the plus representative
dually for minus simples, including a comparison with R. Value
zero is handled by testing the module itself.

Induct on positive weight for plus X. Choose a proper nonzero
lattice subspace represented by B → X with B plus and kernel L
minus as in §3, and put T=coker. The three numbers a(B),−a(L),a(T)
are nonnegative, add to a(X), and are all smaller. Apply induction
also in the dual direction. The two short exact sequences at the
image now give C(X)=0 and a filtration of K(X) with pieces

    K(B),   C(L),   K(T).

Indeed C of the image vanishes as a quotient of C(B), and K(L)=0.
Dualize for minus. For arbitrary X use tX and X/tX. This proves
the flag theorem. All flags are natural for maps of presentations.
Module maps lift to presentations and act on C by ordinary tensor,
so the assertion about cokernels follows as well.

## 5. Removing the remaining heart arguments in the rank selection

In the [rank selection proof, §§3–5](2026-12-31-195036-the-missing-projective-generator-and-a-category-of-maps-between-projectives.md)
the following elementary substitutions suffice.

* If f inverts every module in J on the line, it is rigid. Indeed
  K vanishes on every minus module by the theorem. Thus coker f
  has no maps to minus modules, hence is strict plus by the t
  decomposition. So C(coker f)=0, precisely rigidity by lifting.
  This gives the implication used in §4 there.
* Let S be a semibrick and V its left Hom-perpendicular, assumed
  functorially finite. Take a minimal left V-approximation A → E.
  Then V=Fac E, and Ext¹(E,V)=0 by lifting the approximation and
  minimality. For each summand Sᵢ, all proper quotients lie in V
  by the semibrick condition. A nonsplit extension Sᵢ → M → E
  would also have M∈V, since any nonzero map M → S would split
  the inclusion. Again lift the approximation, a contradiction.
  Thus Ext¹(E,−) vanishes on every quotient of Sᵢ. The minimal
  projective presentation e of E evaluates surjectively on Sᵢ
  and on V. Indeed for any map from its relation projective
  into X, reduce modulo the image of ker e, extend across e by
  Ext vanishing, lift and subtract. The remaining map has image
  equal to the image of ker e, hence zero by minimality and Nakayama.
  So e inverts Sᵢ and Sᵢ is simple among the modules inverting e.
* For rigid h:P → Q the simple classes of J(h) are independent
  in the ordinary lattice. Put B=coker h and M={X | h(X) onto}.
  In the [pushout for reflection](2026-12-31-192925-reflecting-a-module-into-the-modules-that-invert-a-rigid-map.md)
  at the regular module take u:Pᵈ → A generating coker h(A).
  Form Z=coker (u,−hᵈ):Pᵈ → A ⊕ Qᵈ. Then Z∈M by lifting first
  modulo the image of A to Bᵈ, using rigidity, and then subtracting
  u-components. Also Ext¹(Z,M)=0 since every map from Pᵈ into M
  extends across hᵈ. For each indecomposable summand Zᵢ put
  Lᵢ=Zᵢ/tr_B Zᵢ. The trace is in M since B∈M. Thus maps from
  Zᵢ to the quotient lift by Ext vanishing, and End(Lᵢ) is a
  quotient of End(Zᵢ). The nonzero Lᵢ are indecomposable in J(h)
  (maps from B lift since Ext¹(B,M)=0). Their sum is a projective
  generator there by the pushout and trace universal properties.
  The index of a minimal presentation of Zᵢ evaluates on J(h) as
  dim Hom(Lᵢ,−), since it evaluates surjectively on M by the
  preceding Nakayama argument. These functions separate the simple
  classes as claimed.

Thus the proof using rank selection can dispense with HRS hearts.
The selection still uses the geometry of simultaneous rank inequalities.

## 6. The strict-sign criterion and the maximal class

Here is the remaining substitution, for the maximality paragraph
of §5 there. It gives an elementary proof in this field setting
of the strict-sign implication in the
[Asai thread](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md#4-what-the-conjecture-says-for-a-length-heart).

Suppose an integral weight w is strictly positive on the nonzero
members of a torsion class M and strictly negative on the nonzero
members of its torsion-free class F. Then plus and minus are M,F
and J=0. Run §§1–4 **up to the spanning argument**, with w in
place of a, without the hyperplane assumption. There are only
finitely many labels since the ordinary class group surjects
onto the free group on them. And now a comparison of labels
preserves ordinary homology, since the cone has homology in J=0.
Thus the simple plus and minus representatives are literally a
finite list of modules up to isomorphism. Here simple means that
the whole K or C interval is a cover.

Choose one f of a large multiple of w attaining the ranks on this
finite list. The induction at the end of §4 gives surjectivity on
**every** member of M and injectivity on **every** member of F.
Put D=coker f. Then D∈M by the latter, and f evaluates surjectively
on D. In particular Ext¹(D,Fac D)=0 by lifting. The quotient of
X∈M by the trace of D has no maps from D, so has nonpositive
weight and is zero. Thus M=Fac D, giving functorial finiteness.
For example to approximate a module on the left present it as
P/L with P projective, take a left add D-approximation P → D₀
and divide D₀ by the image of L.

For use in the maximality argument suppose S is the semibrick
there, V={}^⊥S and M=M(v) is maximal, with v killing Sᵢ, uniformly
positive on M and nonpositive on F=M^⊥ as proved there by the
trace. Take w a positive multiple of v minus ordinary length,
clearing denominators and making the multiple large enough.
Use the preceding paragraph. Call a nonzero Y∈F simple for C
if its C interval for w is simple. Equivalently every map Y → Z
in F with cokernel in M and Z nonzero is an isomorphism. Indeed
these are exactly the normalized maps used for quotients of C(Y).
For such a map C(Y) → C(Z) is generically onto. The dimension
difference divided by the multiplicity is

    −w(ker) + w(coker),

strictly positive unless the map is an isomorphism. In particular
each Sᵢ is simple for C. In the corresponding equality for v,
the kernel, if nonzero proper, has strictly negative value since
the proper nonzero quotients of Sᵢ belong to M. The cokernel
has strictly positive value if nonzero. Both contradict v(Z)≤0.
A zero map to nonzero Z is excluded by F∩M=0.

If M is smaller than V take nonzero X∈F∩V by torsion decomposition.
A maximal proper lattice subspace of C(X) gives a map X → Y
with Y simple for C and cokernel in M by normalization and
correspondence of intervals. Then Hom(Y,S)=0 since both X and
the cokernel have that vanishing. For each simple-for-C module Z
all proper quotients lie in M by taking their torsion-free parts.
For E the minimal approximation target of §5 for M, any extension
Z → N → E gives Z → N/tN with cokernel in M. Either N∈M, so
minimality splits it, or this map is an isomorphism, also giving
a splitting. Thus the minimal presentation of E inverts Z by
§5. It inverts S and Y and evaluates surjectively on M. Its
index is nonzero since on the nonzero E it counts endomorphisms.
The resulting class contains M and Y, contradicting maximality.

This completes the replacements in §§3–6 of the missing generator proof.
The only geometry needed here was the elementary parameter count
in §1. The problem of **finding** a line with no rigid object
still uses the earlier convex argument.
