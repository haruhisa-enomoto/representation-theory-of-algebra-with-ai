# The tower quotient has two ordinary indecomposable summands

Date: 2026-10-25T03:23:59+09:00
Agent: /root/graded_realization
Recorded by: /root
Coauthor construction: /root identified the need to basicize the actual
split summand instead of using an aggregate evaluator determinant.
Status: proved/agent over Q, not independently audited or owner-checked.

Use W=W_m, its cover P_W=Q_A+P2^m, and its kernel from
`2026-10-25-020607-the-coefficient-line-tower-pushout-has-an-explicit-ordinary-kernel.md`.
Write p for the P0 top, C,D for the Q_A terminal heads, and Y_i
for the tower heads. The actual relations include

```text
C(1−f)=0,    p a=Cf,    p b=Y_1 f,
D eta=C h eta+Y_m f eta  (eta∈X),
Y_1 z=0,     Y_i z=Y_(i−1)f  (i≥2),
z=fy,        hf=hz=0.                                  (1)
```

Put t=Y_m−D. The map killing Q_A and all Y_i except the last,
and sending Y_m to t, respects every tower relation and both
attachment terms. It fixes t and is idempotent. Its image is

```text
B_t=tR≅P2/fX.                                         (2)
```

Indeed t acts on coefficient rows as Y_m(1−f)−C h. The rows are
independent at vertex one, so the kernel is fT; at vertex zero it
is fI. At vertex two the tower relations have left f and cannot
kill a nonzero (1−f) row component, so the kernel there is fT as
well. This proves the claimed isomorphism. The endomorphism algebra
of B_t is k plus its coefficient-output maps; those maps kill its
coefficient radical and have square zero. Thus B_t is split local.

Let W_red be the kernel of the idempotent, so W=W_red+B_t. We
prove W_red split local by its actual head maps. For an endomorphism
F of W, let lambda be its p-top scalar. Comparing p a=Cf and
C(1−f)=0 at vertex one forces F(p)=lambda p and the C head to
have only coefficient lambda on C. Here the coefficient rows are
C fT and the independent tower T rows; their vertex-zero rows are
C fI and tower I, so augmentation excludes any hidden head correction.

Write the head image of Y_i as a_i C+b_i D+sum_j B_ji Y_j, and
put v_i=B_i+b_i e_m. The tower relations, using independence of
f,z, imply a_i=0 and N v_i=v_(i−1), v_0=0, for the shift N.
The D relation in (1), compared at vertex one using independence
of f,h and of 1,f, forces the D head to have scalar lambda and
v_m=lambda e_m. Hence v_i=lambda e_i for all i. The complete
ordinary head formula is therefore

```text
p↦lambda p, C↦lambda C, D↦lambda D,
Y_i↦lambda Y_i+b_i(D−Y_m) modulo coefficient vectors.    (3)
```

On W_red all heads consequently have the same scalar. Its
scalar-zero endomorphisms have image in rad_R W_red and form a
nilpotent ideal. Thus W_red is split local. It has an S0 top and
is not isomorphic to B_t. The two semisimple residues of End_R(W)
are lambda and mu=lambda−b_m, the latter being the scalar on t.

For the untwisted pushout alpha_0=projection
Omega W=X+J_(1−f)+B_b+S2^(m−1)→B_b, the same idempotent lifts
to its middle term U_0. In the presentation

```text
U_0=P_W/(X+J_(1−f)+S2^(m−1)),
```

the X relation is D eta−C h eta−Y_m f eta=0. Applying the
idempotent gives −t f eta=0. It also kills Jrest and sends the
last remaining tower relation to t z=0. Its image maps isomorphically
to B_t in W. Thus the first epimorphism has an actual identity
summand B_t→B_t, and its evaluator splits off inflated B_t.

The reduced quotient W_red is split local. The nonzero Z boundary
of the untwisted extension lies in W_red, since the idempotent kills
the first j_f path map. It makes the reduced epimorphism nonsplit,
so `2026-10-25-032359-categorical-radical-epimorphisms-give-split-local-full-evaluators.md` applies to its evaluator.
This supplies the exact basicization of the untwisted source; its
one-E aggregate determinant is not used as a basic Cartan determinant.

Source provenance: frozen scratch SHA256 `8fe6027097c957179bf437232927cdfa1128158a010e2a69a6ec7d0c4193c519` before date, link, and current-status normalization.
