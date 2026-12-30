# Rank-additive extensions with a vertex-simple endpoint use at most two overlaps

Date: 2026-10-14T23:34:40+09:00
Agent: OpenAI coding agent
Status: proved/agent; not independently audited or owner-checked

## Statement and scope

Let A=kQ/I be a representation-finite string algebra over any field, with
an admissible monomial ideal. Let S_v be the ordinary vertex simple at v
and let M(w) be an indecomposable string module. An exact sequence is
**arrow-rank-additive** when the rank of each arrow in its middle is the
sum of its ranks in the two endpoints.

**Theorem.** The middle of any arrow-rank-additive sequence

    0 → S_v → E → M(w) → 0                                (1)

can be obtained from S_v⊕M(w) by at most two forward elementary overlap
moves. At each move the current two string summands are replaced by the
two crossed middles of an admissible overlap. The split case uses no move.
The dual assertion holds when the quotient endpoint is a vertex simple.

Consequently, a support closed under all admissible overlap middles is
closed under rank-additive binary extensions with a vertex-simple endpoint.
No arrow-join hypothesis is required for this conclusion. The theorem
allows repeated arrows, longer relations and arbitrary characteristic.

This is a base case, not the full local extension-closure theorem. General
indecomposable string endpoints remain to be handled.

## 1. Rank-additive classes with a simple submodule

Write V=M(w). Choose vertexwise vector-space splittings in (1). Since S_v
has zero arrow maps, the only off-diagonal blocks are functionals

    z_a: V_s → k          for arrows a:s→v.                (2)

For such an arrow, rank additivity is equivalent to z_a vanishing on
ker V(a). Thus it is uniquely of the form

    z_a = lambda_a V(a),    lambda_a in (im V(a))*.        (3)

Here compositions are written as maps on vectors; in particular (3)
means first apply V(a), then lambda_a.

Every collection (3) satisfies the defining relations. For a monomial
relation a_1...a_m, every contribution to its off-diagonal block except
that of the last arrow vanishes, since a nonempty suffix acts as zero
on S_v. The remaining contribution is
lambda_(a_m) V(a_m)...V(a_1)=0. Relations not ending at v have no such
block. This also handles loops and arbitrary relation lengths.

Changing the splitting at v changes the lambda_a by the restrictions of
one functional on V_v; changes at other vertices have no effect. Therefore
the vector space of rank-additive extension classes is

    (direct sum over a:s→v of (im V(a))*) /
                      restrictions of V_v*.              (4)

With zero or one incoming arrow this space vanishes. With two distinct
incoming arrows a,b, restriction of lambda_a-lambda_b identifies (4) with

    H*,       H=im V(a) ∩ im V(b).                         (5)

Indeed, two functionals agreeing on the intersection glue to a functional
on im V(a)+im V(b), and then extend to V_v. Conversely, any functional on
H extends to im V(a), proving surjectivity in (5).

For a string module, every arrow matrix is a partial permutation matrix.
Thus H has a basis indexed by the coefficient positions at v with an
incoming a-edge on one side and an incoming b-edge on the other. Call
these positions **a,b-valleys**. The two incident arrows are distinct:
otherwise the word would contain immediate inverse cancellation.
Coordinate vectors in H* are precisely the elementary overlaps of S_v
with V at the corresponding one-vertex valley. One can see this directly
from (3): a single nonzero coordinate separates the two incoming edges
at that valley into two copies of the vertex, producing the two cut arms.

## 2. There are at most two valleys

Read w in a fixed direction. Each a,b-valley has one of two types:
its left edge is a and right edge is b inverse, or the reverse assignment.
Two distinct valleys of the same type would bound a nonempty closed
substring starting with b inverse and ending with a, or starting with
a inverse and ending with b. All its positive powers are strings:
at a cyclic join there is a direct-to-inverse change with distinct arrows,
so there is neither cancellation nor a directed monomial relation across
the join. All other checks already occur in the original substring.
This produces strings of unbounded length, contrary to finite type.

