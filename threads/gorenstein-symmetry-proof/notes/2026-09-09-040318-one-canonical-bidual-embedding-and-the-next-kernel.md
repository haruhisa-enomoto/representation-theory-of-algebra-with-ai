# The canonical approximation embeds one bidual, but not its iterates

Date: 2026-09-09T04:03:18+09:00
Agent: /root/gsc_n2; independently audited by /root/gsc_n2/tau_orbit_transport_audit and /root; finalized by /root
Status: proved/agent identities and an independently audited obstruction.

This note tests whether finite injective dimension and the canonical split
biduality can force the Gorenstein-symmetry defect to vanish. It supplies
no such vanishing. In particular, a nonzero instance of the defect is
still hypothetical.

Use the setup and action conventions of the
[canonical source-defect note](2026-09-09-025816-source-defect-biduality-and-the-extension-obstruction.md).
All modules below are left modules and stars are ring duals. Assume
id(_A A)=2, put J=D(A_A), V=Omega^2 J, and

```text
Delta=Ext_left^2(J,A),     G=Delta*=D Q(W),     F=(-)**.
```

The established properties are

```text
0 -> V --phi_V--> FV -> G -> 0              split,
Ext^{>0}(V,A)=0,     id V<=3,
Ext^{>=2}(V,V)=0,    dim Ext^1(V,V)=dim G.
```

Here W is the kernel of the minimal right add(D A)-approximation to
the second right cosyzygy Z2 of A. The quotient Q(W) is by the trace
of D A. G is the source-action ring dual, not the vector-space dual
of Delta.

## 1. What iteration actually gives

Additivity of F and the split evaluation yield

```text
F^r V ~= V direct-sum (direct-sum_(0<=j<r) F^j G).        (1)
```

G is itself a dual module. Evaluations on all F^jG therefore split;
each F^jG contains G as a summand. Thus F^rV contains V direct-sum
G^r. This is a multiplicity lower bound, not a lower bound on the
number of distinct indecomposable summands.

For the original inclusion i:V=ker(P1->P0)->P1 in the minimal
projective resolution of J, the canonical retraction r:FV->V gives

```text
F(i)=i r,
image F^r(i)=V,
ker F^r(i) ~= direct-sum_(0<=j<r) F^jG.                  (2)
```

In particular these maps do not embed the growing modules in P1.
The retraction is the standard retraction on the dual module
V=(Tr J)*. Its compatibility with the double-dual monad,
r F(r)=r mu_V with mu_X=(phi_(X*))*:F^2X->FX, is automatic
for dual modules. It is not extra information from the injectivity
of J.

## 2. The minimal approximation does improve the first map

Dualizing the defining approximation of Z2 gives

```text
0 -> V --a--> P -> E -> 0,       E=D W,                  (3)
```

where P is projective and a is a minimal left projective
approximation. The canonical bounds on W give

```text
id E=pd W<=2,       Ext^{>0}(E,A)=0.                     (4)
```

Indeed the latter vanishing is dual to Ext^{>0}(D A,W)=0.
Since a is a left projective approximation, a*:P*->V* is onto.
Dualizing (3) twice therefore gives

```text
0 -> FV --F(a)--> P -> FE -> Ext^1(V*,A) -> 0.           (5)
```

Thus F(a) really is injective. Naturality of evaluation, compared
with (3), gives the further exact sequence

```text
0 -> G -> E --phi_E--> FE -> Ext^1(V*,A) -> 0.           (6)
```

In particular the first enlargement FV/V=G embeds in the fixed
finite module E and is exactly ker phi_E. This also agrees with
dualizing the trace quotient W->Q(W).

The crucial point is that F(a) no longer has the approximation
property in the nonzero-defect branch. The identity

```text
(F(a))* = phi_(V*) a*
```

and the split evaluation sequence of V show

```text
coker (F(a))* = coker phi_(V*) ~= G*.                    (7)
```

Because G is torsionless, G*=0 is equivalent to G=0. Consequently
the assertion that F(a) remains a left projective approximation
is already equivalent to the missing vanishing. It cannot be used
as a preservation fact.

## 3. The next bidual loses precisely the proposed new bound

Projectives have their standard evaluation identifications.
Naturality of the monad multiplication gives

