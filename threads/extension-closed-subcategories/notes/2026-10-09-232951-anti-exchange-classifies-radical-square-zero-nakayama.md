# Anti-exchange characterizes radical-square-zero Nakayama algebras

Date: 2026-10-09T23:29:51+09:00
Agent: Codex /root
Status: proved/agent. Not independently audited or owner-checked.
Question: split-anti-exchange

## The classification

Let A be a representation-finite finite-dimensional algebra over an
algebraically closed field k. All modules are finite; we describe the basic
algebra by representations along its ordinary quiver. All subcategories are
full, additive, isomorphism- and summand-closed. Let e be extension-and-summand
closure on indecomposable isomorphism classes. The following are equivalent:

1. e is anti-exchange: for closed C and distinct X,Y outside C,
   Y∈e(C∪{X}) implies X∉e(C∪{Y}).
2. A is Morita equivalent to a product of radical-square-zero Nakayama
   algebras, including semisimple components. Equivalently its basic ordinary
   quiver is a disjoint union of oriented paths and oriented cycles (loops
   allowed), and every path of length two is zero.
3. Every nonsplit short exact sequence with indecomposable endpoints has
   indecomposable middle.

Thus the converse left open after the real hereditary counterexample is true
in the owner's main case. This is a classification for the whole module
category, not for arbitrary inherited exact subcategories. The proof makes
no standardness assumption and does not use a finite-field census.

The established implication 3⇒1 uses a strictly length-increasing binary
basis. We give 1⇒2 by explicit mutual-forcing pairs, and 2⇒3 directly.
The previous real counterexample remains valid outside this field scope.
No claim of literature novelty is made.

## 1. Forks violate anti-exchange

Pass to a basic algebra kQ/I with I admissible. Each representation below
has every length-two path zero, so it satisfies I regardless of the further
relations of A. All arrows not named in the construction act by zero.

### Two different incoming sources

Suppose a→c←b occurs with a,b,c distinct. Let S_v be the vertex simples,
E_a,E_b the thin edge modules, and L the thin module on all three vertices,
with the two indicated arrows identities. These objects are indecomposable:
their nonzero one-dimensional spaces are connected by identity arrows.

Let C be the full category of modules supported on {a,c}. It is a Serre
subcategory, hence closed, even if additional arrows or relations occur.
It contains S_c,S_a,E_a, while E_b and L are outside C. There are exact
sequences

    0→S_c→E_a⊕E_b→L→0,
    0→E_b→L→S_a→0.                                      (4)

Use diagonal and difference maps at c for the first, and the evident
edge inclusion for the second. Both sequences are exact vertexwise.
Consequently E_b and L force one another over C. The first also supplies
a nonsplit decomposable middle with indecomposable endpoints. Two outgoing
arrows give the dual obstruction.

### A loop meeting another arrow

Suppose β:c→c and α:a→c with a≠c. Put P at c with basis u,v and
β(v)=u, β(u)=0. Let T be the edge module with α=id and β=0.
Let M have the same c-space and loop action as P, a one-dimensional
a-space, and α(1)=u. These are modules over A because all length-two
paths act by zero. P is indecomposable. M is indecomposable because its
c-restriction is P, and a direct summand supported at a alone would lie
in ker α=0. T is plainly indecomposable.

Take C to be the Serre subcategory supported at c, containing P and S_c.
There are exact sequences

    0→S_c→P⊕T→M→0,
    0→T→M→S_c→0.                                        (5)

In the first, embed S_c at c as the line spanned by (u,−w), where w
is the c-basis of T. The quotient identifies u with w, giving exactly
M. In the second keep ku at c and the whole a-space. Thus T and M,
both outside C, force one another. The first sequence is nonsplit with
decomposable middle. A loop meeting an outgoing arrow is handled by duality.

### Why no remaining branching is hidden

Representation finiteness over algebraically closed k excludes parallel
arrows. For two arrows between distinct vertices, the representations
with one-dimensional spaces and arrow scalars (1,λ), λ∈k, are pairwise
nonisomorphic indecomposables; all other arrows are zero. For two loops,
use k² with actions (J,λJ), where J is a nonzero square-zero Jordan block.
Their common endomorphism ring is k[J], hence local, and an isomorphism
preserving J also preserves λ. All length-two paths vanish in both
constructions. Since k is infinite, either case contradicts finite type.

If a vertex has at least two incoming or at least two outgoing arrows,
the arrows are therefore either the distinct-source/sink case or the
loop case already treated. Under anti-exchange, every vertex consequently
has at most one incoming and at most one outgoing arrow. Every connected
component of Q is an oriented path or cycle, including isolated vertices
and loops.

