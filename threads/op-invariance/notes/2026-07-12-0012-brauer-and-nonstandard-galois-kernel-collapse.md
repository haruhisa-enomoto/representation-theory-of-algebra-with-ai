Date: 2026-07-12 00:12 JST
Agent: codex
Type: proof

# Brauer-tree and nonstandard RFS twists: finite-order outer maps, but no disconnected residual form

## Outcome

This is a targeted continuation of the disconnected-outer Galois route in
`2026-07-11-1753-disconnected-outer-kernel-no-go.md`.  It treats two
representation-finite, nonmonomial, nonschurian loci with oriented cycles.

1. For **every basic Brauer tree algebra** over an algebraically closed field
   of positive characteristic, the kernel of

   ```text
   Aut(A) -> Sym(simple A)
   ```

   is connected.  This follows from Bogdanic's exact published computation

   ```text
   Out^K(A) = Aut(k[x]/(x^(m+1)))
            = L semidirect G_m,
   ```

   where `m` is the exceptional multiplicity.  Consequently a finite-field
   Galois cocycle for a split Brauer tree algebra which fixes every simple is
   a Lang coboundary.  Its fixed algebra is the split form.  Thus the entire
   Brauer-tree part of the residual non-diagram locus is empty; any nontrivial
   component must already permute simples.

2. Ivanov--Volkov's representation-finite selfinjective representative,
   derived equivalent to the nonstandard type `(D_(3n),1/3,1)` in
   characteristic two, has a particularly tempting order-two outer
   automorphism

   ```text
   sigma(beta)=beta+beta^2+beta^3
   ```

   which fixes every vertex and every cycle arrow.  Ivanov--Volkov prove that
   `sigma` is not even stably inner.  Nevertheless it lies in an explicit
   connected subgroup `G_a^2`.  For `K=GF(q^2)` over `k=GF(q)`, its
   semilinear twist `sigma F` is explicitly conjugate to ordinary Frobenius.
   Hence this genuine non-diagram `C2` first contact also descends to the
   split algebra.  For the selected smallest case `n=2`, an exact independent
   Fac/Sub computation gives 19 indecomposables, 182 closed subcategories per
   side, and full graded OP.

Both candidate forms collapse at the algebra-cocycle level, before Schur
indices or module-orbit weights enter.  The one closed-set computation below
only certifies the OP verdict for the smallest split algebra left after that
collapse.

## 1. Exact Brauer-tree source theorem

Let `A_Gamma` be a basic Brauer tree algebra of type `(m,n)`: the tree has
`n` edges and its unique possible exceptional vertex has multiplicity `m`.
Bogdanic works over an algebraically closed field of positive characteristic
and with left modules.  The side is immaterial here: fixing the isomorphism
classes of left simples, fixing the primitive-idempotent conjugacy classes,
and fixing the right-simple classes are equivalent predicates on an algebra
automorphism.

The exact source is D. Bogdanic, *Graded Brauer tree algebras*, J. Pure Appl.
Algebra 214 (2010), 1534--1552, DOI
`10.1016/j.jpaa.2009.11.013`.  Local arXiv v3 source:

```text
references/items/arxiv/0810.2409/source/GBTA-Revised.tex
```

Checkable locations are:

- field and module conventions: lines 93--102;
- definition of `Out^K` and the `m=1` clause: lines 1537--1553;
- the explicit normal form and parameter law: lines 1721--1777;
- the theorem
  `Out^K(A_Gamma) ~= Aut(k[x]/(x^(m+1))) ~= H_m`:
  lines 1782--1803;
- `H_m=L semidirect G_m`, with `L` unipotent: lines 1816--1829.

The displayed automorphism group consists of substitutions

```text
x |-> d_1 x+d_2 x^2+...+d_m x^m,       d_1 != 0.       (1.1)
```

As an algebraic variety it is literally

```text
G_m times A^(m-1),                                      (1.2)
```

so it is connected in every positive characteristic.  For `m=1` this is
just `G_m`, as the source states separately.

## 2. From the outer-group calculation to the full component theorem

Write

```text
H=ker(Aut(A_Gamma) -> Sym(simple A_Gamma)).             (2.1)
```

There is an exact sequence of algebraic groups

```text
1 -> Inn(A_Gamma) -> H -> Out^K(A_Gamma) -> 1.          (2.2)
```

The inner group is connected.  Indeed, `A^x` maps onto the connected group
`(A/rad A)^x`; its kernel `1+rad A` is connected unipotent, and the algebraic
image under conjugation is `Inn(A)`.

The quotient in (2.2) is connected by (1.1)--(1.2).  The component exact
sequence for (2.2) therefore gives that `H` is connected.  Conversely the
identity component of `Aut(A_Gamma)` cannot permute the finite set of simple
classes.  Hence

```text
ker(Aut(A_Gamma) -> Sym(simple A_Gamma))
   = Aut(A_Gamma)^0.                                   (2.3)
```

This is the precise residual-locus statement.  It is stronger than saying
that arrow scalings happen to be connected: **every** simple-fixing
automorphism, including higher-path substitutions in this nonmonomial,
nonschurian, cyclic algebra, lies in the identity component.