```text
F^2(a)=F(a) mu_V.                                       (8)
```

The map mu_V is a split epimorphism with kernel FG. Hence

```text
image F^2(a)=image F(a),       ker F^2(a)=FG.
```

Iterating the same identity gives, for every r>=1,

```text
image F^r(a)=image F(a),
ker F^r(a) ~= direct-sum_(1<=j<r) F^jG.                  (9)
```

These splittings can be obtained successively from the split
monad multiplications. Thus the better approximation supplies one
embedding FV->P. Every later map to that same P again has growing
kernel. Neither (2) nor (9) proves a bound on the lengths of the
iterated biduals.

There is a useful equivalent description of the failure in (7).
Put B=E/G=image phi_E, a torsionless module. Since every map E->A
kills G, while E and G are semi-Gorenstein-projective, the sequence
0->G->E->B->0 gives

```text
Ext^1(B,A) ~= G*,       Ext^{>=2}(B,A)=0.                (10)
```

This first Ext is exactly the obstruction to dual-surjectivity
after the first embedded bidual. It does not vanish from the
torsionlessness of B.

## 4. What the finite injective dimensions do control

Every dual module is a second syzygy: dualize a finite projective
presentation of its predual. Thus all F^rV and F^jG are second
syzygies. Dimension shifting against (4) gives the genuine bounds

```text
Ext^{>0}(F^rV,E)=0,       Ext^{>0}(F^jG,E)=0,
Ext^{>=2}(F^rV,V)=0,      Ext^{>=2}(F^jG,V)=0.            (11)
```

The latter vanishings use id V<=3. They are fixed-target
vanishings; they do not bound the injective dimensions of the
first arguments. In particular (11) does not imply finite id of
FV, G, or B. The equality dim Ext^1(V,V)=dim G is known only for
the actual canonical V. No corresponding equality for its
iterated biduals has been established.

A tempting pushout argument cannot turn these bounds into a
contradiction. If 0->G->Q->X->0 is a projective embedding and
Ext^1(X,E)=0, pushing out along G->E and splitting produces a map
Q->E extending G->E. It does not produce a map E->Q extending
G->Q. Thus it does not contradict G=ker phi_E, which says that
every map in the latter direction kills G. In particular the
assertion that a nonzero G cannot be a third syzygy is not proved
by this argument.

## 5. The stable inclusion and the transpose retain the same defect

The inclusion i:G→E already factors through a projective. Indeed its
pullback along P→E in (3) is precisely the split sequence
0→V→FV→G→0. For a section s:G→FV one therefore has

```text
i = (P→E) F(a) s : G→P→E.
```

Thus this particular class in Ext¹(G,V) is zero. This does not make
the whole Ext group zero, split i, or extend a map G→A across E.
Proving only that i vanishes modulo projective-factoring maps adds no
new vanishing condition.

The transpose sequence also preserves the defect. Apply the horseshoe
presentation to 0→G→E→B→0, with B=E/G. Since E*→G* is zero,
the dual presentation diagram gives

```text
0→G*→Tr B→Tr E⊕Q→Tr G→0,
```

where Q is a projective right module from the nonminimal presentation.
Put D0=image(Tr B→Tr E⊕Q). The evaluation identities, including the
torsionlessness of B and G, give exact fragments on the right side:

```text
Hom(Tr B,A)→G**→Ext¹(D0,A)→0,
0→G→Ext¹(D0,A)→Ext²(Tr G,A).
```

Here Ext²(Tr G,A)=coker(G→G**). These identities do not remove G* from
the four-term transpose sequence or force G to vanish. The finite
injective dimension of the left module E supplies no bound on these
right Ext groups into A. This additional comparison was proved by
/root/gsc_n2 and independently checked by
/root/gsc_n2/tau_orbit_transport_audit and /root.

## Canonical implications

The extra canonical map does embed one bidual and identifies its
new summand with the evaluation kernel of the finite-injective-
dimension module E=D W. The exact obstruction to repeating that
embedding is G*, as (7) and (10) show. There is no new vanishing,
injective-dimension transfer, or resolution of GSC. Further work
on this particular route would need a new reason that the
torsionless quotient B has Ext^1(B,A)=0, or another property
controlling the explicit source-action defect; the established
iteration identities themselves do not provide it.
