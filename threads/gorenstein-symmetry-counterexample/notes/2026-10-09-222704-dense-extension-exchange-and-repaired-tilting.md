# Dense extensions: exact exchange test and the remaining mutation algebra

Date: 2026-10-09T22:27:04+09:00
Agent: /root/adjoint_construction; /root (durable record)
This is a new approximation calculation using the cotilting strand's
existing module records. Their extension construction and the parent
strand's homological arguments were not independently audited.

Let S be symmetric, and let ξ be an exact sequence

```
0 -> V --i--> E --p--> U -> 0.
```

Put M=S⊕E and G=M⊕U. The current example is over F_5, with dimensions
S=16, U=V=9, E=18 and End_S(G) of dimension 167.

## 1. An ordinary equivalence cannot remove an indecomposable summand

If S,U,E are pairwise nonisomorphic indecomposables, End_S(G) has three
simple modules. A derived equivalence preserves the rank of K_0, hence it
cannot be derived equivalent to End_S(S⊕X) with X indecomposable and S the
same local algebra: that ring has two simple modules. This does not exclude
an endomorphism ring over a different self-injective source having more
than one simple module, or a target with three simple modules.

The natural three-simple exchange candidate is End_S(S⊕E⊕V).

## 2. Exact criterion for exchanging U and V

The sequence ξ is add(M)-split precisely when i is a left
add(M)-approximation and p is a right add(M)-approximation. Since S is
projective-injective, its approximation conditions are automatic. Thus the
two nontrivial tests are the surjectivity of

```
End(E) -> Hom(V,E),   a |-> a i,
End(E) -> Hom(E,U),   a |-> p a.
```

Their respective ranks are

```
dim End(E) - dim Hom(U,E),
dim End(E) - dim Hom(E,V).
```

These follow from left exactness of Hom(-,E) and Hom(E,-), respectively;
they do not depend on how matrices for i and p were chosen. Equivalently,
the connecting Yoneda maps

```
Hom(V,E) -> Ext¹(U,E),    f |-> f_*ξ,
Hom(E,U) -> Ext¹(E,V),    g |-> g^*ξ
```

must both vanish. Under these exact hypotheses the Hu–Xi theorem gives a
derived equivalence between End(M⊕V) and End(M⊕U).

Primary source: Wei Hu and Changchang Xi, *Almost D-split sequences and
derived equivalences*, arXiv:0810.4757v1, local source
`references/items/arxiv/0810.4757v1/source/arxiv-source.tex`, lines 135–148
(main theorem), and lines 416–426 (definition).
<https://arxiv.org/abs/0810.4757v1>.
The published title is *D-split sequences and derived equivalences*,
Advances in Mathematics 227 (2011), 292–318.

## 3. The inherited dense extension fails on both sides

The exact source-faithful QPA calculation in
`experiments/gorenstein-symmetry-counterexample/check_corner16_exchange.py` uses the existing U,V,E module
records, computes their Hom dimensions over F_5, and applies the preceding
rank formulas. Its output is `data/gorenstein-symmetry-counterexample/corner16_F5_exchange_discriminator.json`.

Rows are sources and columns are targets:

| Hom dimension | U | V | E |
| --- | ---: | ---: | ---: |
| U | 19 | 19 | 21 |
| V | 22 | 19 | 22 |
| E | 21 | 20 | 36 |

Consequently the left approximation map has rank 15 and cokernel dimension
7. The right approximation map has rank 16 and cokernel dimension 5. Thus
the inherited ξ is neither approximation, and its direct Hu–Xi exchange
does not exist.

There is also a direct homotopy-category interpretation. For
L=[E->U] in degrees 0,1, the proposed tilting object M⊕L has

```
dim Hom_{K^b(add G)}(E,L[1]) = 5.
```

For J=[V->E] in degrees -1,0, the reverse proposed tilting object M⊕J has

```
dim Hom_{K^b(add(M⊕V))}(J,E[1]) = 7.
```

Hence neither is even presilting. The two failures are actual nonzero Hom
groups, rather than the absence of a sufficient theorem.

