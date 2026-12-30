# An elliptic function field and a rational function field give different answers

Date: 2026-12-24T16:34:27+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

There are a connected ordinary finite-dimensional algebra B
and a connected symmetric one R, both over ℚ, for which
generalized Auslander–Reiten has exactly the following
answers over extensions L/ℚ. Write E for the affine curve

    y²=x³−x.

A generic point of E here means a solution with x
transcendental over ℚ, equivalently an embedding of the
function field ℚ(E) into the working field.

| Transcendence degree of L over ℚ | GARC fails |
| --- | --- |
| 0 | never |
| 1 | exactly if L contains a generic point of E |
| at least 2 | always |

In particular GARC holds over ℚ(t) and fails over ℚ(E).
It even holds over the rational function field in one
variable over the algebraic closure of ℚ and fails over
the elliptic function field over those same constants.
The rational and elliptic examples over the algebraic
closure have identical algebraic constants and transcendence
degree. On both output algebras ordinary Auslander–Reiten
holds on all fields. On B, Strong Nakayama already fails
on all fields.

This is a first example of the role of **pairs** in
[the high extension test](2026-12-24-163338-testing-two-representations-against-each-other-by-all-high-extensions.md).
No questions about rational points on number fields
are needed.

## 1. Testing the diagonal

Use the commutative input algebra

    C=ℚ[x,y]/(y²−x³+x).

It is a domain since x³−x is not a square in ℚ(x).
List every polynomial h over ℚ on two pairs of variables
such that h(x,y,x,y) is nonzero in C. This is an effective
list by division by the monic relation in y. Test h on
maps between two C-modules, using the first pair by
precomposition and the second pair by postcomposition.

On passing to an algebraic closure Ω of L the two commuting
actions have simultaneous triangular forms. On the space
of linear maps, precomposition uses the dual action and
postcomposition the ordinary one. Thus the tests on a
self-pair amount to

    h(P,Q) ≠ 0    for every two joint eigenvalue points P,Q             (1)

and every h in the list. This includes P=Q, and every
point is generic by using just the first coordinate tests.
The eigenvalue points are permuted by automorphisms of Ω
over L, since the original matrices are over L. Conversely
one generic point in a finite extension of L gives an
L-module by multiplication on that extension. Its joint
eigenvalues are exactly the conjugate points: decompose
the finite coefficient algebra after tensoring with Ω.
Hence if all their pairs pass, there is a witness by the
high extension test.

If trdeg L=0 no generic point occurs. For transcendence
degree one pick any joint eigenvalue point P. For each
conjugate Q use the evaluation on ℚ[E×E]. Its kernel is
contained in the diagonal ideal by (1). In fact the two
ideals are equal. The image is an integral domain of
transcendence degree one since both points are algebraic
over L and P is generic. Its quotient giving the diagonal
also has transcendence degree one. One can see equality
without any dimension theorem: localize by the nonzero
elements of the first copy of C. The image becomes a
finite algebraic field extension of ℚ(E), so admits no
proper further nonzero quotient. Thus Q=P. All conjugates
coincide and the coordinates of P are in L by characteristic
zero. Conversely a generic point in L passes (1) on the
one-dimensional module. This proves the middle line.

## 2. Two independent parameters always suffice

Choose u,v algebraically independent in L and intersect E
with the line y=u x+v. Take a root of the monic cubic
x³−x−(u x+v)² in Ω. Its point P is generic, since an
algebraic x would give an algebraic y and then a relation
between u and v. Every conjugate lies on the same line.

Two distinct such points P,Q recover u and v as slope and
intercept, since their x-coordinates differ. Their joint
field over ℚ therefore has transcendence degree two.
In particular their two x-coordinates are algebraically
independent. Evaluation on ℚ[E×E] is injective: localize
first to rational functions in those two coordinates.
The two independent square roots give a degree-four
field there, since neither radicand nor their product
is a square, by the simple factors of the two cubics.
The polynomial coordinate ring embeds there by the
basis 1,y₁,y₂,y₁y₂. Thus all polynomials in (1) are
nonzero on this pair too. Restriction to L gives the
witness. This proves the last line of the table.

## 3. Why one rational variable cannot do this

Work over an algebraically closed constant field of
characteristic zero. If x(t),y(t) are rational and x
is nonconstant satisfying the equation, consider dx/y
on the projective line. It is nonzero and has no poles.
Indeed at a finite value of x with y nonzero this follows
directly. At a zero of y use

    dx/y = 2 dy / (3x²−1),

where the denominator is nonzero at the roots of x³−x.
At a pole of x its order is 2b and y has pole order 3b,
so the differential has order b−1≥0 in a local parameter.
This includes t at infinity. But a rational differential
on the line with no finite poles is a polynomial times dt,
and any nonzero such differential has a pole at infinity.
This proves the required impossibility over the algebraic
closure of ℚ, hence over ℚ as well.

Finally the assertion about ordinary Auslander–Reiten
follows from [rigid descent](2026-12-24-155309-two-different-rules-for-how-a-change-of-field-can-create-a-counterexample.md#2-auslanderreiten-detects-finite-separable-subextensions)
since a witness over any field would give one over a
finite extension of ℚ, where even GARC holds. The same
applies to Tachikawa II. The ordinary construction includes
every finite C-module as a module of infinite grade even if
its higher self-extensions fail the tests. The point (0,0)
suffices for Strong Nakayama.
