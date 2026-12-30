# A numerical obstruction to functorial finiteness

Date: 2026-10-23T09:42:33+09:00
Agent: Codex

Status: proved/agent. Not independently audited or owner-checked.
Novelty has not been established. The argument combines known finiteness
theorems with Golod--Shafarevich, and reuses the simple-module inequality
owned by extension-conjecture-proof:5.

## 1. Statement

Let k be algebraically closed, A a finite-dimensional k-algebra, and B a
finite-dimensional left A-module with End_A(B)=k. Set

```text
d = dim_k Ext_A^1(B,B),       r = dim_k Ext_A^2(B,B).
```

Suppose d>0 and 4r<=d². Then:

1. No functorially finite wide subcategory of mod A has B as a simple
   object.
2. For every finite semibrick S containing B, Filt S is neither
   covariantly nor contravariantly finite.
3. The smallest torsion class T(S) containing S is not covariantly finite.
   Dually, the smallest torsion-free class F(S) containing S is not
   contravariantly finite. Thus S is neither left finite nor right finite.

In particular these conclusions hold for S={B}. A semibrick is a set of
bricks which are pairwise Hom-orthogonal in both directions. Adding such
bricks cannot remove this obstruction. No assertion is made for an
arbitrary larger wide category in which B is no longer simple: mod A
itself is a counterexample to that unrestricted formulation.

Equivalently, each simple B of a functorially finite wide subcategory with
nonzero self-Ext^1 satisfies

```text
dim Ext_A^2(B,B) >= floor((dim Ext_A^1(B,B))²/4)+1.
```

The condition d>0 is essential; an exceptional brick has d=r=0 and
generates a semisimple functorially finite wide category.

## 2. Low-degree extensions of a wide subcategory

Let W be wide in mod A and X,Y in W. The exact inclusion induces an
isomorphism on Ext^1 and an injection

```text
Ext_W^2(X,Y) -> Ext_A^2(X,Y).
```

The Ext^1 assertion follows from extension closure and fullness. For the
second assertion, represent an internal two-extension by the product of

```text
0 -> Y -> E_1 -> K -> 0,
0 -> K -> E_0 -> X -> 0.
```

All objects are in W; in particular K belongs to W by its kernel/image
closure. If the product is zero in Ext_A^2(X,Y), the ambient long exact
sequence says that the first extension is the pullback of some extension
of E_0 by Y. Its middle object belongs to W by extension closure. The
pullback belongs to W as well, so this is an internal lift. Its product
with the second extension is zero internally, proving injectivity. This
argument requires neither ambient nor internal higher-Ext equality.

## 3. Relations force the inequality

Suppose W is functorially finite and B is simple in W. By Enomoto's
wide-finiteness equivalences, W is k-linearly equivalent to mod Gamma for
a finite-dimensional k-algebra Gamma. One can take Gamma basic. Let L
be the simple corresponding to B. The preceding section gives

```text
dim Ext_Gamma^1(L,L) = d,
s := dim Ext_Gamma^2(L,L) <= r.
```

For completeness, the relevant simple-module Golod--Shafarevich argument
is as follows. Take a minimal completed bound-quiver presentation of
Gamma, and kill every vertex except the vertex of L. The resulting local
quotient is finite-dimensional. It has d minimal generators, the loops at
that vertex. The minimal relations with both endpoints there number s;
their images topologically generate a defining ideal for the local
quotient. Relations at other endpoints vanish under projection. Some of
the s images may be zero or redundant, but this only decreases the
required number of relations. All have order at least two.

The complete filtered Golod--Shafarevich bound therefore gives s>d²/4.
For d=1 this also follows immediately: a finite-dimensional quotient of
k[[x]] with one minimal generator requires at least one relation. We
exclude d=0 throughout. Consequently r>=s>d²/4, contradicting the stated
hypothesis.

Completion here avoids assuming that arbitrary representatives of a
basis of the minimal relation space generate the ordinary path-algebra
ideal. The relation count is the standard identification of minimal
relations with the dual of Ext^2 between vertex simples. This is the
same mechanism as extension-conjecture-proof:5; no new claim about simple
modules of finite algebras is being asserted.

For S a semibrick, its members are exactly the simple objects of Filt S.
The equivalence of one-sided and two-sided finiteness for wide categories
now proves assertion 2. Asai's inclusion of left finite wide subcategories
in functorially finite wide subcategories says that functorial finiteness
of T(S) implies functorial finiteness of Filt S. Every torsion class in
mod A is contravariantly finite, using its torsion radical. Thus covariant
finiteness of T(S) would imply this contradiction. Applying the same
argument to the opposite algebra and k-duality proves the statement for
F(S).

## 4. An example with nonzero second Ext and a nonwide torsion class

Let H=kQ where Q has four arrows a_1,...,a_4 from vertex 1 to vertex 2.
Let R be the representation with k at both vertices and arrow maps
(1,0,0,0). Put D=k[epsilon]/(epsilon²), let U=D/(epsilon), and set

