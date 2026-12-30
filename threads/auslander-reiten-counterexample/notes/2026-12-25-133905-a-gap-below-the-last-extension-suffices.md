# A gap below the last extension suffices

Date: 2026-12-25T13:39:05+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

There is no need to remove the scalar from the join in
[the ordinary three-copy construction](2026-12-25-131219-three-copies-of-a-circle-and-a-comparison-in-just-two-degrees.md).
The shift used to turn a class into a short exact sequence
already discards everything far enough below the class.
In particular we can drop the second coextension A[I],
the line on the join and the map between coextensions.

Here is the construction over **any field**, first for the
case that explains it. Suppose M over R has a line at a
vertex e and

    [M,M]=k·1 ⊕ k·x,        |x|=1,
    Extⁱ(M,R)=0 for i>h,       h=0 or 1,
    [M,Q_j]=0 for 0≤j<4+h

on a projective resolution Q of M. Brackets denote all ordinary
Ext groups, including Hom, between finite left modules over
finite-dimensional k-algebras.

Let X over A be the join of M with itself. The only two
terms of [X,X] are 1 and c in degrees 0 and 3. The final
calculation will use the pairs of classes on M with equal
constant terms, a space W supported in degrees 0 and 1.
Thus

    [X,X] ⊗ W   =   W  ⊕  c W
    degrees        0,1    3,4.

Only degrees ≥3 in this line enter the test. It is enough
that **degree three is a line, nothing lies above it and
degree two is zero** in the first factor. This is the
reason to take a join. We will give a nonprojective module
Ω^{4+h} Z satisfying both ARC vanishings. No lifting of a
class to an extension of bimodules is required.

## 1. The two inputs