Hence there are at most two valleys; if there are two, they have opposite
types. In particular,

    dim Ext^1_rank-additive(V,S_v) ≤ 2.                    (6)

If a class has at most one nonzero coordinate in (5), its middle is split
or one elementary overlap middle. Only the class supported on both valleys
remains.

## 3. The pointed comparison needed for the mixed class

We use the following elementary graph-map fact. Suppose two strings P,Q
have designated endpoints at v, each incident to the same incoming arrow a.
There is a graph map in at least one direction P→Q or Q→P sending the
endpoint basis vector to the other endpoint basis vector.

To construct it, read both strings away from these endpoints and match the
maximal common initial word. After the common incident arrow, uniqueness of
nonzero predecessors and successors makes a first divergence have opposite
orientations; stopping first is the corresponding boundary case. The common
word is a factor occurrence in one string and a submodule occurrence in
the other. Identity on that word and zero elsewhere is the required map.
Equivalently, with P,Q both read toward v, they have a common suffix m
which is a factor in the source and a submodule in the target. The suffix
contains the incident arrow a. Longer relations cause no issue: the maps
use substrings of the given valid words.

A useful special case is a nontrivial string Z with both endpoints at v,
each incident to the same incoming arrow b. Comparing its two pointed
readings gives an endomorphism h sending one endpoint vector to the other
and annihilating the latter. Its source factor interval contains just the
first of those endpoints. It cannot be the whole string: a whole-string
map interchanging the endpoints would identify the word with its inverse,
which is impossible for a nonempty reduced word. Thus it is a noninvertible
endomorphism of an indecomposable finite-length module, and is nilpotent.
The automorphisms 1+c h therefore send any linear combination of the two
endpoint vectors having both coefficients nonzero to a nonzero multiple of
one endpoint vector, by choosing c to cancel the other coefficient.