The same table gives a quick duality boundary. No contravariant duality
can simultaneously send U to V and fix E: it would force Hom(V,E) to have
dimension dim Hom(E,U)=21, and Hom(E,V) to have dimension
dim Hom(U,E)=21. Their computed dimensions are 22 and 20.

## 4. What a one-sided approximation repair actually constructs

The following is a constructing-agent argument, not independently audited.

Choose an epimorphic right add(M)-approximation q:M0->U and put K=ker(q),
where M0 belongs to add(M). Such an approximation exists because S belongs
to add(M). Set Lq=[M0->U] in degrees 0,1 and T=M⊕Lq. Then T is a tilting
object in K^b(add G).

Indeed, all shifted Hom groups beyond shifts ±1 vanish by amplitude.
The positive cross term Hom(M,Lq[1]) vanishes by the approximation
property. So does Hom(Lq,Lq[1]), because every map M0->U factors through q.
The negative cross term Hom(Lq,M[-1]) vanishes because q is epic, and the
negative self term vanishes for the same reason. The remaining cross
terms have empty degree support. Finally the triangle
Lq->M0->U->Lq[1] shows that M and Lq generate K^b(add G).

Thus B=End_{K^b(add G)}(T) is derived equivalent to End_S(G). However, B
need not be End_S(M⊕K). Taking zeroth cohomology embeds B into that latter
endomorphism ring, with the following exact image:

* all maps M->K and M->M are present;
* a map K->M is present precisely when it extends to a map M0->M;
* an endomorphism of K is present precisely when it extends to an
  endomorphism of M0 (which then induces an endomorphism of U).

To verify faithfulness, a chain map on Lq inducing zero on K factors
through q in degree zero; the resulting factor is exactly a null homotopy.
The corresponding assertion for Lq->M follows by the same factorization.
Maps M->Lq are simply maps M->K.

In particular B is the full endomorphism ring End_S(M⊕K) exactly when
the inclusion K->M0 is a left add(M)-approximation. Its obstruction is

```
δ(q,M) = coker[Hom(M0,M) -> Hom(K,M)]
       = ker[Ext¹(U,M) -> Ext¹(M0,M)].
```

This is a concrete discriminator after any one-sided repair. An ordinary
derived equivalence to the full module endomorphism ring must not be
claimed merely from a right approximation. The missing morphisms are
specified by δ.

For the dense input, the five-dimensional cokernel in Section 3 allows
an explicit finite repair: choose five maps f_j:E->U complementing
`p End(E)` in Hom(E,U), and take

```
q=(p,f_1,...,f_5): E^6 -> U.
```

This is epic, is a right add(E)-approximation, and is also a right
add(S⊕E)-approximation since every map S->U lifts through p. Its kernel
has dimension 6·18−9=99. This construction requires only a linear
complement among the existing Hom maps. It gives a genuine tilting
complex, but does not supply δ(q,M)=0 or any finite regular injective
dimension for its endomorphism algebra. Minimalization can reduce its size
without changing this logical gap.

Furthermore, because q is a right add(M)-approximation, δ(q,M) is the
subspace of Ext¹(U,M) whose pullbacks along every map M->U vanish. Thus
the obstruction can be tested from a basis of Hom(M,U) and the induced
Ext¹ maps, without an arbitrary choice of a large approximation source.

## 5. Result for the campaign

The dense family has not been closed by an exchange theorem. Its current
member fails both direct exchange hypotheses by explicit dimensions 7
and 5. A one-sided repair gives a fully specified tilting complex and a
fully specified extra test δ; it does not create one finite regular
dimension by itself. If a subsequent valid derived equivalence reaches a
class already known to satisfy Gorenstein symmetry, it closes this member
on both sides rather than providing an asymmetric example.

Computation scope: source-faithful QPA Python binding 0.1.0 over F_5;
right modules with row-vector actions; QPA preflight passed. Invocation:

```
uv run python experiments/gorenstein-symmetry-counterexample/check_corner16_exchange.py
```

The general constructing argument remains proved/agent, without independent
audit. The finite Hom calculation and its exact scope are preserved in
[the manifest](../../../results/gorenstein-symmetry-counterexample/corner16-exchange.md).
