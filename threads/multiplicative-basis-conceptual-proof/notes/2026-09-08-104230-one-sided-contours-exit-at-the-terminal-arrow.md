Date: 2026-09-08T10:42:30+09:00
Agent: Codex; bounded independent audit by /root/audit_two_object_return

# The first one-sided exit is terminal in a controlled contour

Status: proved/agent; simultaneous contour compatibility remains open

## 1. Statement

Let A0=kP be an actual categorical companion over an algebraically closed
field, in any characteristic. Fix a positive primitive ray-weight character
chi and use q=sum_(c_x=chi) q_x and the L,R,B types of the
[one-sided contour theorem](2026-09-08-094105-one-sided-contours-and-closed-two-sided-walks.md).

Let f:x→z be a whole type-L common ray of an essential contour. Exactly
one of its two ordinary paths starts with an L arrow a; the other starts
with B arrows. The latter path consists entirely of B arrows except for
its terminal arrow ell, which is L. Thus its effective equation is

```text
[a] - [b_1] - ... - [b_m] - [ell] = 0,      m>=1,       (1)
```

and now the equality of ordinary paths has the more precise form

```text
a v = b_1 ... b_m ell = f,                              (2)
```

where v is nonempty. Dually, for an essential whole R ray, the path
ending in B arrows has exactly one R arrow at its beginning and is
otherwise B. These assertions need no square-zero hypothesis.

The conclusion concerns essential one-sided common rays. It makes no
assertion about the interior L/R positions in an essential B contour.

## 2. Two proper L prefixes are impossible

We use the following extension of the six-point argument in Section 3 of
the one-sided contour theorem. Suppose u and v are nonempty proper prefixes
on the two different ordinary paths of an essential whole L common ray f,
and that both u and v are L. Write

```text
u s = v t = f.                                         (3)
```

The two-branch theorem says the paths are simple and internally disjoint;
the proper segments are whole and have unique ordinary paths. In particular
u,v have different targets, neither target is x or z, and both suffixes
s,t are nonidentity.

Neither u nor v factors through the other. For example u h=v would
supply a second ordinary path for the proper segment v, starting with the
first arrow on u's contour side; its first arrow differs from that of v.
Every nonzero ray h has an ordinary path representative. The uniqueness of
proper paths therefore excludes the comparison. The same argument works
in the other direction.

Take the six points

```text
1_x, q_x, u, v, q_x u, q_x v                            (4)
```

in the faithful projective support poset of a finite thin categorical grading
cover. Its construction and finite-type transfer are the already proved
ones used in the one-sided contour theorem. We show that its full induced
order is exactly

```text
1_x → q_x → q_x u, q_x v,
1_x → u,v.                                             (5)
```

A comparison q_x→u or q_x u→v would make a whole ray a proper source
layer. The dual labels give the other such exclusions. A comparison
u h=q_x gives u(h u)=q_x u!=0; the full weight of the local endomorphism
h u is chi. Primitivity identifies it with the first generator at u's
target, making u B, a contradiction. The same excludes v→q_x. Type L
excludes u→q_x u and v→q_x v. Both-shifted comparisons cancel to the
excluded comparisons between u,v. Comparisons pointing to 1_x or from a
shifted prefix back to q_x have negative categorical degree.

It remains to exclude the two cross comparisons. If u h=q_x v, multiply
by t in (3). Then

```text
u h t=q_x f,           u s=f,
weight(h t)=weight(s)+chi.                              (6)
```

The endpoint chain and primitive full weight identify h t with s^+.
The L-input/L-output product mask for u s=f gives u s^+=0, contradicting
(6). The other cross comparison is identical with u,v interchanged.
This checks every extra comparison, proving (5).

The incidence algebra of (5) has an explicit infinite family of bricks.
Put k^2 at 1_x and q_x, with identity along their arrow, and k at each
of the other four points. Use the rows (1,0), (0,1), (1,1), (1,lambda)
on the four arrows to the leaves. The first two rows and the identity
make a central endomorphism diagonal; the third makes it scalar. The
fourth then distinguishes lambda under isomorphism. This is the same
six-vertex affine-D5 obstruction as before and works in every characteristic.
A full corner of the representation-finite incidence algebra cannot contain
this family. Thus two such proper L prefixes are impossible.

## 3. Applying the prefix exclusion

By the endpoint-type theorem exactly one first arrow a is L and the
other is B. Follow the latter path through its maximal initial B string
b_1...b_m, with m>=1. It cannot remain all-B because its total ray f
is L. Let ell be its first non-B arrow. The nonzero product masks say
ell is L. The prefix u=b_1...b_m ell is L: the source shift transfers
along the B prefix and survives on ell, while the target shift is killed
by ell. The ordinary prefix products are nonzero because they factor f;
their required source shifts survive because q_x f!=0.

If ell were not terminal, u would be a proper L prefix. The arrow a
on the other path is also a proper L prefix: a whole common ray with
two distinct ordinary paths cannot itself be an ordinary arrow. Section 2
would give a contradiction. Hence ell is terminal, proving (2). Passing
to the opposite category proves the R statement, including the position
of its R arrow at the beginning of the path.

## 4. Consequence for one-sided graph rows

In the square-zero character setting, the graph from the earlier theorem
has an edge a→ell for each equation (1). Its B label is a path from
the source of a to the source of ell. Equation (2) now also supplies
a nonempty ordinary path v from the target of a to the target of ell.
Thus a directed cycle of L rows gives two closed directed ordinary walks:
the B prefixes join its sources, and the complementary paths v join its
targets. The source walk has the previously identified occurrence-count
period. No nonzero total product is asserted for either walk, and no
primitivity or saturation of their combined equations follows here.

For R rows both walks use reversed graph-cycle order: the B suffixes
concatenate on targets, and the complementary paths concatenate on sources.

This sharpens the geometry of the one-sided equations. It does not eliminate
the B essential rows or settle their interaction with these periods. Full
indicator coverage and the characteristic-two normed-basis goal remain open.

## 5. Audit and dependencies

The bounded independent audit checked the replacement of ordinary first
arrows by whole proper prefixes in the six-point exclusion, every possible
extra comparison, and the primitive-weight identification in (6). The exact-
text audit also checked both closed-walk orientations. Its clarification of
ordinary-prefix and shifted-prefix survival is incorporated in Section 3.

The proof uses the existing whole-path, two-branch, product-mask, and finite
projective-support results. It reuses the previous six-point affine-D5
family; no new source configuration, classification theorem, computer
calculation, old endpoint-factor lemma, or contour-shape theorem enters.
The string-classification input in the separate mixed-path counterexample
does not enter this proof.

## Canonical implications

The one-sided controlled-contour theorem now specifies the complete branch
that starts or ends with B arrows: it has just one one-sided arrow, at
the opposite endpoint of the path. The one-sided functional-graph cycles
also have the complementary closed walks described above. The essential
B-contour interior-position problem and global indicator coverage remain open.
