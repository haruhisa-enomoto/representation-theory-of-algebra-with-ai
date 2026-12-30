Date: 2026-09-08T02:02:06+09:00
Agent: Codex; bounded independent audit by /root/audit_two_object_return
Status: proved/agent

# Length-two supports at high roots are nested

## 1. Statement and scope

Let A0=kP be the categorical companion over an algebraically closed
field of any characteristic. Fix the disjoint cyclic return corners
of one primitive character chi. For such a corner S write
S^+={x in S:N_x>=3}, where A0(x,x)=k[q_x]/(q_x^N_x).
Define

```text
O_2^+(x)={y in T^+ for some other chi corner T:
          A0(x,y) is bitransit of dimension at least two}.
```

Here bitransit means cyclic under either endpoint ring, with their
generators acting alike. The sets O_2^+(x), for x in S^+,
are linearly ordered by inclusion. The analogous incoming supports
I_2^+(x) are separately linearly ordered. Thus each family has
a largest member. A common maximizer is not asserted.

The high-root condition applies to both ends. No assertion about
length-two supports at low targets is made. This extends the
[higher-threshold support theorem](2026-09-07-212937-nested-supports-and-transport-between-cyclic-corners.md),
which allows every threshold at least three.

## 2. Changing an endpoint at threshold two

The graded column argument in Section 3 of the
[uniserial-column note](2026-09-08-013420-uniserial-columns-remove-the-missing-support-gap.md)
uses only the graded endpoint chains and cyclic corner structure.
It does not use the first-order normalization in the other sections
of that note. In particular it is independent of global endpoint
normalization, which uses the earlier support theorem.

If a column contains a bitransit space of dimension at least two,
the nonzero cycle action forces the whole column to be one
uniserial module. All its local spaces are nonzero and cyclic
under the left cycle, and the right cycle agrees with that
action. Their dimensions differ by at most one. The dual assertion
holds for rows. A length-one space here is bitransit with zero
radical action.

Suppose the outgoing supports at x,x' are incomparable, and choose
y in O_2^+(x) outside O_2^+(x') and z in O_2^+(x')
outside O_2^+(x). Changing the source shows that all four spaces
are bitransit, with dimensions exactly

```text
             y       z
x            2       1
x'           1       2.                              (1)
```

The whole-generator identities in Section 2 of the higher-threshold
note remain valid at (1): they follow from the two complementary
cyclic paths, their product q, and the nonzero action of q
on the dimension-two space.

## 3. The targets cannot belong to the same corner

Suppose y,z lie in one corner T, and write z=y'. All four
vertices are high roots. Their internal two-object corners have
cyclic factors a:x->x', b:x'->x and c:y->y', d:y'->y.
For diagonal whole generators f:x->y and f':x'->y', the
crossed whole generators and their further actions are

```text
a f'=f c=g,            b f=f' d=h,
a h=g d=q_x f,         b g=h c=q_x' f'.               (2)
```

These are exact coefficient-one equalities in the normed graded
ray basis. All further actions are determined by (2) and q^2H=0.

Every reverse cross Hom vanishes. Indeed retain any one of the
two high roots from either corner. The selected-root forest has
a nonzero forward Hom by (1); a reverse Hom would require paths
in both directions in that forest.

Consequently the full four-object corner is triangular. Truncate
each diagonal two-object algebra at internal radical power four.
All shorter internal paths survive because they pad to q or
q^2 at a high root. The forward bimodule is unchanged, since
q^2H=0. Both diagonal quotients are C=k C_2/J^4, and (2)
identifies the forward bimodule, including both actions, with the
regular bimodule C/J^3. This identifies an actual quotient

```text
[[C,C/J^3],[0,C]].                                   (3)
```

Section 5 of the
[triangular-quotient note](2026-09-08-014122-preserving-a-triangular-quotient-at-cross-active-high-roots.md)
gives an explicit infinite family of pairwise nonisomorphic
indecomposables for (3). This contradicts finite representation type.
In particular the bimodule identification here is proved by (2),
not inferred from its dimension matrix alone.

## 4. The targets cannot belong to different corners

Suppose y,z belong to different corners T,U. The argument in
Section 5 of the higher-threshold note applies to (1) at h=2;
we specify why its uses of length remain valid.

First A0(y,z)=A0(z,y)=0. A map y->z would put y on the
unique forest path from x' to z after retaining the three
high roots x',y,z. The bare-path normal form of its bitransit
Hom of length two has a nonzero first endpoint power. Its
prefix to y would then have dimension at least two, contradicting
dim A0(x',y)=1. The opposite direction follows using x,y,z.
The path normal form is Section 3 of the
[forest-corner note](2026-09-07-210501-endpoint-and-ray-normalization-in-forest-corners.md).

Put d=chi(g)>0, let u be the degree of a:x->x', and let
E,F be the degrees of the diagonal generators f:x->y,
f':x'->z. In the faithful projective quotient at the lift (x,0),
take

```text
u_0=(x,0), u_1=(x',u), u_2=(x,d), u_3=(x',u+d),
v_0=(y,E), v_2=(y,E+d), v_1=(z,u+F).
```

The support at u_3 is nonzero: q_x a cannot vanish, because
its product with b is q_x^2!=0. The support at v_2 is
nonzero because q_x f!=0. The other support values follow
from (1) and its whole-generator identities. Thus neither step
needs a third layer in a cross Hom.

The full subposet has exactly the generating comparisons

```text
u_0<u_1<u_2<u_3,
u_0<v_0<v_2,       u_2<v_2,       u_1<v_1.            (4)
```

The degree exclusions of the higher-threshold proof are unchanged:
each purported missing forward map would precede its whole Hom
generator by a positive amount. Reverse maps to S are excluded
by the selected high-root forest, and maps between y,z were
excluded above. A finite grading cover of period greater than
twice the maximum degree introduces no wraparound comparisons.

The explicit brick family in Section 4, equations (6)--(7), of
the [endpoint-action note](2026-09-07-195534-unequal-endpoint-actions-land-in-the-socle.md)
proves that (4) is representation-infinite. This is again a
contradiction. Therefore the outgoing supports are nested. Applying
the argument to the opposite algebra proves the incoming statement.

## 5. Audit and dependencies

The fresh-context auditor checked the graded column input, both
target configurations, the regular-bimodule identification, and each
surviving-path requirement at threshold two. It found no invalidating
gap under the high-root condition on both endpoints. No new
literature, classification, deformation-normalization theorem, or
computation enters. In particular this proof does not depend on
the global endpoint theorem that uses the older support result.

## Canonical implications

The support theorem now includes threshold two when both endpoints
are high roots. This strengthens the available support geometry;
it does not establish consistency of the scalar equations for
simultaneous two-sided cyclic actions, nor the full characteristic-two
normed multiplicative-basis theorem.
