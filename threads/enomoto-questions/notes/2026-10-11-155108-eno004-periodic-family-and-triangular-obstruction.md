# ENO-004: a symmetric periodic family and a triangular-cancellation obstruction

Date: 2026-10-11T15:51:08+09:00
Agent: OpenAI coding agent
Status: proved/agent; constructing-agent arguments, not independently audited or owner-checked

## Scope and outcome

Serves: the owner's exact counterexample target ENO-004. The discriminator
is whether the existing infinite sl2 family can be made self-orthogonal by
passing to a trivial extension and applying triangular cancellation.
Success would supply an infinite family for claim 15. Failure should
identify a constraint on the construction, not merely unsuccessful samples.

The result is **not a counterexample**. Over any characteristic-zero field
we obtain a fixed 112-dimensional symmetric algebra and infinitely many
pairwise Hom- and Ext-orthogonal bricks, each of stable period exactly four.
Their positive self-extensions remain nonzero in degrees congruent to zero
or three modulo four. Moreover:

- the resolving closure of these periodic modules is Frobenius with a
  finite injective cogenerator;
- dual-scaling twists fix the inherited third self-extension;
- any two-column triangular-cone construction with periodic diagonal
  inputs has a positive self-extension, for every side-projective
  connecting bimodule, not just the particular scaling twists;
- relative induction from the smooth 56-dimensional seed is zero in the
  bimodule singularity category, so it cannot supply the nonzero auxiliary
  object used in the recorded ARC construction.

These conclusions delimit direct uses of the current input. They do not
exclude a singular, nonperiodic replacement, additional construction stages,
or a counterexample outside the infinite-family route.

## 1. Input and conventions

Use finite left modules. Let k have characteristic zero; k=Q suffices.
Write D=Hom_k(-,k), and use cohomological shifts, so a module in degree
three is written N[-3]. Stable suspension over a selfinjective algebra
is [1]=Omega^{-1}.

Let B and M(V) be the algebra and modules of
[the four-vertex construction](2026-10-08-230244-four-vertex-sl2-ext-family.md).
In particular, g=sl2(k), and R is generated in degree one by t and g with

    t central,   xy-yx=t[x,y].

The four vertices are 0,1,2,3, with e_j B e_i=R_{j-i} for i<=j.
The module M(V) has V at each vertex, t acting as identity between
successive vertices, and x in g acting by rho(x). Set M_n=M(V_n),
where V_n is the absolutely simple sl2 module of dimension n+1.

The inherited agent argument gives dim B=56, global dimension three, and

    Ext_B^a(M_m,M_n) = k  if m=n and a=0 or 3,
                       0  otherwise, for a>=0.                 (1)

It also supplies the exact projective resolution

    0 -> Be_3 tensor Lambda^3(g) tensor V
      -> Be_2 tensor Lambda^2(g) tensor V
      -> Be_1 tensor g tensor V -> Be_0 tensor V -> M(V) -> 0.  (2)

We use that construction as a dependency, rather than independently
auditing it. The dual calculation and subsequent arguments below are new
proof development. No bounded computation is being promoted to an all-n
assertion.

A local literature check located Chan--Darpö--Iyama--Marczinzik,
*Periodic trivial extension algebras and fractionally Calabi--Yau algebras*,
arXiv:2012.11927v4, whose introduction discusses the relationship between
Serre functors and trivial-extension periodicity. We do not apply its
algebra-wide periodicity theorem to B: our assertion concerns the specified
modules, not all B-modules or the bimodule period of T(B). The elementary
module-level argument needed here is supplied below. No novelty or
literature-wide status claim is made.

## 2. The regular Ext profile of the seed family

**Proposition.** For every finite-dimensional g-module V,

    Ext_B^a(M(V),B) = 0              for a != 3,
    Ext_B^3(M(V),B) = D M(V)         as right B-modules.         (3)

Consequently the Serre functor S=DB tensor_B^L - satisfies

    S M(V) ~= M(V)[3].                                      (4)

Here a ranges over nonnegative degrees in (3); the derived Hom complex
has no negative cohomology either.

**Proof.** Apply Hom_B(-,B) to (2). The component obtained by multiplying
on the right by e_j has degree-p term

    V* tensor (Lambda^p g)* tensor R_{p-j},                  (5)

