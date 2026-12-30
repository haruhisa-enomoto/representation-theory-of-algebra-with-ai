# Activating the first cut target preserves a uniform homological return

Date: 2026-10-25T02:39:10+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Coauthor construction: `/root` proposed the arbitrary activation and
the restriction-rank bound. The original directed-head approximation
and the abstract restriction-rank criterion are supplied by
`/root/field_reductions`; the literal two-step cut-target prefix is the
constructing input of this agent. Status: `proved/agent` over Q; not
independently audited or owner-checked. No computation is used.

This note constructs and analyzes every activation of the specified
first T_w summand. It proves that the actual six-object Hom matrix is
unchanged and that every activated source still has infinite global
dimension at the prescribed negative-unit multiplicity.

## 1. The changed source

Retain the current repaired R, tower pushout W_m, and ordinary cover

```text
p:P_W=P0+P2^(m+2)->W_m.
```

Put `N=T_w` and keep the full cut second quotient

```text
pi:V=P0+T_z+P2 -> A_C=A/kz_2,       L=ker pi.
```

The supplied source maps give `L subset rad_R V`. They also prove:

- W_m has no ordinary projective direct summand;
- every map `W_m->T_w` has coefficient image;
- every map `T_z->T_w` has coefficient image;
- the cut vector satisfies `w!=0`, `fw=hw=0`.

These inputs are the tower construction in
`2026-10-25-020607-an-iterated-coefficient-line-extension-controls-the-quotient-hom-defect.md`, the orthogonal-target
construction in `2026-10-25-020607-two-distinct-cut-targets-have-the-required-path-map-and-projective-factorizations.md`, and the
full-cut construction in `2026-10-25-020607-the-full-cut-domain-removes-the-extra-socle-and-retains-the-negative-unit.md`.

Choose an arbitrary actual R-map `j:T_w->W_m`. Define

```text
U=P_W+T_w,
q_j=(p,j):U->W_m,       K_j=ker q_j,
M_j=Hom_k(A_C,K_j),       B_j=R semidirect M_j,
E_j=U(first)+V(second),
(u,v)theta=(theta pi(v),0).                               (1)
```

The map q_j is onto because p is onto. Full linear evaluation gives

```text
E_j M_j=K_j(first),
ann E_j=U(first)+L(second),
E_j/E_j M_j=W_m(first)+V(second).                         (2)
```

The first copy of T_w is still a direct summand of the annihilator.
It need not be contained in the evaluation image: its q_j image is
j(T_w), which is allowed to be nonzero.

Use the actual generator and Hom functor

```text
G_j=R+Z+S2+E_j,       H_j=Hom_Bj(G_j,-).
```

## 2. Scalar operators, localness, and unchanged Cartan matrix

Every endomorphism of E_j has the unique universal form

```text
F11=lambda id_U+alpha q_j,       alpha:W_m->U,
F12=b,                          b:V->U,
F21=gamma q_j,                  gamma:W_m->L,
F22=lambda id_V+delta,          delta:V->L.                 (3)
```

Every map W_m->U has radical image. For the P_W component this follows
from absence of projective summands in W_m: a nonzero projective-head
image would split such a summand. For the T_w component it is the
supplied coefficient-image statement. Thus the first diagonal
correction in (3) has radical image for every j. Both lower corrections
have radical image because `L subset rad V`. Only F12 can be nonzero
on ordinary tops. The square of the lambda-zero ideal raises the
ordinary radical filtration, so that ideal is nilpotent. End(E_j)
is split local, with scalar quotient k.

Every radical endomorphism in (3) lands in `ann E_j`: its first output
may be arbitrary in U, and its second output is in L. This is the
exact scalar-rigidity hypothesis needed below.

All Hom dimensions against the retained inflated objects are independent
of j. Incoming maps use the annihilator `U+L`, and outgoing maps use
the quotient `W_m+V`, both fixed in (2). The endomorphism dimension is

```text
1+h(W_m,U)+h(V,U)+h(W_m,L)+h(V,L),                         (4)
```

also independent of j. The old inflated-to-inflated maps are unchanged.
The action of M_j on E_j is nonzero, so E_j is distinct from all the
inflated summands. Consequently the entire actual basic six-object
Hom matrix equals the matrix at j=0 in
`2026-10-25-023143-retaining-the-terminal-simple-gives-an-exact-two-defect-determinant-formula.md`.

In particular at `m=d-4` its Cartan determinant is -1. The matrix
identity here includes basicness; it is not an inference from an
aggregate nonbasic list.

## 3. The directed-head cover remains full and minimal

Write `R1=rad P1`. The supplied construction
`2026-10-25-023143-the-loopless-negative-unit-tower-retains-an-actual-cut-target-return.md`
gives the following basis of directed-head maps into R1:

```text
ell_i: tower head i -> a'-c,       1<=i<=m,
d_i:   tower head i -> d,          1<=i<=m,
j_A:   W_m->A->R1,
ell_*: second T_z head -> a'-c,
d_*:   second T_z head -> d.                              (5)
```