Since `A_Gamma` is representation-finite, the identity-component theorem of
`2026-07-11-1723-arrow-space-relation-mixing-no-go.md` also shows that every
element of (2.3) fixes every indecomposable module isomorphism class.  Thus it
cannot supply nontrivial orbit weights to the Galois descent engine.

## 3. Finite-field descent, with the Lang step made explicit

Let `k=GF(q)`, let `B_0` be a split basic Brauer tree algebra over `k`, and
let `K=GF(q^d)`.  Put `B=K tensor_k B_0`, and let `F` be the standard
`q`-Frobenius semilinear action.  A form is represented by a cocycle

```text
c in Z^1(Gal(K/k),Aut_K(B));
```

for a cyclic generator this means that `cF` is the semilinear generator and

```text
c F(c) ... F^(d-1)(c)=1.                               (3.1)
```

Assume that the induced action on the split simples is trivial.  Then
`c` belongs to the finite-field form `H_0` of the group (2.1).  Its base
change to an algebraic closure is connected by (2.3), so `H_0` is a
geometrically connected algebraic group over `k`.

Lang's theorem gives `h in H_0(kbar)` such that

```text
c=h^(-1)F(h).                                          (3.2)
```

There is no hidden field-of-definition gap.  Iterating (3.2) and using
(3.1) gives

```text
F^d(h)=h c F(c)...F^(d-1)(c)=h,
```

so `h` actually lies in `H_0(K)`.  Conjugation by `h` changes `cF` to `F`.
Therefore

```text
B^(cF) is isomorphic over k to B_0.                    (3.3)
```

More generally, the same argument applied to the connected twist of `H_0`
shows that two Brauer-tree forms with the same simple-permutation cocycle are
isomorphic.  No splitting of the full component sequence is needed for this
injectivity statement.

Equation (3.3) is an algebra-level descent proof.  It is stronger than an
orbit/Schur-index check: the supposedly new form is already split before one
passes to modules.  This does not settle OP for all diagram forms of Brauer
tree algebras; it closes only the genuinely non-diagram, simple-fixing
residual route.

## 4. A genuinely different C2 contact: the nonstandard RFS representative

Now let `k` have characteristic two.  Ivanov--Volkov use a selfinjective
representative `A_n=kQ/I`, `n>=2`, derived equivalent to the nonstandard RFS
type `(D_(3n),1/3,1)`.  It has vertices `0,...,n-1`, a loop `beta:0->0`, and
cycle arrows

```text
alpha_i:i->i+1,        alpha_(n-1):n-1->0.
```

In their right-to-left path convention put

```text
nu_i=alpha_(n-1)...alpha_i,
mu_i=alpha_(i-1)...alpha_0.
```

The relations are

```text
alpha_0 alpha_(n-1)+alpha_0 beta alpha_(n-1)=0,
beta^2=nu_0,
mu_i nu_i=0       (1<=i<=max(n-2,1)).                 (4.1)
```

The primary source is S. O. Ivanov and Y. V. Volkov, *Stable Calabi--Yau
dimension of self-injective algebras of finite type*, J. Algebra 413 (2014),
72--99, DOI `10.1016/j.jalgebra.2014.05.005`.  Local arXiv source:

```text
references/items/arxiv/1212.2619/source/ivanov-volkov.tex
```

Their classification scope is stated at lines 60--75.  The nonstandard
presentation is at lines 828--875.  In particular they define

```text
sigma(e_i)=e_i,
sigma(alpha_i)=alpha_i,
sigma(beta)=beta+beta^2+beta^3,                        (4.2)
```

and prove at lines 910--942 that `sigma` is not stably inner.  Since every
inner automorphism is stably inner, (4.2) is genuinely outer.  It fixes every
vertex and is the identity on `rad A/rad^2 A`, so it is not a quiver-diagram
action.

The same formulas define a split finite-field algebra `A_(n,k)`.  After
scalar extension to `kbar`, it is derived equivalent to the nonstandard
representation-finite selfinjective algebra.  A derived equivalence between
selfinjective algebras induces a stable equivalence, so only finitely many
nonprojective indecomposables occur; there are finitely many projectives as
well.  Representation-finiteness then descends over the perfect finite field:
all finitely many geometric indecomposables and their structure maps are
defined over one finite extension, and the finite-field orbit/Schur-index
argument gives only finitely many indecomposables downstairs.  Thus the
candidate is genuinely inside the campaign's finite-field rep-finite scope.

## 5. The order-two outer map lies in `G_a^2`

The relations themselves expose the connectedness missed by looking only at
the order of `sigma`.  Since `mu_1=alpha_0`, relation `mu_1 nu_1=0` and
`beta^2=nu_1 alpha_0` give

```text
beta^4=nu_1(alpha_0 nu_1)alpha_0=0,                    (5.1)
alpha_0 beta^j alpha_(n-1)=0       (j=2,3).            (5.2)
```

For arbitrary `u,v` define