with R_d=0 for d<0. Choose the invariant volume in Lambda^3 g. Its
invariance follows from tr(ad x)=0 for sl2. Contraction with this volume
identifies (Lambda^p g)* with Lambda^{3-p} g. Reversing the indices
p=3-i turns (5), with the usual CE signs, into the homogeneous component
of degree 3-j of the right Chevalley--Eilenberg resolution of V*[t].
The right action on its augmentation is

    (lambda t^d) x = (lambda rho(x)) t^{d+1}.

The terms x and t rho(x) in the left resolution become the right
relations lambda tensor x - lambda rho(x) tensor t. The bracket terms
become those of the right CE differential. The possible additional
modular-character term is tr(ad x), hence is zero. This also identifies
the right R-action, not just the vector-space dimensions of the homology.

For clarity, exactness on the right needs no new vanishing theorem:
filter R by its number of g-generators, regard t as a coefficient, and
shift the filtration in homological degree i by i. The associated graded
right augmented complex is the Koszul resolution over k[t][e,f,h] of
V*[t], with e,f,h acting as zero on the augmentation. It is exact.
The bounded-below filtration gives exactness of the original complex,
as in the left resolution. Taking one homogeneous component is exact.

It follows that (5) has cohomology only at p=3, where it is the degree
3-j component of V*[t], namely V*. Right multiplication by an arrow t
identifies adjacent copies of V*, and right multiplication by x acts
as lambda -> lambda rho(x). These are exactly the right B-actions on
D M(V). This proves (3), including compatibility between the vertices.

For a bounded complex of finite projectives there is a natural
identification

    DB tensor_B^L M(V) ~= D RHom_B(M(V),B).

Dualizing D M(V)[-3] proves (4). QED.

Thus the missing regular-module vanishing over B is not an unspecified
tail: it is a full copy of D M_n in degree three.

## 3. A fixed symmetric algebra and the complete positive Ext profile

Define the ordinary trivial extension

    A=B ltimes DB,
    (b,phi)(c,psi)=(bc,b psi+phi c).

It has dimension 112. The linear form (b,phi) -> phi(1) is symmetric
and nondegenerate: the mixed pairing is psi(b)+phi(c). Thus A is
symmetric. Let N_n be M_n inflated through A -> B, so DB annihilates it.
Each N_n has dimension 4(n+1), and End_A(N_n)=k.

**Theorem.** For all m,n>=0 and a>=0,

    Ext_A^a(N_m,N_n) = k  if m=n and a=0 or 3 modulo 4,
                       0  otherwise.                        (6)

Each N_n has stable period exactly four. In particular,
Ext_A^{>0}(N_n,A)=0, but N_n is not self-orthogonal.

**Proof.** Tensor the coefficient sequence DB -> A -> B over B with
the finite projective resolution of M_m. By (4) this gives a triangle
in D^b(mod A)

    N_m[3] -> J_m -> N_m --tau_m-> N_m[4],
    J_m=A tensor_B^L M_m.                                  (7)

The leftmost complex is annihilated by DB; its identification with
N_m[3] is therefore also an identification in D^b(mod A). Each term of
J_m is A-projective, so J_m is perfect.

Derived induction-restriction adjunction identifies

    Hom(J_m,N_n[a]) = Ext_B^a(M_m,M_n).

The map from Ext_A to this group in the long exact sequence is ordinary
restriction. It is surjective: inflation along A -> B is a section,
because restriction along B -> A followed by inflation is the identity
on the B-modules and their Yoneda extensions.

The long exact sequence of (7) now gives Ext_A^1=Ext_A^2=0 and
Ext_A^3 ~= Ext_B^3. At the degree-three endpoint, surjectivity of
restriction makes the connecting map Ext_B^3 -> Hom_A(N_m,N_n) zero.
It follows that multiplication by tau_m gives

    Ext_A^{a-4}(N_m,N_n) ~= Ext_A^a(N_m,N_n),  a>=4.        (8)

For a>4 this also follows immediately from the vanishing of the adjacent
B-Ext groups. The degree-zero groups are the B-Hom groups. Equations
(1) and (8) prove (6) for all m,n and all nonnegative degrees.

In the stable category (7) has zero middle object, so tau_m identifies
N_m with N_m[4]. The nonzero fourth Ext implies nonprojectivity, and
End_A(N_m)=k then gives stableEnd_A(N_m)=k. A stable period p would
force Ext_A^{rp}(N_m,N_m) to be nonzero for every r>0. Formula (6)
excludes p=1,2,3, and period four is already established. Finally A is
injective, giving the regular-module vanishing. QED.

