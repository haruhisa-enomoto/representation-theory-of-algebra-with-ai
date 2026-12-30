# The singleton peak tail and the Gorenstein boundary

Date: 2026-07-26T15:55:17+09:00
Agent: codex, with independent development by internal agents
`period3_decomposable_class` and `singleton_gorenstein_test`
Status: proved/agent

## Exact two-sided peak tail

Use the singleton `d=1` setting of Claims 186, 194, 201, and 202.  Write

```text
L=S_l,       R=S_r,
m=-det C(A)[hat l]>=2,
n=-det C(A)[hat r]>=2.
```

The left periodicity and its opposite give exact row and column periods:

```text
Ext_B^(q+3)(R,-)=Ext_B^q(R,-),
Ext_B^(q+3)(-,L)=Ext_B^q(-,L).                    (1)
```

Let

```text
0 -> L -> M --p--> R -> 0
```

represent the return-arrow class `x`, and let `y in Ext_B^2(L,R)` be
the selected relation.  The period class is

```text
zeta=y[1] composed with x in Ext_B^3(R,R).
```

Claim 202 gives

```text
Omega_B^4(M)=R^(m-1).                              (2)
```

Apply `RHom_B(-,R)` to the short exact sequence.  For `q>=4`,

```text
Ext_B^q(M,R)
 =(m-1)Ext_B^(q-4)(R,R).                          (3)
```

Every pullback

```text
p^*:Ext_B^q(R,R)->Ext_B^q(M,R)
```

vanishes.  In residues one and two this follows from the zero source or
target.  In residue zero, `Ext_B^(3u)(R,R)` is spanned by `zeta^u`, and

```text
zeta^u composed with p=0
```

because `zeta` factors through `x` and `x composed with p=0` in the
defining triangle.  The long exact sequence therefore has no hidden
rank.

For every `q>=4`, with rows and columns ordered `(L,R)`, the complete
peak Ext block is

```text
q=0 mod 3: [[1, (m-1)(n-1)],
            [0,              1]],

q=1 mod 3: [[0, m+n-2],
            [1,       0]],

q=2 mod 3: [[m-1,   1],
            [0,   n-1]].                           (4)
```

The corresponding right-left Tor matrix is the transpose.  In particular,

```text
dim Ext_B^4(L,R)=m+n-2,
dim Ext_B^5(L,R)=1,
dim Ext_B^6(L,R)=(m-1)(n-1).                       (5)
```

The opposite calculation returns exactly the transpose of (4), so there
is no parity, divisibility, or additional inequality constraint on
`m,n`.  The cross tail does not extend backwards to degree zero.

## Two-sided periodicity does not imply total acyclicity

The periodic projective resolution of `R` is totally acyclic exactly
when all three cohomologies of its dual period vanish:

```text
Ext_B^1(R,B)=Ext_B^2(R,B)=Ext_B^3(R,B)=0.          (6)
```

The opposite periodic resolution of the right simple at `l` is a
different complex: it uses column Betti data, while the dual of the
left resolution uses row data.  Peak periodicity does not identify them.

This failure occurs in an any-field finite-global-dimension top-socle
example on the positive Cartan side.  Let

```text
Q: 1 -a-> 2 -b-> 3 -c-> 1,       d:1->3,
A=kQ/(bc,cd),
T=k(dcab)=J(A)^4,
B=A/T.
```

Composing paths from left to right, the path bases are

```text
A: e1,e2,e3,a,b,c,d,ab,ca,dc,cab,dca,dcab,
B: e1,e2,e3,a,b,c,d,ab,ca,dc,cab,dca.
```

They give

```text
gldim(A)=3,       det C(A)=1,       det C(B)=2.
```

The left `S_1` and right `S_3` over `B` are both three-periodic.
Dualizing the displayed period for `S_1` gives directly

```text
Ext_B^1(S_1,B)=0,
Ext_B^2(S_1,B)=0,
Ext_B^3(S_1,B)=k^2.                                (7)
```

Thus the periodic simple is not Gorenstein-projective.  This example
does not have negative Cartan sign, but it proves that a
Gorenstein/Iwanaga--Gorenstein conclusion would require a genuinely new
negative-sign input; two-sided periodicity and top-socle repair alone are
insufficient.

## Canonical implications

- The singleton peak-to-peak Betti tail is completely known from degree
  four onward.
- That tail is arithmetically consistent for every `m,n>=2`; it does not
  close the branch.
- The tempting total-acyclicity and Serre-duality route is closed absent
  a theorem using the negative complementary minor.