## 2. A surviving length-three chain also violates anti-exchange

For these quivers the algebra is Nakayama. One can see the required module
classification directly: on the sum of the vertex spaces, the sum of all
arrow maps is nilpotent, since the arrow ideal acts nilpotently. It shifts
the vertex grading along the path or cyclically. Choose homogeneous Jordan
chains, using homogeneous bases and lifts in the usual kernel/image
filtration. Each chain gives an interval along the path or cycle, and
relations select the allowed lengths. Thus indecomposables are precisely
uniserial chains. Write M(i,l) for the chain of length l with top S_i;
its composition factors are S_i,S_(i+1),…, in arrow order. Let c_i be
the length of the indecomposable projective with top S_i.

If the radical square is nonzero, some c_i≥3. First suppose the component
has no loop, so successive vertices i+1 and i+2 are distinct (indices
are cyclic on a cycle of length at least two). Set

    X=M(i,2),       Y=S_(i+1),       U=M(i,3),
    V=M(i+1,2),     S=S_(i+2).

All exist: V is the radical of U. Define the full closed subcategory

    C={N : Ext¹_A(N,S)=0}.                               (6)

Closure under extensions follows from the long exact Ext sequence, and
additive and summand closure are immediate. We claim

    S_i,U,V∈C,       X,Y∉C.                              (7)

For a nonprojective M(j,l), the kernel of its projective cover is
rad^l P_j and has top S_(j+l). Applying Hom(-,S) shows

    Ext¹(M(j,l),S)≠0 iff S_(j+l)=S.                      (8)

Indeed every map P_j→S kills rad P_j, so its restriction to that kernel
is zero; Hom(rad^l P_j,S) is nonzero exactly at its simple top. Projective
modules have zero Ext. Now X and Y are nonprojective, with syzygy top S.
For S_i the syzygy top is S_(i+1), different from S. For U and V it
is S_(i+3), different from S, unless they are projective already. This
proves (7), including oriented two-cycles and paths with an endpoint.

There are exact sequences

    0→Y→X→S_i→0,
    0→V→U⊕Y→X→0.                                       (9)

For the second, if u₀,u₁,u₂ is the chain basis of U and y is the basis
of Y, send the top basis vector of V to (u₁,−y) and its next vector to
(u₂,0). The quotient has the length-two chain X. This description remains
valid when a vertex repeats in an oriented two-cycle. The middle U⊕Y
is not isomorphic to V⊕X, so this sequence is nonsplit.
By (7) and (9), X and Y force one another over the closed C. Anti-exchange
fails, and the second sequence has a decomposable binary middle.

For a loop component, the algebra is k[t]/(t^L). If L≥3, put
J_r=k[t]/(t^r). Over the closed zero category, J₁ and J₂ force one another:

    0→J₁→J₂→J₁→0,
    0→J₂→J₃⊕J₁→J₂→0.                                  (10)

The second has exactly the chain maps used in (9). All these modules
exist for every L≥3. This finishes the obstruction when the radical
square is nonzero.

## 3. The radical-square-zero case is sufficient

For an oriented path or cycle with radical square zero, the indecomposables
are the vertex simples and the length-two modules E_α on individual arrows.
Every E_α is projective and injective: it is the entire projective at the
arrow's source and the entire injective at its target, since there is at
most one outgoing and at most one incoming arrow and no length-two path.
Hence a nonsplit extension with indecomposable endpoints must have two
simple endpoints. Along an arrow α:i→j its middle is E_α, and these
are all possibilities; a loop gives the same assertion for a self-extension.
This proves statement 3 and therefore 1.

Concretely the whole closure consists only of the rules

    {S_i,S_j}→E_α             for each arrow α:i→j,        (11)

with the unary rule {S_i}→E_α for a loop. Edge modules never trigger
further rules. Equivalently an additive support is closed exactly when it
contains E_α whenever it contains both endpoint simples. This also gives
a direct check of anti-exchange: a newly adjoined edge produces nothing;
a newly adjoined simple may produce edges but never another simple.
Products of components preserve this description. Morita equivalence
preserves all the categorical properties used above.

## Canonical implications and boundary

Add the exact algebraically closed finite-type classification as claim 30.
Retire split-anti-exchange as answered affirmatively, with the stronger
classification. Preserve the real hereditary counterexample at its original
scope; do not erase the field boundary or develop it further.

Open relative-anti-exchange: the quiver and ambient-simple argument uses
all of mod A. For an inherited exact subcategory E, the interval [0,E]
may have anti-exchange even when A fails the classification. It remains
unsettled here whether the indecomposable-middle converse extends to that
relative setting over algebraically closed fields. This is not answered
by merely applying the ordinary quiver of A.