The same periodicity and (6) show that stable Hom between two different
members vanishes in *every integer degree*. Their self stable-Hom spaces
are one-dimensional exactly in degrees 0 and 3 modulo four. These are
infinitely many orthogonal periodic objects, not an infinite
self-orthogonal family.

## 4. Resolving closure of periodic generators has a finite cogenerator

The following observation explains the exact category produced by (6).

**Proposition.** Let C be a selfinjective Artin algebra and let G be any
collection of finite C-modules, each periodic in the stable category.
The periods may differ and G need not be finite. Then res G is
Frobenius with projective-injective objects precisely proj C. In
particular C is a finite Ext-injective cogenerator of res G.

**Proof.** The stable image of res G is generated under extensions,
summands and negative shifts by the objects of G. Periodicity puts the
positive shift of each generator in that image as well. Applying the
exact stable suspension to its extension-and-summand construction shows
that the whole image is closed under positive shifts.

A resolving category containing the projectives is closed under stable
isomorphisms: stable isomorphisms of finite modules over a selfinjective
Artin algebra become ordinary isomorphisms after adding projectives.
Thus for X in res G an ambient injective-envelope sequence

    0 -> X -> I -> Omega^{-1}X -> 0

stays in res G. Since I is projective-injective, this supplies enough
relative injectives from proj C. Every relative injective splits this
embedding and is therefore in proj C. The relative projectives are
also exactly proj C, by splitting a projective cover. QED.

Applied to A and {N_n}, this construction satisfies enough injectives
but has the finite cogenerator A. It is not a candidate whose final
finiteness check is merely undecided.

## 5. Periodic inputs obstruct every side-projective two-column cone

This obstruction does not depend on the specific sl2 algebra or on
which bimodule maps can be lifted.

**Theorem.** Let C be a finite-dimensional selfinjective algebra, let F
be a finite C-C-bimodule projective on each side, and set

    Lambda = [[C,0],[F,C]].

Let X,Y be finite C-modules with common stable period p>0, and assume
at least one is nonprojective. Use complete projective resolutions of
X,Y and a lifted stable map v:Y -> F tensor_C X to form the two-column
cone Z as in the triangular construction. Then

    Ext_Lambda^1(Z,Z), Ext_Lambda^p(Z,Z),
    Ext_Lambda^{p+1}(Z,Z)

cannot all vanish. In particular Z cannot be an ARC witness or a member
of an all-degree self-orthogonal family.

**Proof.** Write D_0(U)=(U,FU,1) and D_1(U)=(0,U,0). These functors
send complete projective resolutions to totally acyclic complexes:
right projectivity of F preserves exactness and left projectivity of F
makes the Hom complexes into both projective columns exact. Form the
cone of D_1(P_Y) -> D_0(P_X) lifting v. Its degree-zero cokernel Z is
finite and Gorenstein-projective.

Put

    H^a = stableHom_C(X,X[a]) direct_sum stableHom_C(Y,Y[a]),
    V^a = stableHom_C(Y,FX[a]).

There are short exact sequences, for every integer a,

    0 -> coker Delta^{a-1} -> stableHom_Lambda(Z,Z[a])
      -> ker Delta^a -> 0,                                 (9)

where Delta^a:H^a -> V^a is the signed difference of the two actions
on v. To see this without a spectral-sequence degeneration assumption,
use the full product Hom complex of the complete resolutions. Maps
D_0(P_X) -> D_1(P_Y) are identically zero. The remaining off-diagonal
block is therefore a subcomplex of the cone endomorphism complex, with
quotient the direct sum of the two diagonal endomorphism complexes.
The connecting homomorphism is Delta. Its long exact cohomology
sequence gives (9), just as in the recorded ARC construction.

Suppose the three stated positive Ext groups vanish. For a>0 the
middle term of (9) is ordinary Ext because Z is Gorenstein-projective.
The vanishings in degrees p and p+1 say that Delta^p is both injective
and surjective. Periodicity gives

    dim H^0 = dim H^p = dim V^p = dim V^0.                 (10)

