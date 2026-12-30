Date: 2026-09-08T09:07:15+09:00
Agent: Codex; bounded independent audit and shorter length-bound argument by /root/audit_two_object_return
Status: proved/agent; general characteristic-two indicator coverage remains open

# A nondeep return bounds its entire cyclic corner

## 1. Statements and scope

Let A0=kP be the categorical companion of a basic representation-finite
algebra over an algebraically closed field, in any characteristic. Use its
normed homogeneous ray basis and left-to-right composition. Fix a primitive
positive character chi=c_b and suppose b has an external nondeep return.
Thus, for S=S_b, there are whole generators e:b→x and l:x→b with
x outside S and q_b e l≠0. The [return theorem](2026-09-08-055523-nondeep-return-chains-and-a-three-object-detector.md), Sections 1–3, gives

```text
N_b=4,  e l=q_b^2,  l e=0,  q_b e≠0,  l q_b≠0.     (1)
```

We prove the following restrictions on the whole cyclic return corner S.

* Every c in S has local length N_c equal to three or four.
* If c is in S and y is outside S, then q_c A0(c,y)≠0
  implies dim A0(c,y)=2. Dually A0(y,c)q_c≠0 implies
  dim A0(y,c)=2. Both one-sided and two-sided actions are included.
* For q_S=sum_(c in S)q_c and e_S=sum_(c in S)e_c, one has
  q_S^2 e_S A0(1-e_S)=0 and (1-e_S)A0 e_S q_S^2=0.
  The element q_S^2 is central in A0 and generates a square-zero,
  ray-spanned ideal supported on S.

The length assertion only concerns a surviving action at the endpoint in S.
It does not bound a Hom whose only surviving chi-action is at the outside
endpoint. External two-sided Homs at vertices other than b remain possible
under these statements; the earlier exclusion applies at b itself.

There is also an integral coefficient consequence. Let E_B be free on the
chi-shiftable nonidentity rays with both endpoint actions, and impose only
the direct B relations [rs]=[r]+[s] for nonzero products with all three
rays of this type. Choose the cyclic arrow alpha leaving b in the
ordinary quiver of the full corner S. Counting occurrences of alpha on
internal cyclic paths, and assigning zero to every other B ray, defines
an integral homomorphism from this direct-relation group to Z. It sends
[q_b] to one, so that element generates a split free summand there.

These are structural and integral-presentation statements, valid in every
characteristic. They do not assert that this coefficient tuple satisfies
the remaining one-sided graph equations, or that a detecting return corner
occurs for every residual character. The full characteristic-two basis theorem
remains open.

## 2. The one-sided bound and the local lengths in S

First record a shorter dependency for the one-sided bound used below.
This preliminary fact does not require a nondeep return: at any primitive
root of local length N>=4, every whole one-sided Hom controlled there
has length at most two. Keep the six-point projective-support proof in
Section 2 of [the one-sided Hom length note](2026-09-08-072754-partial-integral-lifts-with-only-local-two-sided-rays.md). Its only use of the
nondeep-return theorem was to exclude a reverse comparison giving

```text
f g=q^a,  a in {1,2},  q^2 f≠0,                   (2a)
```

with f whole and L-only. Here q^(a+1)≠0 implies gq≠0.
Primitivity makes the reverse whole Hom q-cyclic, so g=lq^k for
its whole generator l and fl=q^m with 1<=m<=2. In particular
f(lf)=q^m f≠0. If l were generated at its outside endpoint y,
its nonzero right q-action and primitivity would force c_y=chi and
make l two-sided. The nonzero local ray lf would then be q_y^m,
whose action on f survives. This contradicts f being L-only.
Thus l,f are both generated only at the common middle object b.
The [sharper star vanishing](2026-09-08-055523-nondeep-return-chains-and-a-three-object-detector.md), Section 2, applied to l,f with lq,qf,q^2 nonzero,
gives lf=0, a contradiction.

This replaces the entire reverse-comparison argument. The other full
six-point comparisons and its explicit infinite tree-module family are
unchanged. The bound therefore uses endpoint chains, primitivity, the
sharper star, and that six-point tree, without the nondeep-return theorem.
Its dual and the consequence that all one-sided shiftable rays at N>=4
are whole have the same independent proof.

Use the [primitive-return theorem](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md), Sections 3–5. For each c≠b in S,
choose its whole internal generators

```text
u:b→c,  v:c→b,  uv=q_b,  vu=q_c.                   (2)
```

They are two-sided, their Hom lengths are at least three, S_c=S, and
N_c is in {3,4,5}. In particular

```text
q_b^2 u≠0.                                         (3)
```

Suppose N_c=5. Associativity gives

```text
(ve)(lu)=q_c^3,       q_c(ve)(lu)=q_c^4≠0.           (4)
```

