Date: 2026-09-08T10:27:59+09:00
Agent: Codex; bounded independent audit by /root/audit_two_object_return

# A two-sided whole map with no two-sided ordinary path

Status: proved/agent using the identified string-module classification input;
the unrestricted all-B-path assertion is refuted. This is an auxiliary route
obstruction, not a counterexample to multiplicative-basis existence.

## 1. Exact boundary

For a positive primitive ray-weight character chi, put q=sum_(c_x=chi) q_x.
A ray u is L, R, or B when only qu, only uq, or both are nonzero.
The proposed assertion that every whole B ray has an ordinary path made
entirely of B arrows is false, even for a representation-finite categorical
companion whose supporting generators square to zero and are ordinary loops
in its full support corner. Here “ordinary” in the proposed conclusion means
ordinary in the entire algebra, not in the support corner.

We give a three-object example over every algebraically closed field. Its
positive Hochschild component at chi is zero. Consequently this example does
not disprove an assertion that additionally assumes chi is an actual nonzero
residual mesh character. Nor does it settle the weaker proposed restriction
on the interior L/R positions of paths in an essential whole B contour: the
whole B ray in this example has only one ordinary path.

## 2. The algebra and its rays

Use left-to-right paths and covariant quiver representations, equivalently
right modules. Let C have vertices x,y,z, loops p at x and r at z, arrows

```text
x --a--> y --b--> z,
```

and relations

```text
p^2=0,       r^2=0,       p a b = a b r.                 (1)
```

Put f=ab and w=pab=abr. Multiplying the last relation by p or r gives
pabr=0. The nonzero endpoint spaces have bases

```text
C(x,x): 1_x,p       C(y,y): 1_y       C(z,z): 1_z,r
C(x,y): a,pa        C(y,z): b,br      C(x,z): f,w.        (2)
```

All other endpoint spaces are zero. To see independence in (2), first impose
p^2=r^2=0. Among the remaining paths, the ideal of the third relation
identifies pab with abr and kills pabr; it contains no other relation among
the displayed paths. Thus dim C=11. Their products are zero or another
displayed element with coefficient one. Every relation is homogeneous in
ordinary path length, so this basis is adapted to every ordinary radical
power.

The endpoint-unit orbits in each two-dimensional space are its whole
bimodule generators and its last line. The table therefore contains exactly
one representative of every nonzero ray. Its literal zero products also
have zero ray product: there is no composable zero ray pair for which a
middle radical insertion survives. At y there is no radical generator; at
x and z this follows directly from p^2=r^2=0 and (2). Hence

```text
C is isomorphic to k ray(C).                            (3)
```

Every ray weight is determined by the weights of p,a,b,r, subject only to
weight(p)=weight(r), from pab=abr. The universal weight lattice is therefore
free on weight(p),weight(a),weight(b). Set

```text
chi=weight(p)=weight(r),       q=p+r.                    (4)
```

This character is primitive and positive for the categorical grading once
C is identified with its companion. Its support is Y={x,z}. We have

```text
qa=pa !=0,  aq=0;     qb=0,  bq=br !=0;
qf=w=fq !=0.                                           (5)
```

Thus a is L, b is R, and f is a whole B ray. The only ordinary path
representing f is ab. The ordinary arrows of C are p,a,b,r; p and r are
not chi-shiftable and none of these four arrows is B. This proves the
claimed failure, once finite representation type is established.

## 3. Removing one projective-injective

Let P_x=e_x C. At x,y,z its ordered bases are respectively (1,p), (a,pa),
and (f,w). Both a and b act by the identity matrix, and p and r act by
the same square-zero Jordan matrix. In particular soc P_x is the simple
at z spanned by w and is essential.

For every vertex t, pair C(x,t) with C(t,z) by taking the coefficient of
w in their product. In the first space use the displayed bases above;
in the second use (f,w), (b,br), and (1,r), respectively. Each matrix is

```text
0  1
1  0.                                                  (6)
```

Associativity makes these nondegenerate pairings natural in t. They give
P_x isomorphic to the injective right module D(C e_z), where D is vector-
space duality. This is valid in characteristic two as well.

