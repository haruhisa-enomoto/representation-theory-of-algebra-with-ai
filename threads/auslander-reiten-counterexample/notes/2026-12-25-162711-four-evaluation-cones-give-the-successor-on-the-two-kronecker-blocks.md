# Four evaluation cones give the successor on the two Kronecker blocks

Date: 2026-12-25T16:27:11+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

One can **construct** the adjoint used with the
[graphs of the powers of z](2026-12-25-160720-one-comparison-on-the-projective-line-over-every-field.md)
by finite cones. The point is to factor the insertion
of the two coordinates into steps which forget a
nullhomotopy. If its source vanishes on the desired
representations, use a cone on the evaluation map.
If its target vanishes there, simply forget it.
The two rules have the same effect on those
representations. Their effect on projectives matters
for the adjoint.

This gives a proof and recipe independent of localization,
of the inverse on an open category, and of any choice of
a finite approximation. We use finite directed categories,
cochain conventions and derived functors over any field.
The repository references below have status proved/agent.

## 1. Forgetting a nullhomotopy

Let 𝒜 be the category of perfect modules on a finite
directed dg category. Let S,T be finite complexes of
projectives, allowing finite cells. Use the functors

    C(X)=RHom(S,X),                 D(X)=RHom(T,X).

Suppose the cells of S precede those of T in the sense
that the new arrows from the S vertices to the T vertices
go strictly forward. Let i:T→S be a closed map, inducing
χ:C→D. Form 𝓑 from 𝒜 by giving X a **chosen nullhomotopy**
of χ_X. Write U for forgetting this choice. As usual this
is the free dg extension. For left modules the new block
of generators is

    (T ⊗ₖ S^∨)[1],                 S^∨=Hom(S,𝒜_reg),

with the extra differential given by evaluating on i.
In the tensor algebra over the old algebra this sends
t⊗f to f(i(t)), with the tensor signs. Its action on a
module X is a degree −1 operator h_X:C(X)→D(X) with
∂h_X=χ_X. Here and below use U implicitly on the arguments
of C,D. In particular the category stays finite directed.
All the functors below have perfect kernels. For instance,
use the directed bar resolution over the vertices for
restriction, and tensor and take cones for the other
operations.

Put L=cone(i). For X in 𝓑 there is a map

    L ⊗ₖ C(X) → U X

given on S by evaluation and on T[1] by h_X. Define

    V X = cofib( L ⊗ₖ C(X) → U X ).                                   (1)

The following are the two rules for obtaining an exact
functor G:𝓑→𝒜 whose **right adjoint returns G Y by the
unit**. In both cases G Y≃U Y.

    condition on Y             G
    D(Y)=0                     U
    C(Y)=0                     V

Zero means acyclic. Use one rule on a collection
satisfying its condition.

**Proof.** The mapping complex in 𝓑 is the fibre of

    RHom(U X,U Y) → RHomₖ(C(X),D(Y))[−1],                               (2)

taking the difference of the two actions of h. Indeed
the relative diagonal resolution of a tensor algebra has
the vertex and generator terms over the old algebra.
The generator term cuts a word at each occurrence of
a new generator. This sequence is exact by the consecutive
cuts of a word, including its two ends. The differential
on the new block into the old algebra introduces no term
in the relative cuts. Taking derived maps gives (2).
Here a finite cell model of X restricts to a perfect
cofibrant model on the old algebra, by filtering its
free terms by the number of new generators. The formula
can equally be read as the condition of compatibility
with the extra homotopy. This proves the first rule.

For the second, the given h_Y splits

    RHom(L,U Y) = fib(C(Y) → D(Y)) ≃ C(Y) ⊕ D(Y)[−1].

Under this splitting, precomposition with the evaluation
in (1) gives two components on RHom(U X,U Y). The first
is C applied to the map. The second is (2). Indeed the
T[1] component first uses h_X and then subtracts h_Y
on the S component, with the usual sign on graded maps.
It follows that

    RHom(V X,U Y) ≃ fib( RHom_𝓑(X,Y) → RHomₖ(C(X),C(Y)) ).                (3)

For C(Y)=0 the natural projection in (3) to
RHom_𝓑(X,Y) is an isomorphism. It takes the inverse
of U Y→V Y to the identity for X=Y. Indeed represent
the inverse by the strict identity of U Y and a
primitive of the pair (1_{C(Y)},0) in the two
summands above. Use any contraction in the first
summand and zero in the second. This gives a map
V Y→U Y restricting to the identity. Forgetting its
first component of homotopy gives the identity in
(2). Naturality in X now shows that the inverse
comparison is induced by V. This proves the second
rule by adjunction.