```text
phi_(u,v)(beta)=beta+u beta^2+v beta^3,
phi_(u,v)(e_i)=e_i,
phi_(u,v)(alpha_i)=alpha_i.                            (5.3)
```

Equations (5.1)--(5.2) show directly that (5.3) preserves every relation in
(4.1).  In characteristic two,

```text
phi_(u,v)(beta^2)=beta^2,
phi_(u,v)(beta^3)=beta^3,
phi_(u,v) phi_(u',v')=phi_(u+u',v+v').                (5.4)
```

Thus the `phi_(u,v)` form a closed connected subgroup

```text
U isomorphic to G_a^2,                                 (5.5)
```

and Ivanov--Volkov's automorphism is

```text
sigma=phi_(1,1).                                       (5.6)
```

It has order two, but it is in the identity component.  This is the positive
characteristic torsion warning left open by the earlier component analysis:
an outer automorphism of order `p` can be a point of a connected unipotent
group, so finite order does not make a Galois form nontrivial.

## 6. Explicit quadratic coboundary

Take `k=GF(q)` with `q` a power of two and `K=GF(q^2)`.  Let `F` be
`q`-Frobenius.  Since (5.6) is defined over `k`,

```text
g=sigma F
```

has exact order two.  This is an actual non-diagram semilinear `C2` action on
the representation-finite scalar extension `K tensor_k A_(n,k)`.

Choose `w in K` with

```text
w^q+w=1;                                               (6.1)
```

such a `w` exists because `z |-> z^q+z` maps the two-dimensional `k`-space
`K` onto `k`.  Put `h=phi_(w,w)`.  Using the additive law (5.4),

```text
h (sigma F) h^(-1)
 =phi_(w,w) phi_(1,1) phi_(w^q,w^q) F
 =phi_(w+1+w^q,w+1+w^q) F
 =F.                                                    (6.2)
```

Therefore

```text
(K tensor_k A_(n,k))^(sigma F) isomorphic to A_(n,k).  (6.3)
```

This certifies the actual descent without any brick assumption.  The fixed
algebra is split and representation-finite.  It is important that this
`A_n` is not literally Asashiba's `Lambda(n)` presentation treated in
`2026-07-11-1642-nonstandard-rfsi-anti-involution.md`; derived equivalence
does not transport OP.

For that reason the smallest case `n=2` was checked independently.  Converting
Ivanov--Volkov's right-to-left products to the repository convention gives

```text
Q:  x:0->0,  a:0->1,  b:1->0,
I:  ba=0,  bxa=0,  x^2=ab.                            (6.4)
```

The exact complete direct-sum Fac and joint-kernel Sub calculation gives

```text
n_ind=19,
R_Q(A;q)=R_S(A;q)=R_Q(A^op;q),
profile=[1,2,4,7,10,12,15,16,17,17,
         17,15,13,11,9,6,4,3,2,1],
R_Q(A;1)=R_S(A;1)=182.                                (6.5)
```

Paired artifacts:

```text
experiments/op-invariance/nonstandard_iv_c2_twist_probe.py
data/op-invariance/nonstandard_iv_c2_twist_probe.json
results/op-invariance/nonstandard_iv_c2_twist_probe.md
```

Exact command:

```text
bash tools/uv-run python experiments/op-invariance/nonstandard_iv_c2_twist_probe.py
```

Thus the selected `n=2` descended first contact satisfies graded OP.  No
claim is made for all Ivanov--Volkov representatives `A_n`.

## 7. Campaign verdict

No counterexample was found, but the residual search space is materially
smaller.

- The whole Brauer-tree class has no disconnected simple-fixing automorphism
  component in positive characteristic; finite-field simple-fixing forms are
  split by Lang.
- The Ivanov--Volkov representatives of the nonstandard RFS family supply a
  genuine outer, non-diagram, order-two automorphism, but it lies in
  `G_a^2` and its quadratic twist is an explicit Artin--Schreier coboundary;
  the selected `n=2` split residue satisfies exact graded OP.
- Thus neither the standard cyclic symmetric locus nor this derived-equivalent
  nonstandard characteristic-two family supplies the required finite-field
  orbit action.  A future candidate must lie outside Brauer tree algebras and
  outside these nonstandard representatives, and its finite-order
  automorphism must survive in the **component group**, not merely as torsion
  inside a connected unipotent subgroup.

No OP/WOP theorem for all representation-finite algebras is claimed.

## Proposed ledger changes

None without owner instruction.  If accepted as progress, record:

1. `proved/literature`: Bogdanic's exact computation of the simple-fixing
   outer group of every Brauer tree algebra, with the source lines above;
2. `proved/agent`: the deductions (2.3) and the finite-field Lang no-go
   (3.3);
3. `proved/literature`: Ivanov--Volkov's nonstandard presentation and their
   proof that (4.2) is not stably inner;
4. `proved/agent`: the connected `G_a^2` embedding (5.3)--(5.6) and the
   explicit finite-field coboundary (6.2);
5. `verified-computationally`: the exact `n=2` Ivanov--Volkov representative
   over `GF(2)`, with 19 indecomposables, 182 closed sets per side, and profile
   (6.5).