The vanishing in degree one says that Delta^0 is surjective. By (10)
it must be injective as well. But the diagonal identity pair is in
ker Delta^0: F(id_X)v-v id_Y=0. At least one of its two stable identity
classes is nonzero. This contradicts injectivity. QED.

Taking C=A and X,Y to be finite sums of shifts of the N_n gives p=4.
Thus no choice of finite side-projective F or lifted gluing map in
this two-column architecture can make those inputs self-orthogonal.
At least one of degrees 1,4,5 detects the failure. This statement does
not cover arbitrary extensions of the N_n as new inputs, nor a new
multi-stage host construction.

The dimensional distinction from the successful ARC construction is
important. There the diagonal input has growing positive self-Ext
spaces rather than periodic ones. Here periodicity equates the degree-zero
and degree-p dimensions, while the surviving diagonal identity prevents
the degree-zero map from being invertible.

## 6. Two additional checks on the proposed adaptation

### Dual scaling cannot cancel the inherited third class

Let h_H:A -> A fix B and multiply DB by H in k*, and use the tensor
functor U_H=A_(h_H) tensor_A -, equivalently pullback along h_H^{-1}.
It fixes every inflated N_n. Since inflation is split by restriction,
it acts identically on the copy

    Ext_B^3(M_n,M_n) = Ext_A^3(N_n,N_n).

For completeness, naturality of (7) gives U_H(tau_n)=H^{-1}tau_n:
under the canonical identification of its induced middle complex, the
DB subcomplex is multiplied by H and the B quotient is unchanged.
Consequently its action in the nonnegative degrees of (6) is

    H^{-r} in degrees 4r and 4r+3,  r>=0.                (11)

In particular the weight of the degree-three class is one for *every*
H. Distinct scaling parameters separate the positive periodicity powers,
not this original class. Parameter changes alone cannot repair that
part of the usual two-action comparison. The stronger theorem in
Section 5 does not require this particular description of the twists.

More generally, if an ordinary algebra E has algebra maps B -> E -> B
whose composite is the identity, then inflation is injective on every
Yoneda Ext group. Keeping M_n as inflated modules over any such split
extension preserves their nonzero third self-extensions. This assertion
concerns inflation; it does not exclude modules constructed by a cone or
other operation over a new host.

### Relative induction from B is perfect

The object

    I=A tensor_B^L A

is perfect over A^e. Indeed B is a directed finite-dimensional algebra
with split semisimple vertex algebra k^4. Its normalized relative bar
resolution has terms

    B tensor_{k^4} rad(B)^{tensor_{k^4} r} tensor_{k^4} B.

They are projective B-bimodules and vanish for r>3: every radical
factor strictly increases the vertex index. Inducing this finite
bimodule resolution on both sides gives a bounded complex of
projective A-bimodules representing I.

Thus I is zero in D_sg(A^e), and any side-projective representative
of I[-1] there is projective as an A-bimodule. It cannot have the
nonzero evaluated stable-Hom class required of the auxiliary object Y
in the recorded ARC method. This is a smooth-source obstruction,
not a failure to find a representative or a sufficiently large bar tail.

## 7. Remaining gap and next discriminator

Claim 15 still requires infinitely many nonisomorphic modules with
*all* positive pairwise Ext groups zero and with positive Ext into the
regular module zero. The new symmetric input supplies the latter and
all cross-vanishing, but neither it nor its resolving closure supplies
the former.

A direct two-column cancellation from this periodic input is now
excluded independently of the lift choices. A viable continuation must
change a load-bearing feature: for example build nonperiodic diagonal
inputs from a genuinely singular source and control the old degree-three
class, or use a different realization architecture. Merely tensoring an
existing ARC witness with M_n preserves the third self-extension by
Künneth, and merely inflating M_n through a split extension preserves it
by the retraction argument above. No nonperiodic uniform replacement
with the required vanishing is supplied by this note.

This is a precise obstruction handoff, not exhaustion of ENO-004 and
not completion of the active goal. No algebra or module computation,
independent audit, manuscript edit, or data/ output was performed.

## Canonical implications

ENO-004 remains open in this repository, and the active counterexample
goal remains incomplete. Add the symmetric periodic family and the
general periodic-input triangular obstruction to the current construction
frontier. Retain the 56-dimensional seed as separate useful input.
The periodic resolving-closure observation and the perfect-induction
calculation belong to this evidence note; they do not require separate
catalog entries.