If a finite-dimensional module M has nonzero w-action, choose v in M_x
with vw!=0. The map P_x -> M sending 1_x to v is injective: its kernel,
if nonzero, meets the essential socle, whereas w has nonzero image. Since
P_x is injective, the map splits. Removing such summands finitely many
times leaves a module annihilated by w. Consequently every indecomposable
C-module is P_x or an indecomposable module over

```text
D_0=C/(w)=kQ/(p^2,r^2,pab,abr).                         (7)
```

Modules annihilated by w have the same morphisms and decompositions over
C and D_0. It remains to prove D_0 representation-finite.

## 4. A finite string problem

The explicitly monomial algebra D_0 is a string algebra. Each vertex has
at most two incoming and two outgoing arrows, and every arrow has at most
one permitted immediate predecessor and successor. The nonzero length-two
paths are pa,ab,br, and every directed length-three path is zero. These
check all six conditions in Butler–Ringel's Section 3 definition, pp.156–157.

A reduced admissible string walk uses arrows and formal inverses, has no
immediate reversal, and contains none of p^2,r^2,pab,abr or their inverses.
Every such walk has length at most six. Indeed, call ab a full traversal
of the bridge x--y--z, and also allow its inverse. A second full traversal
would have to reverse direction at an endpoint. After ab, turning by r is
forbidden by abr. Turning by r^-1 and then returning along b^-1 a^-1 is
forbidden by (abr)^-1. The two turns after b^-1 a^-1 are excluded dually
by pab or its inverse. Two successive loop letters either cancel or form
a square forbidden by p^2 or r^2, including the inverse squares. Thus a
walk has at most one full traversal. Before and after it there are at most
one extra bridge edge and one loop letter on each side, giving length at
most 2+2+2=6. Without a full traversal the length is at most three.
The bound is attained, for example, by b r b^-1 a^-1 p a.

There are finitely many such strings and no bands: the powers of a
nonempty band would be arbitrarily long admissible strings. The unnumbered
classification theorem of Butler–Ringel, p.161, says that string and band
modules form a complete list of the finite-dimensional indecomposables of
a string algebra. Applying that theorem to (7) proves D_0, and hence C,
representation-finite. No census or computer calculation is used.

The already reconstructed
[projective-ray comparison](2026-09-07-151801-projective-ray-comparison-without-zero-detection.md),
Section 1, now identifies C's actual categorical companion with k ray(C).
Together with (3), this realizes the example as an actual companion. A
chosen ordinary grading of an arbitrary algebra alone would not justify
this step.

## 5. What the example leaves intact

Inside the full support corner e_Y C e_Y, the map f is an ordinary B
arrow, and p,r are ordinary loops. The
[ordinary-support-loop theorem](2026-09-08-082804-ordinary-loops-on-character-support-give-integral-partial-lifts.md)
concerns ordinary paths in that corner. It is therefore consistent with
this example. Passing from those relative arrows back to ordinary arrows
of the full algebra can introduce an L,R segment.

More directly, the only chi-shiftable nonidentity rays are a,b,f. The only
nonzero-product Leibniz relation with shiftable output is

```text
[f]=[a]+[b].                                           (8)
```

Thus G_chi is free of rank two. There are no active zero-pair equations,
so the derivation equations are the same and every F2 derivation lifts
integrally. In fact HH^2(C)_chi=0 in every characteristic by a direct
calculation. Compute the Hochschild complex relative to the separable
algebra spanned by the vertex idempotents. Its only normalized weight-chi
two-cochain slot is (a,b) -> w. The only one-cochain slots are a -> pa,
b -> br, and f -> w. Their differential in the two-cochain slot is
d_a+d_b-d_f, which is surjective over any coefficient field, and even
over Z. This proves the vanishing without a Bockstein input. It is not
needed to establish finite representation type or the path counterexample.