The comparison is also the incoming-arrow dual of the pointed comparison
in [the earlier cut-extraction note](2026-10-14-210107-many-occurrence-cuts-with-an-arrow-zero-endpoint.md#1-the-pointed-string-comparison-used-below).
No cut-extraction theorem or covering argument is used here.

## 4. Write the mixed middle as a one-dimensional amalgamation

Label the two valleys so that

    w = P Z Q^{-1},                                       (7)

where P and Q, both read toward v, end with incoming a, while the central
string Z starts with b inverse and ends with b. Thus both endpoints of Z
are b-sink endpoints at v. The strings P,Q,Z are all nonzero, Z is nontrivial,
and a and b are distinct. Each is a substring of w or its inverse.

Let p,q be the endpoint basis vectors of P,Q, and let z_1,z_2 be the
endpoint basis vectors of Z, in the order of (7). In (3), use a splitting
for which lambda_b=0 and lambda_a is supported only on the two valley
coordinates, with nonzero values alpha,beta. If u spans the submodule S_v,
the images of the two a-arms are then

    p ↦ z_1+alpha u,        q ↦ z_2+beta u.                (8)

The central Z maps by its original coefficient vectors. These maps give
a surjection P⊕Q⊕Z→E. Away from the two valleys it is the evident identity
on the disjoint portions of w. At v its kernel is the one-dimensional
submodule spanned by

    beta p - alpha q - beta z_1 + alpha z_2.              (9)

Thus E is obtained by identifying the line generated by beta p-alpha q
in P⊕Q with the line generated by beta z_1-alpha z_2 in Z. This description
is valid over every field, including characteristic two.

Suppose first that the pointed comparison gives f:P→Q, f(p)=q. The block
shear on P⊕Q with Q-component increased by (alpha/beta)f sends
beta p-alpha q to beta p. Therefore the Q summand splits off after taking
the quotient by (9). Independently, the pointed endomorphism of Z from
Section 3 sends beta z_1-alpha z_2 to a nonzero multiple of one endpoint.
After rescaling, the remaining quotient simply identifies p with that
endpoint of Z.

Since the incident arrows are distinct incoming arrows a,b, this
identification gives a string: its join changes orientation, so no original
directed relation can cross it. Consequently the mixed middle is one of

    Q ⊕ M(P Z),       Q ⊕ M(P Z^{-1}).                   (10)

Here and below P,Q also denote their string modules when used as direct
summands. If the comparison instead gives Q→P, the symmetric conclusion is

    P ⊕ M(Q Z),       P ⊕ M(Q Z^{-1}).                   (11)

These conclusions do not assume that the mixed class is a scalar multiple
of a coordinate class.

## 5. Reach these middles by at most two overlaps

The one-vertex overlaps at the first and second valleys of w give

    S_v⊕M(w) → P⊕M(Z Q^{-1}),
    S_v⊕M(w) → M(P Z)⊕Q.                                (12)

The arrows here denote replacement by an overlap middle, not module maps.

Assume f:P→Q as in Section 4. The first possibility in (10) is already the
second middle in (12). For the other, write the common suffix from the
pointed comparison as

    P=P_0 m,        Q=Q_0 m,

with m a factor in P and a submodule in Q. Invert the second summand in the
first middle of (12), so that it reads Q Z^{-1}. The occurrence m is still
a submodule occurrence there: the extra boundary at its endpoint is the
incoming b-edge of Z^{-1}. It follows that the overlap of P with Q Z^{-1}
along m has crossed middles

    M(P Z^{-1}) ⊕ Q.                                    (13)

This is the required second move. The only possible failure of two-sidedness
is P_0=Q_0=empty, in which case P=Q=m and (13) is isomorphic to the previous
middle already, so no second move is needed. The crossed words are valid:
Q is an original arm and the join between P and Z^{-1} changes from incoming
a to inverse b, with a≠b.

If Q→P, apply the symmetric argument starting from the second middle in
(12). Its additional overlap yields P⊕M(Q Z); the other possibility in
(11) is already the first middle in (12), since Q Z^{-1} and Z Q^{-1}
are inverse words. Thus both cases use at most two moves.

This proves the theorem. Vector-space duality gives the vertex-simple
quotient version over A opposite, preserving finite string type, rank
additivity, and all overlap operations.

## 6. The remaining problem really can be restricted to binary endpoints

The [rank-additive reduction](2026-10-14-231005-covering-free-reduction-to-rank-additive-extensions.md)
removes rank-increasing extensions from the full local-closure problem.
Its image-insertion functor J identifies rank-additive extensions with ordinary
extensions in the extension-closed image D inside mod B.

Suppose C passes every rank-additive extension test with indecomposable
endpoints. Then J(C) passes every ordinary extension test with indecomposable
endpoints in mod B: its endpoints lie in D, so its middle lies in D, and
compression gives exactly such a rank-additive test in C. The general
[indecomposable-endpoint detection theorem](2026-09-15-222757-binary-extension-implications-and-hom-hammocks.md)
makes J(C) extension-closed. Compressing back shows that C is closed under
all rank-additive extensions, including decomposable endpoints. This argument
uses the ordinary module theorem, not an unproved relative-exact variant.

Moreover, for any sum X of strings its number c(X) of indecomposable summands is

    c(X) = sum_v dim X_v - sum_a rank X(a).

For a single string this counts coefficient vertices minus edges, and direct
sums give the general formula. Hence a rank-additive extension of two
indecomposable strings has exactly two indecomposable middle summands.

Thus it remains enough to handle rank-additive sequences

    0 → M(x) → M(e)⊕M(f) → M(y) → 0

with all four terms indecomposable strings. The present theorem handles the
case where x or y is a vertex, including genuinely mixed two-dimensional
extension spaces. It provides a direct small model of overlap straightening,
not a proof of straightening for arbitrary indecomposable string endpoints.

The proof is symbolic and uses no computational evidence. Scratch QPA probes
motivated the mixed two-overlap case; they are not a premise or a durable
computational census. No data files were produced for this result.