The factors ve and lu have surviving actions at c. Their other
chi-actions vanish by those of e and l, so they are respectively
L-only and R-only. The one-sided Hom length bound at a primitive root
of length at least four makes these shiftable rays whole. Thus (4)
is an external nondeep return at c through x outside S_c. The
nondeep-return theorem would give N_c=4, a contradiction. This proves
N_c in {3,4}.

## 3. Return partners have no length-three column or row

First retain a specified return partner x in (1). Suppose some whole
L-only generator f_c:c→x satisfies q_c^2 f_c≠0. The case c=b
is excluded by the one-sided length bound, so use (2). Then

```text
v(u q_c f_c)=q_c^2 f_c≠0.
```

Hence u f_c is chi-shiftable and L-only at b. The N_b=4 bound
makes it whole, and it must therefore be the fixed whole generator e:

```text
u f_c=e.                                           (5)
```

Now u(f_c l u)=q_b^2 u=u q_c^2. This is nonzero by (3), so
homogeneous ray cancellation gives f_c l u=q_c^2. On the other hand,
l u f_c=l e=0. Associativity yields the contradiction

```text
q_c^2 f_c=(f_c l u)f_c=f_c(lu f_c)=0.              (6)
```

For every return partner x, its local generator is absent or has
character 3chi and square zero by the return theorem. Since its local
ring has length at most two, a column of dimension at least three
must be generated at c. Thus every surviving chi-action
on A0(c,x) is L-only. Primitivity makes that whole Hom cyclic under
q_c, so length at least three would give exactly the excluded f_c.
This proves the length bound for all these columns. The opposite argument
proves it for every return-partner row.

No decomposition theorem for cyclic modules is needed here; (2), the
whole-generator bound at b, and associativity suffice.

## 4. Every one-sided Hom controlled in S has length at most two

Let f_c:c→y be any whole L-only generator with q_c^2 f_c≠0.
Its target lies outside S_c=S. The one-sided length bound and Section 2
force N_c=3, while the same calculation as in Section 3 makes

```text
f_b=u f_c
```

chi-shiftable, L-only, and whole at b. Fix e,l from (1).
The [external Hom chain](2026-09-08-074847-external-hom-chains-and-local-two-sided-obstructions.md), Section 2, compares e and f_b at b.

If f_b h=e, then f_b(hl)=q_b^2. The reverse factor hl is whole.
Indeed its right q_b-action survives; write it as L q_b^j for its
whole generator L. Nonzero homogeneous cancellation gives
f_b L=q_b^(2-j). The exponent is positive, since maps through the
distinct object y cannot multiply to an identity. If j=1, [primitive
factorization](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md), Section 7, of q_b would place y in S_b, contrary to L-onlyness.
Thus j=0. It follows that y is itself an external nondeep-return
partner of b, and Section 3 contradicts q_c^2 f_c≠0.

If e h=f_b, then

```text
(ve)h=q_c f_c,      q_c(ve)h=q_c^2 f_c≠0.           (7)
```

Thus ve is chi-shiftable and L-only. Section 3 makes it whole:
its whole Hom, being a return-partner column, has length at most two.
But (7) is then a whole-to-proper product between L rays at a
root of local length three. The [depth-preservation theorem](2026-09-08-074847-external-hom-chains-and-local-two-sided-obstructions.md), Section 4, excludes it.

These orders exhaust the external chain comparison, including identity
comparison maps. We have excluded all length-three L-only Homs at c;
the longer lengths were already excluded. Passing to the opposite category
gives the R-only incoming assertion.

## 5. Two-sided external Homs and square annihilation

Suppose f:c→y is whole and two-sided, y outside S, and q_c^2 f≠0.
For c=b this contradicts [the external two-sided exclusion](2026-09-08-080150-nondeep-return-bases-have-no-external-two-sided-homs.md), Sections 1–3, directly.
Otherwise (2) gives

```text
v(u q_c f)=q_c^2 f≠0.
```

Consequently u f is a chi-shiftable two-sided ray from b to y,
contrary to that same exclusion. There is no need for u f to be
whole: the exclusion covers proper two-sided successors too. The incoming
argument is dual.

Together with Section 4, this bounds every external Hom on which the
action at its S endpoint survives. Such a Hom is cyclic under that
endpoint: if its other endpoint generates it instead, the surviving
homogeneous S action has exponent one by primitivity, making it two-sided.
It therefore has dimension exactly two. If the S action is zero,
its square is of course zero as well. This proves the asserted square
annihilation on both entire cross bimodules.

The element q_S is central in the cyclic corner. Its square commutes
with the rest of A0 because both exterior actions just proved vanish.
Section 2 gives q_S^4=0. Consequently

```text
J=A0 q_S^2=q_S^2 A0
```

is a square-zero ideal, supported on S and spanned by the surviving
internal path multiples of q_S^2. This is a statement about the fixed
companion; no lifting of J to an arbitrary filtered form is asserted.