The unique ordinary path ab is not an essential contour. The nontrivial
path equality pab=abr has common ray w, which is deep and not chi-shiftable.
Accordingly the example does not refute the essential-contour assertions in
[the endpoint-type refinement](2026-09-08-094105-one-sided-contours-and-closed-two-sided-walks.md).
In particular it does not decide whether a mixed path of an essential
whole B contour must start with its first L arrow and end with its last
R arrow. Compatibility of those contour rows and the closed-B-walk periods
remains open, as does full indicator coverage.

## 6. The literature input and its dependency cost

The only added literature theorem is:

M.C.R. Butler and C.M. Ringel, *Auslander–Reiten sequences with few middle
terms and applications to string algebras*, Communications in Algebra
15(1–2) (1987), 145–179, DOI 10.1080/00927878708823416. Use Section 3,
pp.156–163, specifically the definition at pp.156–157 and the unnumbered
classification theorem at p.161. Bibliographic identity is also available
in the [Bielefeld institutional repository](https://noah.nrw/ubbihs/content/titleinfo/5107693).

The local derivative is `references/derived/text/butler-ringel-string-algebras.txt`:
definition lines 535–583; theorem lines 822–835; proof mechanism lines
837–913. The source images at PDF pages 13 and 17 were checked against
the definition and theorem. No characteristic-two exclusion is present in
this classification theorem; a restriction in a later skew-group example
has a different scope. The paper's path/module convention uses an opposite
quiver; reversing that convention preserves the string conditions and the
classification used here.

The theorem's proof is the Gelfand–Ponomarev functor method: string and band
functors S_i, cut functors F_i, isomorphism reflection, and lifts of the cut
quotients split every module into the corresponding summands. Butler–Ringel
states the needed proposition at pp.162–163 and directs the detailed method
to C.M. Ringel, *The indecomposable representations of the dihedral 2-groups*,
Mathematische Annalen 214 (1975), 19–34. The latter treats square-zero
operator pairs; the general string-algebra statement used here is the
explicit Butler–Ringel theorem, not a claim that the 1975 theorem itself
already has that scope.

The 1975 source's introduction and pp.21–30 were inspected: its proof uses
linear relations, ordered kernel/image subfunctors, two filtrations, and
lifts of vector-space bases. It does not invoke multiplicative bases of
algebras, standardness, ray categories, or a covering classification. Its
reference list cites Gelfand–Ponomarev (1968). Butler–Ringel also cites the
Donovan–Freislich generalization, but that alternative is not an additional
input to this application of its stated theorem. The ordinary linear
algebra in the functor method is different from the basis-normalization
conclusion being pursued here.

This records the retained cost honestly: the string-module classification
is a checked literature input to the auxiliary counterexample, not a
self-contained theorem newly reproved by this program. It is applied only
to the explicitly presented monomial algebra (7). It supplies no
normalization theorem for a general representation-finite algebra.

The Benson originals were left unchanged. The existing Butler–Ringel text
was reused. Ringel's 1975 source was prepared with

```text
uv run python tools/prepare_reference.py [local literature archive: r/ringel_cm/the-indecomposable-representations-of-the-dihedral-2-groups.pdf] --slug ringel-dihedral-two-groups-1975
uv run python tools/reference_metadata.py
```

The resulting derivative and provenance are
`references/derived/text/ringel-dihedral-two-groups-1975.txt` and its
`.metadata.json`; catalog refresh completed successfully.

## 7. Audit and consequence

The bounded independent auditor checked the projective-injective pairing,
the splitting reduction, and the length-six walk bound. Its exact-text
audit also checked the rays, companion identification, primitive character,
equation group, and non-residual and non-essential scope qualifications. It
supplied the direct Hochschild calculation in Section 5 to justify the
all-characteristic vanishing. Both the lead and auditor inspected the cited
Butler–Ringel definition, theorem, and decomposition proposition. The lead
checked the source images and the deeper Ringel-1975 dependency route;
the auditor did not independently repeat those latter checks. The abandoned
direct matrix-normal-form argument is not used as evidence.

## Canonical implications

Finite representation type, primitive square-zero character support, and
ordinary loops in the full support corner do not force a whole B ray to
have an all-B ordinary path in the full algebra. That shortcut cannot
justify the missing interior-position restriction for essential B contours.
The full characteristic-two multiplicative-basis goal remains open.