Both rules compose. In a composite the map on Hom into
a chosen object is a composite of equivalences, with
the unmodified images used as the intermediate targets.

## 2. Applying the rules to a zero product

Consider a composite

    A ─a→ B ─b→ D

with a given path from ba to zero. There are two ways
to demand a more specific zero. To set a to zero
compatibly with that path, adjoin a nullhomotopy of

    A → fib(b).

To set b to zero compatibly, adjoin a nullhomotopy of

    cofib(a) → D.

These statements follow by writing maps to a fibre
or from a cofiber as a map and a path. For example
in the second case one gives a zero of b and an
identification of its composite zero on ba with
the old one. If the path on ba is a freely specified
part of the old data, that path and the identification
cancel together, leaving the new zero of b.
The same assertion holds after pulling back along
any other data.

In the first case b invertible on the objects of
interest makes the target of the new test zero.
In the second case a invertible makes its source
zero. This explains the two rules of §1. All our
tests will be maps between evaluation functors and
their finite cones, hence represented by explicit
complexes of projectives. For instance, for maps
from a fibre P₀ to H, if P₀,H are represented by
S₀,S_H, then cofib(P₀→H) is represented by
fib(S_H→S₀).

## 3. The four cones

Use the [four relations and their homotopies](2026-12-25-160720-one-comparison-on-the-projective-line-over-every-field.md#1-the-diagram).
We recall the notation to specify every operation.
There are two complexes P,Q on the projective line,
scalar complexes E,H and maps

    p=(p₀,p₁)ᵗ:P→E²,      α=(M,N)ᵗ:P→E²(−1),     u:f*P→E,
    t,g,h:E→H,            q=(q₀,q₁):H²→Q,        β=(V,−Z):H²→Q(−1).

Here f squares both coordinates X,Y. Set (A,B)ᵗ=f*p−XY f*α.
The relations with chosen paths are

    r  = q t p,                          s = q t α − β t p,
    d₀ = q₀ t A + q₁ t u − Y V t f*p₀,
    d₁ = q₀ (X h − Y t) u + q₁ (X g − Y t) B.

Call this diagram category 𝒜₀. In succession form
𝒜₁,…,𝒜₁₀ by the operations of §2, using the following
rows at 0, then at ∞. The middle column is the product
with its old zero, using all earlier rows. In the last
column take U or the evaluation cone (1) when going
**backwards**. To avoid conflict with the letter V of
the diagram write 'cone' for (1).

    at 0 (X=1)           product                       set to zero    rule
    d₀−r                 q₁ t (u−p₁)                   u−p₁           U
    d₁                   (q₀ h + q₁ g) p₁              p₁             U
    r                    q₀ (t p₀)                     q₀             cone
    d₁ first jet         −q₁ g N                       N              U
    s                    −V (t p₀)                     V              cone

    at ∞ (Y=1)           product                       set to zero    rule
    −d₁−r                q₀ t (u−p₀)                   u−p₀           U
    d₀                   (q₀+q₁−V) t p₀                p₀             U
    r                    q₁ (t p₁)                     q₁             cone
    d₀ first jet         −q₀ t M                       M              U
    s                    Z (t p₁)                      Z              cone

Thus every cone uses as C the cone of t p₀ at 0 or
of t p₁ at ∞, and as D the corresponding Q fibre.
For U the source of the new test is the P fibre and
the target is the fibre of the displayed left coefficient
acting from E to the Q fibre. In all ten cases the
representing complex for the source uses earlier blocks
than the one for the target. The point evaluations on
a Kronecker block are represented by finite projectives
by the two-term presentation of a point. These statements
continue to hold after each free extension by induction
of projectives. Thus §1 applies at every step.

Here are details of the identification of 𝒜₁₀, to ensure
that all the paths for the relations are accounted for.
The new rows specify zeros at a divisor, with the
compatibility of §2. For any complex of sections, a
section with a specified zero at a point is a section
of the negative twist by that point. This is the
homotopy fibre of restriction, by the exact sequence
of a divisor. Likewise a zero path of a relation is
a zero path on restriction followed by a zero path
of the resulting lift into that fibre. The rule holds
for derived maps by applying the mapping complex to
the divisor triangle.

Consequently we may take the value paths in the first
three rows at 0 in place of the three original paths
on values. Subtract the r path in the first row and
then use the zero of u−p₁ in the second and that of
p₁ in the third. At each stage the zero path of the
product is replaced by that of the indicated factor
by §2. This gives zeros of u,p₁,q₀ at 0 with the
corresponding prescribed product paths. No inverse
of a coefficient has been used. On the double point
at 0 the term q₀ (X h−Y t) u is now zero since both
outside factors are divisible. Also f factors through
the reduced point there, so f*p₁ is zero on the double
point. The remaining first jet of d₁, after the first
value path, is exactly −q₁ g N. Once N is zero, s
reduces to the fifth product. At ∞ the analogous
subtractions first give zeros of u,p₀,q₁. In d₀
the term q₁ t u vanishes on the double point, as
do both terms in f*p₀. This leaves −q₀ t M at first
order, and s then reduces to Z (t p₁).
The jet computation here is restriction of the divided
section to the point. One need never split a double
point into two copies of the point.

For clarity on coherence, after each use of §2 the
old value path may be replaced by the path induced
by the factor and all earlier choices. The space of
the old path with its identification to that path is
contractible. In particular after the first three
steps the value zero used in dividing d₁ at 0 agrees
with the product zero obtained by substituting the
divisible factors. For products with two zeros the
two orders of using them agree by the square obtained
by composing their two paths. The same holds at ∞.
These substitutions and the divisor triangles are
functorial also in diagrams of morphisms or with
additional coefficient actions.

At the end the two points, which are disjoint, have
imposed precisely the following divisibilities, each
with its path data,

    p₀,M,q₁,Z by X,              p₁,N,q₀,V by Y,            u by XY,
    r,s by XY,                   d₀ by X²Y,                 d₁ by XY².

After division the remaining global paths are paths
for the original relations on P(1),Q(−1). Indeed
these are precisely the multipliers of the four
expressions under insertion, since f*X=X², f*Y=Y².
This proves an equivalence

    J:𝒜₀ → 𝒜₁₀

by inserting the factors and taking the prescribed
zeros. This is an equivalence on the full categories.
One can see this by applying the preceding identifications
of spaces of choices both to objects and to arrows,
taking fibres at the two endpoints in the latter case.
All functors preserve the perfect categories. In
particular J uses only the original twists and
multiplications and the canonical zeros at the divisors.

## 4. The successor and the ordinary algebra

Compose J with the ten reverse operations in reverse
row order. Call the resulting endofunctor G on 𝒜₀.
On the graphs L_n we have

    G L_n ≃ L_{n+1},                     L_n → Gᴿ G L_n invertible.        (4)

Indeed the underlying insertion sends L_n to L_{n+1}.
All tests for the reverse operations are made on
this **positive** weight. At 0 one has p₀=q₁=1
and q₀=0, and at ∞ one has p₁=1,q₀=−1,q₁=V=0.
Also t=g=h=1. Thus each step satisfies precisely
the vanishing required in §1. This proves (4).
The same proof applies to any input on which
t,g and the nonvanishing endpoint maps p₀,q₁
at 0 and p₁,q₀,q₀−V at ∞ are invertible.
Only tests on the indicated input are needed.

To obtain a finite ordinary construction, evaluate
this prescription on the [six induced generators](2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md#4-the-input-over-every-field-consists-of-ordinary-modules)
and retain their endomorphism action. In detail one
can take the directed subalgebra of their finite dg
endomorphism algebra (keep only identities on the
diagonal and discard the acyclic backward entries),
restrict to the nonpositive truncation and extend to
H⁰ on both sides, all with the directed bar resolution.
The quasi-isomorphisms here follow from the concentration
proved in that link. The resulting kernel of G over
the ordinary algebra A can be represented by a bounded
complex of bimodules. Use the functor Dₖ G Dₖ on
C=Aᵒᵖ, where Dₖ is vector-space duality. For example
form its bimodule by applying it to the regular module
with its commuting action, resolving the inner dual
if needed. This gives W in [the construction with
one chain map](2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md#1-a-rule-for-an-arbitrary-complex-of-bimodules).

Thus the preinjective and preprojective sequence
over every field now gives the ordinary cube using
only finite operations on the indicated data.
The four evaluation cones are corrections on arbitrary
inputs. **All four added terms vanish on the graphs.**
They allow the tests against arbitrary objects that
are needed in the calculation of regular Ext.