For the changed source, compose the first `2m+1` maps with q_j on
first U, and keep the two second-T_z maps. These are B_j-maps because
they factor the inflated quotient in (2). Put `r=2m+3` and let

```text
Theta_j:E_j^r->R1                                        (6)
```

be their sum.

Fullness persists by actual maps. The factorization of the ordinary
cover `P0+P2^3->R1` uses only the P_W inclusion in first U. That
inclusion and its quotient p are unchanged. The remaining old
projective, Z and S2 source maps lift that cover. For the E_j source,
the quotient `W_m+V` is unchanged, so (5) still gives every directed
defect; the other maps factor the retained ordinary sources. Thus
(6) is full for G_j.

For minimality, retain the independent directed-head functionals on
the first W_m quotient and on the second T_z summand. Each kills
every map in (5) composed with a radical endomorphism (3). On the
first quotient, alpha has radical image in U, so q_j alpha has
radical image in W_m. The gamma block has image in `rad V`. On the
second T_z, every map to U is radical-valued: maps to old projectives
are radical-valued because T_z has no projective summand, and maps
to T_w are coefficient-valued by the orthogonal-cut input. Applying
q_j preserves the radical image. The delta block also lands in
`rad V`.

Thus all directed-head functionals vanish on these radical products,
while they are independent on the r maps (5). Since End(E_j) is local,
(6) is right minimal. It induces an actual projective cover of
H_j(R1).

## 4. The restriction rank on the active T_w summand

We compute the whole possible restriction space, not just restrictions
for a particular j. The cyclic source T_w is generated by its P2 head.
A possible image in R1 is

```text
a a' + b c + c0 d + t,       t in the coefficient T row.
```

The three directed heads have coefficient multipliers `1,f,h`. Its
product with the killed coefficient w is therefore `a w`, because
`fw=hw=0`; the coefficient term kills w by square-zero multiplication.
Since w is nonzero, descent forces a=0. The c and d head coefficients
and all d coefficient outputs are arbitrary. Hence

```text
dim Hom_R(T_w,R1)=d+2.                                    (7)
```

Let rho_j be the dimension of the span of the restrictions of the r
maps (6) to the first T_w summand. It follows immediately that

```text
rho_j<=d+2,
r-rho_j>=2m+1-d.                                         (8)
```

The restriction-rank theorem of
`2026-10-25-023544-annihilator-valued-operators-force-a-relative-kernel-summand.md`, Section 5,
now applies. Its hypotheses have been proved for the changed source:
localness and radical-image rigidity in Section 2, fullness and
minimality in Section 3, and the actual T_w direct summand of
`ann E_j` in (2). Detection of that nonzero summand is automatic
because the inflated regular R-module is retained. It gives

```text
H_j(T_w)^(r-rho_j) | Omega H_j(R1).                        (9)
```

Concretely the theorem changes coordinates only in the inflated
annihilator. Linear dependencies between the restricted maps split
off the copies in (9). It neither assumes that j is zero nor asserts
that this coordinate change extends to all of E_j^r.

## 5. The returning prefix also persists for the changed source

The literal cut-target prefix is

```text
0->H_j(R1)->H_j(P1)+H_j(S2)^2
  ->H_j(P2)+H_j(Z)->H_j(T_w)->0.                           (10)
```

Its maps and ordinary kernels are those constructed in
`2026-10-25-023143-the-distinct-cut-target-has-a-full-two-step-radical-prefix.md`. Their fullness is valid for
the new source, not inferred from a fixed ordinary sequence: all
E_j maps to T_w and to its carrier Z_d factor the unchanged inflated
quotient `W_m+V`. The proved old-projective factorizations for T_w
and terminal-S2 factorizations for Z_d therefore apply verbatim as
actual maps. The other retained sources are inflated and unchanged.
This proves H_j-exactness of (10).

If `2m+1>d`, (8)--(9) contain at least one nonzero copy of H_j(T_w).
The projective cover (6) then has nonzero kernel, so H_j(R1) is
nonprojective. If `pd H_j(T_w)=t` were finite, (10) would give
`pd H_j(R1)=t-2`, with t at least three. The summand (9) in the
kernel of its projective cover would imply

```text
t <= pd Omega H_j(R1)=t-3,
```

a contradiction. Thus H_j(T_w), H_j(R1), and the global dimension
of End_Bj(G_j) are infinite.

For the specified negative-unit multiplicity `m=d-4`, the guaranteed
number of returning copies is

```text
2m+1-d=d-7=318344 > 0.
```

Therefore every actual activation `j:T_w->W_m` preserves the same
basic negative-unit matrix and still gives infinite global dimension.
No assertion is made for multiplicities outside the stated positive
restriction-rank range without computing their actual restriction rank.

Source provenance: frozen scratch SHA256 `093f646b793323b891c4a7c799ec4b9fb388712bb521131188ed5a0a0e74962a` before date, link, and record normalization.
