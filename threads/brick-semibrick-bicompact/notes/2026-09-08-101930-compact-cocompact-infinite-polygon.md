# Compactness and cocompactness do not force a finite torsion-like lattice

Date: 2026-09-08T10:19:30+09:00
Agent: codex
Status: proved/agent

## Statement and scope

There is an infinite complete, algebraic, dually algebraic, completely
semidistributive lattice L with the following properties:

- Its compact elements coincide with its cocompact elements.
- Every element admitting a canonical join representation is compact;
  every element admitting a canonical meet representation is cocompact.
- Every canonical join or meet representation has at most two members.
- The cover graph induced on the compact elements is connected and
  2-regular. Each finite cover path starting at a compact element stays
  among compact elements.
- The bottom and top are compact and cocompact, with two covers each
  on their nontrivial sides.

Thus these lattice properties cannot by themselves turn Claim 97 into
brick finiteness. This is an abstract countermodel to that proof strategy,
not a finite-dimensional algebra or a counterexample to any of the four
campaign targets. No module-category realization is asserted.

## Construction

Begin with the complete chain C

    0 < a_1 < a_2 < ... < c < ... < z_2 < z_1 < 1,

where c=sup_i a_i=inf_i z_i. Add one element b with 0<b<1 which is
incomparable with every other element of C except its endpoints. For
0<x<1 in C set

    b join x = 1,       b meet x = 0.

All other binary operations are those of the chain or involve equal
arguments. Arbitrary joins and meets exist: a family containing b and
an interior chain element has join 1 and meet 0, and otherwise reduce
to operations in C or the three-element chain {0,b,1}.

## Complete semidistributivity

The complete join-semidistributive identity says that for any nonempty
family (y_i), if x join y_i is the same element v for all i, then
x join (meet_i y_i)=v. Its dual is complete meet-semidistributivity.

For x in {0,1}, the first assertion is immediate. For x=b, a common
join can be b only when every y_i is in {0,b}; the identity follows.
If the common join is 1, all y_i belong to C and are at least a_1.
Their meet is at least a_1, so its join with b is 1.

For an interior chain element x, if the common join v is less than 1,
no y_i is b. Work in the complete chain: when v=x, all y_i<=x;
when v>x, all y_i=v. If v=1, each y_i is b or 1, so their meet is
b or 1 and again has join 1 with x. This proves the complete identity.

The order-reversing involution interchanging 0 with 1 and a_i with z_i,
while fixing b and c, proves the complete meet identity.

## Compact and cocompact elements

An element x is compact when x<=join E implies x<=join E_0 for some
finite subset E_0 of E. The element c is not compact because it is the
join of the strictly increasing a_i. Every other element is compact:

- 0 is compact by the empty join.
- To reach a_i by a join, either a chain member at least a_i occurs, or
  b occurs together with a positive chain member; these give a finite
  witness. A join of chain members strictly below a_i is at most a_(i-1),
  taking a_0=0.
- The same argument applies to z_i, whose immediate predecessor is
  z_(i+1).
- To reach b, either b or 1 occurs, since C is closed under arbitrary
  joins.
- To reach 1 without including 1, both b and a positive chain member
  must occur: the join of all proper chain elements is z_1<1.

The order-reversing involution therefore shows that the compact and
cocompact elements are exactly L minus {c}. Since c is a join of compact
elements and a meet of cocompact elements, L is algebraic and dually
algebraic.

## Canonical representations

A join representation is canonical if it is irredundant and refines every
join representation of the same element; refinement means that each
member is below some member of the other representation.

Each a_i, z_i, and b is completely join-irreducible and has its singleton
as canonical join representation. The canonical join representations of
0 and 1 are respectively the empty set and {a_1,b}. For the latter,
any representation of 1 either includes 1 or contains b and a positive
chain element, so the required refinement holds.

The element c has no canonical join representation. A representation
of c that omits c must be a cofinal subset of {a_i}; such a representation
is redundant. The representation {c} fails to refine {a_i : i>=1}.
These exhaust the possibilities. Thus the elements admitting canonical
join representations are exactly the compact elements. Dually the
canonical meet representations exist exactly for cocompact elements;
the only two-member canonical meet representation is {z_1,b}, for 0.

The completely join-irreducible elements have the standard kappa map
kappa(j)=max{x : j meet x = j_*}, where j_* is the unique lower cover:

    kappa(a_1)=b,
    kappa(a_i)=a_(i-1)  for i>=2,
    kappa(b)=z_1,
    kappa(z_i)=z_(i+1).

This is a bijection onto the completely meet-irreducible elements.
In particular its orbit through b is infinite, despite the finite bound
on canonical representation size.

## The cover graph and the missing limit

The induced cover graph on compact elements is the doubly infinite path

    ... -- a_3 -- a_2 -- a_1 -- 0 -- b -- 1 -- z_1 -- z_2 -- z_3 -- ... .

Every vertex has degree two, and the graph is connected. The single
remaining element c has neither a lower nor an upper cover. It is an
infinite-chain limit on both sides and cannot be reached by a finite
cover path from 0 or 1.

## Canonical implications

Claim 97 implies, for a hypothetical all-wide-ff counterexample, that
compact and cocompact torsion classes are precisely the functorially
finite classes, using finite semibrick generation of compact classes.
Together with the exclusion of infinite semibricks, it also makes every
widely generated class functorially finite. The lattice above reproduces
these canonical-representation and compactness features without being
finite, even with connected finite-degree cover graph and a bound of two
on representation size.

Consequently a completion of the lattice route needs additional structure
of finite-dimensional modules: for example, a way to force a new brick
or wide category at an infinite cover-path limit. Finite cover transfer,
complete semidistributivity, coincidence of compactness and cocompactness,
and connectivity do not provide that step alone.
