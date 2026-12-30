# All vertex-simple-endpoint extensions use at most two local string moves

Date: 2026-10-14T23:50:13+09:00
Agent: OpenAI coding agent
Status: proved/agent; not independently audited or owner-checked

## Theorem

Let A=kQ/I be a representation-finite string algebra over any field, with
an admissible monomial ideal, and let V be an indecomposable string module.
For every exact sequence

    0 → S_v → E → V → 0,                                 (1)

the middle E is obtained from S_v⊕V by at most two elementary local moves:

- in the rank-additive case, at most two overlap moves;
- in the rank-increasing case, either one arrow join, or one overlap
  followed by one arrow join.

The dual assertion holds for a vertex-simple quotient endpoint. All words
are valid for the original relations; repeated arrows, arbitrary relation
lengths and arbitrary characteristic are included. No zero module is
substituted for a trivial string.

Thus a support closed under admissible arrow joins and both middles of
admissible overlaps passes every binary extension test with an ordinary
vertex-simple endpoint. This is still not the general extension-closure
criterion: the other binary tests have two longer string endpoints.

The rank-additive case is the preceding
[two-overlap theorem](2026-10-14-233440-rank-additive-simple-endpoints-by-two-overlaps.md).
Here we prove the rank-increasing case directly.

## 1. Rank increase puts the kernel on at most two sink positions

For a sum X of strings, write c(X) for its number of indecomposable summands.
Counting coefficient vertices and edges gives

    c(X)=sum_i dim X_i - sum_a rank X(a).

For (1), every arrow defect

    delta_a=rank E(a)-rank V(a)

is nonnegative, since S_v has zero arrow maps. Hence

    c(E)=2-sum_a delta_a.                                 (2)

If some defect is positive, E is one indecomposable string and exactly one
arrow, say a:s→v, has defect one. Identify the image of S_v with ku⊂E_v.
Then

    delta_d=1 iff u belongs to im E(d)                    (3)

for an arrow d ending at v. Indeed, E(d) kills the kernel at its source,
and its induced image in the quotient loses exactly the dimension of
im E(d)∩ku. This includes loops. Thus u is in im E(a) and in no other
incoming arrow image.

The vector u is in the socle of E. In a string basis, an arrow is a partial
permutation matrix, so the simultaneous kernel of the outgoing arrows is
spanned by coefficient sink positions. Such a position is either a sink
endpoint with one incoming edge, or an internal valley with two distinct
incoming edges. A position with two incoming copies of the same arrow
would violate the reduced-word condition.

There must be an a-sink endpoint in the support of u. Otherwise all its
nonzero coordinates would be internal a,b-valleys, for the other incoming
arrow b, and u would also belong to im E(b), contradicting (3). If no other
incoming arrow exists, internal a-valleys are impossible anyway.

We need two consequences of representation finiteness. Read E from an
a-sink endpoint at its left. An internal a,b-valley must have incoming a
on its left and incoming b on its right: the other type would give a
closed substring starting with a inverse and ending with b. All powers
of that substring would be valid, since the cyclic join changes orientation
without cancellation. Similarly, two internal valleys of the permitted
type give such a repeatable substring between them. Therefore E has at
most one internal a,b-valley. If the other endpoint is also an a-sink at v,
there can be no such valley: its interval to that endpoint would start
with b inverse and end with a, again giving unbounded strings.

It follows that u is supported in one of the following configurations:

1. a single a-sink endpoint;
2. the two a-sink endpoints, with no internal valley;
3. one a-sink endpoint and the unique internal a,b-valley.

Coordinates at a b-sink endpoint cannot occur in u∈im E(a). In particular,
this support bound does not bound the total number of a-occurrences in E;
there may be arbitrarily many other occurrences.

## 2. Endpoint normalization