We give the general form to separate what the two inputs
contribute. There is no assumption that they come from the
same module. The special case above is checked in §5. The same idea of
two evaluations occurs in [the two axes](2026-12-16-153307-the-two-axes-are-a-wedge-of-arbitrary-derived-endomorphism-algebras.md#2-the-wedge)
(proved/agent). Here the actions are diagonal on one side
and confined to one axis in positive degrees on the other.

* Let M over R have dim eM=1 for some idempotent. Let a≥1
  and h≥a−1 be such that

      Extⁱ(M,M)=0   for i>a,              Extⁱ(M,R)=0   for i>h.

  Write E_M=[M,M]. No restriction is imposed on its
  multiplication beyond the evaluation at e.
* Let X,Y over A have, for d≥1,

      Extᵈ(X,Y)=k·c,      Extⁱ(X,Y)=0    for i>d and for d−a≤i<d.        (1)

  Choose b≥d bounding the degrees of [X,X], [X,A], [Y,Y]
  and [Y,A]. Set

      n=b+h+1.

Assume the following finite projective resolution conditions,
using Q for M and D for Y.

    [M,Q_j]=0,          Extⁱ(X,D_j)=0   for i>d−a+j,     0≤j<n.          (2)

The second condition is automatic if Extⁱ(X,A)=0 for i>d−a.
The first one implies that M has infinite projective dimension.
Otherwise the last position of its minimal resolution would
be at most h, by testing against the regular module. But
the last projective receives nonzero Ext from M by minimality.
Minimal projectives are summands of the corresponding Q_j.

**Claim.** The construction below gives an ordinary algebra
Γ and Z over Γ with ΩⁿZ violating Auslander–Reiten.

## 2. The two operations

First use one new injective. Form the coextension

    B = ( A   0 ),          L = (Y,k,ev).
        ( Y*  k )

Here * is k-duality, and a B-module is a triple (U,V,f)
with f:Y*⊗_A U→V. Let r forget V and f. Then

    rL=Y,         [L,L]=k,       Extⁱ_B(L,B)=0    for i>b+1.

Indeed L is the dual of the new right projective. To see
the bound, first use the [one-point sequence](2026-12-25-130420-two-evaluations-replace-a-bimodule-lift.md#1-remove-the-identity)
on (Y,0) with target B. It compares maps from Y into A
and into copies of Y. The kernel of L→(Y,0) is projective.
We may resolve L by projectives whose restrictions under
r are exactly D_j. In fact r takes old projectives to old
projectives and the new one to zero. It preserves minimality,
since on maps between old projectives it preserves radical
maps. We can take D minimal as (2) passes to summands.

Second compare the original module with copies of M indexed
by the vector space at e. Let H be the algebra of arrows of
R-modules. Use

    i(N)=(N→0),        Ψ(N)=(N ⊕ (M⊗ₖ eN) → (eR)*⊗ₖ eN).

For the first component of the arrow use evaluation
u_N sending v to the function t↦tv on eR. For the other
use −u_M⊗1, identifying eM with k. These are exact functors
of N. Put E=i(M). The calculation with the projective
resolution of an arrow gives

    [E,E]=E_M,        W=[E,ΨM]=E_M ×ₖ E_M.                              (3)

Indeed mapping E to an arrow compares Ext from M to its
two entries. The target at ΨM has just a line in degree
zero. The difference of the evaluations onto it is
surjective. This proves (3) by projection to the source.
The fibre product uses evaluation ε on eM, extended by
zero in positive degrees. For the diagonal g:E→ΨM,

    g i(u)=(u,u),                  Ψ(v) g=(v,ε(v)1).                     (4)

The second entry on the right follows since all positive
extensions of vector spaces split. Subtracting the two
columns is onto W at zero and an isomorphism in every
positive degree. This holds also when End(M) is larger
than k. For a pair (p,q) of equal evaluation we may take
u=q and v=q−p.

## 3. The shift

Take the ordinary triangular algebra

    A₁=R,               A₂=B⊗R,               A₀=A⊗H,
    F₁(N)=X⊠i(N),       F₂=r⊠Ψ,

    Γ = ( A₁       0       0  )
        (  0      A₂       0  )
        ( F₁ A₁  F₂ A₂    A₀ ).

Here ⊠ is external tensor product, of the defining bimodules
when used on functors. The functors are exact. Write J_i
for induction at each of the three blocks. Each is exact
and takes projectives to projectives by adjunction to
evaluation. Put

    T=(M,0,0),            V=J₂(L⊠M),             T'=Ωᵈ T.

Use the standard presentation

    0 → J₀(X⊠E) → J₁ M → T → 0.                                          (5)

It gives [T,T]=[V,V]=E_M by adjunction for T and V
respectively, and

    Ext^{m+1}(T,V) = ([X,Y]⊗W)^m            (m≥0).

Thus (1) and the degree bound on W give

    Ext^{j+1}(T',V) = c ⊗ Wʲ               (j≥0).                        (6)

Indeed any component of [X,Y] below d has degree
strictly less than d−a. Nothing it contributes can
reach degree d in the tensor product. This argument
uses no vanishing of the lower mixed groups themselves.

Define Z by the ordinary extension corresponding to c⊗g,

    0 → V → Z → T' → 0.                                                  (7)

In the situation at the start this is any nonsplit
extension. In general use the specified diagonal class.

Take the projectives K_j of T from the cone of resolutions
of the first two terms of (5). Every K_j is zero at the
second end. Moreover

    [T,K_j]=0                            (0≤j<n).                          (8)

For J₁ Q_j the tests from (5) use [M,Q_j] and
[E,i(Q_j)]=[M,Q_j]. For the middle projectives use
tensor resolutions of X and E in position j−1. The
resolution of E is Q tensored with the length-one
resolution of the source simple of the arrow. The
entries of its projective diagrams through that position
use sums of Q_t with t≤j−1. Thus all tests in question
vanish by (2).

As a result [V,T']=0 and splicing with the first d
projectives of T in both variables identifies the
positive self-Ext of T' with that of T. Here d<n. The
identification respects the action in (6) by associativity.
At degree zero we can lift any endomorphism of T to the
resolution and restrict to T'. It acts on (6) by the same
formula. Hence, for z the class of (7), the map

    Extʲ(T',T') ⊕ Extʲ(V,V) → Ext^{j+1}(T',V),      (u,v) ↦ z u − v z

is onto at zero and an isomorphism for j>0. The columns
are (4) up to nonzero signs by functoriality of (5).
Mapping (7) to T' gives [Z,T']=[T',T']. Mapping it to V
identifies Ext^{j+1}(Z,V) for j≥0 with (6) modulo the
second column, since this column is injective in the next
degree. Finally map Z into (7). The connecting map is the
first column modulo the second, onto at zero and invertible
in positive degrees. Thus Extⁱ(Z,Z)=0 for i>0.

## 4. The tests against projectives

We give the bounds in detail because the scalar in [X,X]
has been retained. Write top for the highest nonzero degree,
taking the value −∞ for the zero space. First

    top [V,Γ] ≤ b+1+h=n,          top [T,Γ] ≤ n+1.

The first assertion is adjunction. For T the end in (5)
costs h. In the middle one tests X⊠E against

    A⊗H,              X⊠i(R),                 A⊠ΨR.

The first factors cost at most b. The other factors cost
h+1, h and max(h,a)≤h+1 respectively. Indeed projective
arrows have projective entries and ΨR has an injective
target, with only regular modules and copies of M at
the source. Now allow one more degree for the kernel
in (5). This proves both assertions and top [Z,Γ]≤n
by shifting d≥1.

Let H_j be the projectives of V obtained by inducing
tensor resolutions of L,M. The horseshoe projectives
for Z are G_j=H_j⊕K_{j+d}. We claim

    top [Z,G_j] ≤ j+1                    (0≤j<n).                        (9)

The tests from V vanish by (2) on the last tensor factor
of H_j, and by the zero second end of K_{j+d}. To test
from T' into K_{j+d} use (8) if j+d<n. Otherwise
top [T',Γ]≤n+1−d≤j+1 suffices.

It remains to test T' against H_j. By (5) and shifting,
test X⊠E against D_i⊠ΨQ_{j−i} for i≤j, adding 1−d to
the result in positive degrees. By (2) the first test
stops at d−a+i. The other stops at a. Indeed [M,Q_{j−i}]
is zero, and the fixed copies of M at the source of Ψ
cost at most a. The target is injective, so the arrow
comparison adds nothing above a≥1. The sum with 1−d
is i+1≤j+1. This proves (9).

The bounds pass to minimal projectives. Applying Hom
from Z to the projective kernel sequences gives
Extⁱ(Z,ΩʲZ)=0 for i>j successively up to j=n, by (9).
Shifting the first argument proves both positive
vanishings on Ωⁿ Z. This module is nonprojective because
projection to the second end followed by restriction to R
preserves projectives and sends Z to copies of M. This
proves the claim.

## 5. One module suffices

Let [M,M]=k⊕kx with |x|=a≥1, a line at e and regular
Ext bounded above by h≥a−1. Take X=Y the ordinary join
of two copies of M. That is, take the two ends over R,
the middle over R⊗R, the two functors inserting the
missing M and the module X with entries M,M,M⊠M and
identity maps. Then

    [X,X]=k⊕kc,       d=2a+1,       b=max(d,1+2h,1+h+a).

Indeed x⊠x is missed in the middle. Against projectives
the two induced ends cost h, and the middle costs at
most max(2h,h+a) before adding one for the kernel.
The gap condition holds since d−a>0.

Only the first condition of (2) needs to be assumed.
In fact then [X,D_j]=0 for j<n in the ordinary join
resolution of X. For end inductions of Q_j the end and
middle tests each use [M,Q_j]. For middle inductions
from position j−1 of the tensor resolution of M⊠M both
factors vanish by the same argument.

For a=1 and h=0,1 we have b=3 and n=4,5 respectively.
Thus both [the three layers of Kronecker and the tree
examples](2026-12-25-131219-three-copies-of-a-circle-and-a-comparison-in-just-two-degrees.md#4-how-to-space-the-projectives)
and [the graded self-injective inputs](2026-12-25-132914-the-first-five-projectives-for-a-graded-self-injective-algebra.md#2-a-module-with-just-one-positive-self-extension)
work with this shorter construction. As there, an R-module
J with [M,J]=k in degree zero can replace the line by
inducing to R[J]. The lower self-Ext of the join need
never be changed. This statement concerns ARC alone.
The [construction keeping one negative singular class](2026-12-25-131557-the-last-comparison-from-one-marked-sphere-over-any-field.md)
still makes use of the scalar removal.