## 6. An integral parameter satisfying every direct two-sided equation

The cyclic corner has the monomial path presentation of the primitive-return
theorem. Let alpha be its ordinary cyclic arrow leaving b, and let
nu(p) count its occurrences in an internal path p. This includes the
singleton case S={b}, where alpha=q_b. Define coefficients on B rays by

```text
d_p=nu(p) if both endpoints of p lie in S;
d_p=0 otherwise.                                   (8)
```

Use the direct B rows from [the labelled-graph presentation](2026-09-08-070622-two-sided-coefficients-and-labelled-graph-lifting.md), Section 5. We check every nonzero direct B product rs=t. If r,s,t all belong
to S, their nonzero cyclic words concatenate, and nu(t)=nu(r)+nu(s).

Suppose an internal factor p is followed by an external B factor h,
with chi-shiftable output. If p crossed alpha, write p=p_1 alpha p_2.
Sliding the source chi-action through the internal prefix shows that
alpha p_2 h is a chi-shiftable external B ray starting at b: its
left action survives because that of p h does, and its right action
survives for the same reason. This contradicts the exclusion at b.
Thus nu(p)=0. The coefficients of h and p h are zero, so the
direct equation holds. For an external B factor followed by an internal
path crossing alpha, the analogous prefix ending at b would be a
chi-shiftable external B ray ending there. This proves the dual case.

It remains to exclude two external B factors with internal chi-shiftable
output. Write them as r:c→y, s:y→d, with c,d in S and y outside S.
If c=d, the product already gives a nonzero reverse product for the
whole bitransit Hom underlying r. The primitive bitransit-return theorem
would put y in S_c=S, a contradiction.
If c≠d, let f:c→d be the whole internal generator and g:d→c its
complement, so fg=q_c. Write t=q_c^i f. Its shiftability gives
q_c^(i+1)f≠0 and hence q_c^(i+1)≠0. Therefore

```text
r(sg)=t g=q_c^(i+1)≠0.                             (9)
```

Again this is a nonzero reverse product for the whole bitransit Hom
underlying r, forcing y into S. Proper endpoint powers in r do not
change this conclusion: strip them first to obtain a nonzero reverse
product for its whole generator. These are all ways in which a direct
B row could have a nonzero coefficient from (8).

Thus (8) is an integral solution of all direct B equations. It defines
a homomorphism E_B/(direct B rows)→Z sending [q_b] to one, since the
internal cycle q_b crosses alpha once. The map n↦n[q_b] is a section;
in particular [q_b] generates a split free summand of this direct group.

This is not a claim about the quotient by one-sided graph cycle labels.
Those additional equations can still constrain (8) and its interaction
with other two-sided coefficients. No integral derivation of the full
algebra has been asserted.

## 7. Proof dependencies and remaining task

The new arguments use primitive bitransit returns and their cyclic path
bases, the nondeep-return theorem, the one-sided length bound, the external
Hom chain and depth preservation, and the exclusion of external two-sided
Homs at b. Their finite-type diagrams are the ones already recorded
in those proofs. No new diagram family, source, computation, old contour
catalogue, standardness theorem, or multiplicative-basis theorem enters.

The main new consequence is that a nondeep return controls its entire
cyclic corner: all its local lengths are three or four, and squared
internal cycles annihilate both external bimodules. Its distinguished
internal cycle coefficient also extends through the whole direct B
presentation while vanishing on external B rays. Extending through the
one-sided graph equations, or finding a detecting return corner at every
residual character, is still required for the full characteristic-two goal.

## 8. Audit and canonical implications

The bounded independent audit checked the local-length-five exclusion,
all nonzero cancellations, the return-partner column argument, both external
chain orders, the precise inside-endpoint scope of the length bound,
the central square-zero ideal, and every direct B product case. It
confirmed the singleton cyclic corner and retained the distinction between
direct B equations and the full one-sided graph constraints. The exact-text
review requested the explicit nonvanishing in (3) and the local-length-two
justification for return-partner columns; both are included.

The auditor also supplied and checked the shorter reverse-comparison
argument in Section 2. This makes the universal one-sided bound independent
of the nondeep-return theorem, and places it with the external-Hom geometry
in claim 40. The rest of that bound's existing six-point proof is retained.
Claim 38 gains the cyclic-corner bounds, central ideal, and split direction
in the direct two-sided presentation. Claim 41 keeps its two closed
coverage cases and cites the universal bound through claim 40.
The promotion check confirmed these scopes and the resulting prerequisite
placement, and added the specific primitive-factorization locator in Section 4.

This is a bounded proof and dependency audit of the new statements,
not a fresh audit of the whole characteristic-two construction. General
one-sided graph compatibility and universal detecting-corner occurrence remain
open. No computation, data output, new literature source, or manuscript
change accompanies this checkpoint.