```text
A = H tensor_k D,          B = R tensor_k U.
```

Here dim_k A=12 and dim_k B=2. End_H(R)=k, since the first arrow forces
the scalar maps at the two vertices to agree. Thus End_A(B)=k.

There is a projective resolution 0->P_2^3->P_1->R->0 over H: map the
vertex-1 generator of P_1 to the chosen basis of R, and the kernel is
the span of a_2,a_3,a_4. Applying Hom_H(-,R), the induced differential
is zero since these three arrows act as zero. Hence

```text
dim Ext_H^0(R,R)=1,  dim Ext_H^1(R,R)=3,  Ext_H^j(R,R)=0 (j>=2).
```

The resolution of U over D has a copy of D in every nonnegative degree,
with every differential multiplication by epsilon. Applying Hom_D(-,U)
gives zero differentials, so dim Ext_D^j(U,U)=1 for every j>=0.

Tensoring the two resolutions gives a projective resolution over A.
Over the field k, the Hom complex is the total tensor product of the two
Hom complexes; each differential is zero. Consequently

```text
dim Ext_A^1(B,B)=4,          dim Ext_A^2(B,B)=4.
```

Indeed dim Ext_A^j(B,B)=4 for all j>=1, so B has infinite projective
dimension. The inequality is exactly critical: 4r=d²=16. Thus T(B) is
not covariantly finite even though Ext_A^2(B,B) is nonzero.

This torsion class is not wide. Let V_i be the vertex-i simple H-module
tensored with U. There is an exact sequence 0->V_2->B->V_1->0. Therefore
V_1 belongs to T(B). On the other hand Hom_A(B,V_2)=0. The class of all
X with Hom_A(X,V_2)=0 is closed under quotients and extensions, so contains
T(B); in particular V_2 is not in T(B). Hence T(B) fails closure under
kernels of maps between its objects.

This is an analytic example, not a computational certificate. The
Kronecker quotient already supplies other ways to see non-finiteness;
the example demonstrates the scope of the Ext test, not a new family of
tau-tilting infinite algebras.

## 5. What the argument adds, and the role of Auslander

The previous stopping theorem reconstructs known finite (co)generator
criteria. In contrast, the present inequality rules out finiteness from
two finite extension spaces without constructing an infinite sequence
of failed approximations. The conclusion also applies to generally
nonwide torsion and torsion-free classes.

The proof uses Golod--Shafarevich and the known wide and semibrick
finiteness results. It does not use the Auslander bijection. That
bijection supplies a consequence via claims 3 and 6: for W=Filt S above,
the right W_n-approximations of an injective cogenerator never stabilize;
for each fixed finite module D_0, all sufficiently late approximations
fail to be right D_0-determined. Their Hom(C,-)-images nevertheless
stabilize for each fixed finite C. The numerical obstruction thus
certifies failure of uniform determination, but is logically prior to
that translation.

No novelty conclusion follows from the focused literature search. The
next substantive issue would be whether relations between distinct
bricks yield an obstruction when every individual brick passes the
scalar inequality; no such theorem is claimed here.

## 6. Sources and exact uses

- Enomoto, *Rigid modules and ICE-closed subcategories in quiver
  representations*, arXiv:2005.05536v3, local source
  `arxiv-source.tex`, lines 713--749, lemma `ice:lem:covfincover` and
  proposition `prop:ffwide`: one-sided wide finiteness and equivalence
  with a finite module category. The source uses right modules; its
  application here is to the opposite algebra.
- Asai, *Semibricks*, arXiv:1610.05860v5, local source
  `arxiv-source.tex`, lines 1982--2015 (semibricks and wide categories),
  2177--2195 (proposition `left_func`): left finiteness implies
  functorial finiteness of the associated wide category. The opposite
  algebra gives the right finite statement.
- Ershov, *Golod--Shafarevich groups: a survey*, arXiv:1206.0490v1,
  local source `arxiv-source.tex`, lines 827--888, proposition
  `gs:filtered`(b): the complete filtered relation bound; the preceding
  theorem attributes the filtered inequality to Vinberg.
- [extension-conjecture-proof:5](../../extension-conjecture-proof/CLAIMS.md):
  the simple-module relation bound, with its
  [proof](../../extension-conjecture-proof/notes/2026-08-08-084031-golod-shafarevich-relation-pressure.md).
  Only the Golod--Shafarevich part is used, not the Euler-dependent
  statements corrected later in that thread.

## Canonical implications

- A finite negative certificate now complements the earlier stopping
  certificates: d>0 and 4r<=d² forbid either side of wide finiteness and
  the relevant one-sided finiteness of generated torsion classes.
- The obstruction persists after adjoining Hom-orthogonal bricks.
- Auslander determination remains a description of approximation
  behavior, not the source of this obstruction. Novelty remains open.
