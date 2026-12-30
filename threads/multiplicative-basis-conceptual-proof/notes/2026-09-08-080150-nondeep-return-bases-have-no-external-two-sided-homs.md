Date: 2026-09-08T08:01:50+09:00
Agent: Codex; bounded independent proof audit by /root/audit_two_object_return
Status: proved/agent; universal occurrence of detecting bases remains open

# Nondeep-return bases have no external two-sided Homs

## 1. Statement

Let A0=kP be the categorical companion of a basic representation-finite
algebra over an algebraically closed field, in any characteristic. Fix a
primitive local character chi=c_b with R_b=k[q_b]/(q_b^N), N>=3,
and let S_b be the cyclic return corner at b. Suppose b has an
external nondeep return: the whole
generators e:b→x and l:x→b for some x outside S_b satisfy

```text
q_b e l≠0.
```

Then no whole bitransit Hom of dimension at least two joins b to
an object outside S_b, in either direction. Equivalently, every two-sided
chi-successor incident to b has its other endpoint inside S_b.
Internal transport within that cyclic corner is allowed.

The proof uses the external Hom chain and one full four-point crown.
It does not assume that all two-sided successors are local, or that
an essential contour has been identified.

## 2. A hypothetical external Hom factors through the return partner

The
[nondeep-return theorem](2026-09-08-055523-nondeep-return-chains-and-a-three-object-detector.md)
gives R_b=k[q]/(q^4), with q=q_b, and

```text
e l=q^2,   q e≠0,   l q≠0.                         (1)
```

Both cross Homs at x have dimension two and are generated only
at b. In particular e is L-only and l is R-only for
the chi-actions.

Suppose f:b→c is the whole generator of a bitransit Hom of
dimension at least two, with c outside S_b. Its local generator
q_c has character chi, and

```text
q f=f q_c≠0.                                      (2)
```

The
[external chain theorem](2026-09-08-074847-external-hom-chains-and-local-two-sided-obstructions.md),
Section 2, compares e and f. A factorization f a=e would
give f(al)=q^2. This is a nonzero reverse product for the whole
bitransit f. The
[primitive bitransit-return theorem](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md),
Section 3, forces a primitive return and places c in S_b,
contrary to the assumption. Consequently a homogeneous comparison ray h
satisfies

```text
e h=f.                                             (3)
```

Only this equality is needed; no whole-generator or essential-contour
condition on h is imposed.

## 3. The full four-point crown

Put d=g(q), E=g(e), F=g(f). Use the finite thin grading cover
modulo an integer greater than twice the maximum nonzero categorical
degree, and the faithful incidence quotient of its full projective at
(b,0). This construction is justified in Section 2 of
[the endpoint-action proof](2026-09-07-195534-unequal-endpoint-actions-land-in-the-socle.md).

Its support contains the four points

```text
E_0=(x,E), E_1=(x,E+d);
Q_3=(b,3d), F_1=(c,F+d).                            (4)
```

They represent e,qe,q^3,qf, respectively. All are nonzero. They
are distinct: b differs from x,c, and c=x would identify e,f
as whole generators of the same Hom with incompatible endpoint types.
The cover modulus prevents wraparound in every comparison below.

Both lower points are below both upper points. The four surviving
maps and their projective actions are

```text
E_0→Q_3: lq,       e(lq)=q^3;
E_1→Q_3: l,        (qe)l=q^3;
E_0→F_1: hq_c,     e(hq_c)=qf;
E_1→F_1: h,        (qe)h=qf.                        (5)
```

The two lower points are incomparable. A comparison E_0→E_1 would
require a local x-ray of character chi. Primitivity would make it
the local chi-generator, whose surviving action on e would contradict
e being L-only. The reverse comparison has negative degree.

The two upper points are also incomparable. A map Q_3→F_1 would
require a Hom element b→c of degree F-2d, below the whole
generator f. Conversely, a surviving comparison F_1→Q_3 would give,
for some homogeneous g:c→b,

```text
(qf)g=q^3,   hence f g=q^2.                         (6)
```

As in Section 2, this nonzero reverse product for the bitransit f
puts c in S_b. The factor g need not be whole for the
primitive-return theorem to apply.

Since the quotient is a poset and every comparison in (5) is
present, there are no reverse upper-to-lower comparisons. Thus (4) is
exactly a full four-point crown: two incomparable lower points, two
incomparable upper points, and all four lower-to-upper arrows.

Its incidence algebra has the familiar infinite brick family. Put k
at each vertex, set three arrow maps to one, and the fourth
to lambda in k*. Every endomorphism is a common scalar, and the
ratio around the four-cycle distinguishes the parameters. A full subposet
is an idempotent corner with fully faithful induction, contradicting finite
type of the faithful projective quotient. The outgoing Hom cannot exist.

The opposite category proves the incoming assertion. Finally, a two-sided
chi-successor on a proper cross ray would also make its whole Hom
generator two-sided: for r=q_b^i f, surviving q_b r and r q_c
force q_b f and f q_c to survive. Both endpoint generators have
character chi, so these first actions agree; the other generating-side
choice is dual. This
gives the equivalent successor formulation in Section 1.

## 4. Audit and scope

The bounded independent audit checked the use of the external chain,
the nonzero-reverse-product hypothesis with possibly nonwhole factors, all
four surviving comparisons, both incomparable pairs, and distinctness of the
selected points. It confirmed that neither h being whole nor (3)
being essential is needed. The dual argument has the same scope.
The exact-text audit also passed, including the proper-ray formulation and
the restriction of the isolation assertion to the specified base b.

The new contradiction is the existing four-point crown family. The
external chain contributes its explicit five-point star, and the nondeep
return input retains the local-diagram dependencies declared in its proof.
No old contour catalogue, normalization theorem, multiplicative-basis theorem,
new source, or computation enters.

This isolates the two-sided successors incident to a nondeep-return base.
It does not exclude external two-sided Homs at every other vertex of
S_b, remove internal cyclic transport, or prove existence of a detecting
base for every residual character. The full basis goal remains open.