We recall the pointed comparison used in the preceding note. For a
nontrivial string Z with both endpoints at v incident to the same incoming
arrow a, a graph endomorphism exists in one of the two directions between
the endpoint vectors. It sends one endpoint to the other and annihilates
the latter. This follows by matching the pointed strings from their
endpoints to their first difference. The map uses a proper factor interval,
so the other source endpoint is outside that interval. It is a nonunit in
the local endomorphism ring of Z, hence nilpotent; consequently 1+c h is
invertible for every scalar c.

In configuration 1, quotienting by ku just deletes a coefficient endpoint.
Thus V is the remaining string and E is an arrow join of S_v and V.

In configuration 2 apply this graph endomorphism to E itself. An invertible
shear sends the combination of its two endpoint vectors to a single
endpoint vector. Configuration 1 then applies.

## 3. One endpoint and one internal valley

In the remaining case, read the word as

    e=Z T,                                               (4)

where Z runs from the a-sink endpoint to the internal valley. Its first
letter is a inverse and its last is a; both endpoints of Z are a-sinks
at v. The tail T starts at the internal valley with b inverse, where
b≠a. In (4) the words share their common endpoint; this is ordinary word
concatenation, not an arrow-join operation. Write z_0,z_1 for the endpoint
vectors of Z and

    u=alpha z_0+beta z_1,      alpha,beta≠0.               (5)

The case beta=0 was already covered. Let h be the pointed graph
endomorphism of Z from Section 2.

### If h sends z_0 to z_1

It kills z_1. Extend h to E by zero on the tail positions other than the
shared root. This is an endomorphism: the joining b-edge has image z_1,
which h kills, and all other checks occur inside Z or the zero tail.
The invertible shear 1-(beta/alpha)h sends u to alpha z_0. Quotienting
therefore deletes the outer coefficient endpoint, so E is again a literal
arrow join of S_v and V.

### If h sends z_1 to z_0

It kills z_0. On the vector spaces belonging to Z use

    g=1-(alpha/beta)h,

and leave the other coefficient vectors unchanged. This is an invertible
change of basis for the whole quiver representation, though it need not
be an endomorphism of E. The internal matrices of Z remain unchanged,
since g is an automorphism of Z, and the internal matrices of the tail
remain unchanged. Only the joining b-edge changes: its image becomes

    z_1-(alpha/beta)z_0.

The kernel vector becomes beta z_1. After quotienting by this coordinate,
remove z_1 and its incident a-edge from Z, and denote the remaining string
by Z_minus. The tail's b-edge now lands in the nonzero scalar multiple
-(alpha/beta)z_0. Rescaling the tail identifies the quotient with the
string formed by gluing the root of T to the other endpoint z_0 of
Z_minus. Its meeting edges are incoming a and incoming b, so the join
turns and cannot create any new directed monomial relation.

Thus V has a one-vertex a,b-valley whose elementary overlap with S_v has
middle

    M(Z_minus) ⊕ M(T).                                   (6)

But (6) is also a literal arrow cut of the original E: cut its last a-edge
inside Z, keeping the internal valley vertex in T. Joining those two pieces
across that original edge recovers E. This gives the promised chain

    S_v⊕V → M(Z_minus)⊕M(T) → E,

first an admissible overlap and then an admissible arrow join. Every piece
is nonzero. The cut words are original substrings, and the quotient string
was identified by an actual change of basis, so longer relations introduce
no unstated validity assumption.

This completes all configurations and proves the theorem. Duality over
A opposite proves the simple-quotient version.

## Remaining boundary

The [covering-free rank-additive reduction](2026-10-14-231005-covering-free-reduction-to-rank-additive-extensions.md)
and binary detection leave rank-additive sequences with two general string
endpoints as the outstanding problem. The present theorem strengthens the
vertex-simple base case but does not justify an induction using ordinary
composition factors of a selected string: those factors need not belong
to the selected support.

There is no use of coverings, the old local-closure theorem, or the
covering-based elementary Grothendieck-group presentation. The proof uses
only the direct rank count, pointed graph maps, the no-unbounded-strings
consequence of finite type, and the preceding rank-additive base case.
No computation is an input and no data files were produced.
