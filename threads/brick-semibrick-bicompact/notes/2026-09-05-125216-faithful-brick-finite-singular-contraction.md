# Faithfulness does not repair the singular minimum-rank contraction

Date: 2026-09-05T12:52:16+09:00
Agent: codex
Status: proved/agent; explicit computations verified over Q, F_2, and F_3

## Result

Over every algebraically closed field, there is a 19-dimensional
brick-finite algebra `A` with a faithful indecomposable tau-rigid module
`T` of projective dimension one whose DIJ quotient `B` is also faithful.
Every minimum-rank nonzero endomorphism of `T` has the same brick image
`I`, and

```
dim T = 13,                  dim B = 11,           dim I = 2,
End(T) = k + k^2,            (rad End(T))^2 = 0,
Hom(I,B) = 0,                dim Hom(B,I) = 2,
dim Ext^1(I,B) = 1,          Ext^1(B,B) = Ext^1(I,I) = 0.
```

All nonzero `B->I` are epimorphisms. Their pullback maps from
`Ext^1(I,B)` are zero and fail injectivity. Since `A` is brick-finite,
no alternative pair over `A` can produce an infinite semibrick either.
This closes the local replacement-pencils route even after adding
faithfulness of both `T` and `B`.

The same example shows that a faithful rigid brick over a brick-finite
algebra can have infinite projective dimension and fail tau-rigidity.
It is not a counterexample to Enomoto or Asai. It does not supply an
unbounded sequence over a fixed algebra or the quadratic endomorphism
growth of Claim 33.

The module assertions have proofs over every field below. The
brick-finiteness assertion uses an algebraically closed field.

## Algebra

Use right modules, vertices `0,1,2,3,4,5`, and arrows

```
a:0->2, c:0->4, u:1->0, b:2->0, v:3->2, d:4->0, w:5->4.
```

Paths are in traversal order. The relations are

```
ab+cd = 0,   ba = bc = da = dc = 0.
```

A basis is given by the six idempotents, the seven arrows, the five
length-two paths `ab,ua,uc,vb,wd`, and the length-three path `uab`.
Here `cd=-ab` and `ucd=-uab`; all longer paths vanish. Thus `dim A=19`.

This is a quotient of the Dynkin `E_6` preprojective algebra. The tree has
central vertex 0, neighbors 1,2,4, and the additional edges 2--3 and 4--5.
Kill the arrows `0->1`, `2->3`, and `4->5` in its double quiver, and
impose the two additional zero relations `bc=da=0`. The surviving
preprojective relations are exactly `ab+cd=ba=dc=0`.

Mizuno's classification makes the preprojective algebra tau-tilting
finite, hence brick-finite. Fully faithful inflation of modules from a
quotient proves brick-finiteness of `A`.

Checked literature input: Yuya Mizuno, *Classifying τ-tilting modules over
preprojective algebras of Dynkin type*, arXiv:1304.0667v3,
[`official version`](https://arxiv.org/abs/1304.0667v3).
Local file `references/items/arxiv/1304.0667v3/source/arxiv-source.tex`:
lines 154--164 give the bijection with the finite Dynkin Weyl group;
234--237 specify the algebraically closed field and right-module
convention; 257--262 give the preprojective presentation. The standard
brick/tau-tilting finiteness equivalence is also used.

## Modules and faithfulness

Define `T` on the following bases:

```
T_0 = <x,y,z,t>,  T_1 = <p,q,r>,  T_2 = <e_2,f_2>,
T_3 = <l_3>,      T_4 = <e_4,f_4>, T_5 = <l_5>.
```

The nonzero actions are

```
x a=e_2,    y a=f_2,       x c=-e_4,   y c=f_4,
p u=x,     q u=y,         r u=z,
e_2 b=-z,  f_2 b=t,       e_4 d=-z,   f_4 d=-t,
l_3 v=-e_2-f_2,           l_5 w=-f_4.
```

Unspecified actions are zero. The relations hold in every
characteristic. Let `I` be the submodule with bases `z` at 0 and `r`
at 1, joined by `u`. It is a brick. Set `B=T/I`; its vertex dimensions
are `(3,2,2,1,2,1)`, with central basis `x,y,t` and basis `p,q` at 1.

The displayed basis of `A` acts faithfully on `B`. Each one-dimensional
nonzero corner acts nontrivially: in particular `ab` sends `y` to `t`,
`vb` sends `l_3` to `-t`, and `wd` sends `l_5` to `t`. The only
two-dimensional corners have bases `e_0,ab` and `u,uab`; their actions
are independent. The first pair consists of the identity and a nonzero
nilpotent map, while the second sends `<p,q>` into `<x,y>` and `<t>`,
respectively. Hence `ann B=0`, and its covering module `T` is faithful too.

To calculate `End(B)`, any endomorphism preserves `<x,y>=im B(u)` and
`<t>=ker B(a) intersect ker B(c)`. Let its matrix on `<x,y>` be `M`.
The arrows `a,c` determine the endomorphisms at 2 and 4 from `M`.
The return arrows `b,d` force preservation of the first coordinate line
and identify the other diagonal entry with the scalar on `<t>`.
The line given by `w` then forces the other coordinate line to be
preserved; the line given by `v` forces the two diagonal entries to
agree. Thus `End(B)=k`.

Also `Hom(I,B)=0`: the image at 0 would have to lie in both
`im B(u)=<x,y>` and `ker B(a) intersect ker B(c)=<t>`.
Every morphism `B->I` is uniquely given by

```
x |-> s z,   y |-> h z,   t |-> 0,
p |-> s r,   q |-> h r,
```

and zero at the other vertices. Therefore `Hom(B,I)=k^2`, and every
nonzero such map is an epimorphism.

## Endomorphisms and the minimum-rank condition

Inside `T_0`, the subspace
`im T(u) intersect ker T(a) intersect ker T(c)=<z>` is invariant under
every endomorphism. Its inverse image under the injection `T(u)` is
`<r>`. Thus every endomorphism preserves `I` and descends to a scalar
endomorphism of `B`. Its scalar on `I` is the same: this follows from
`e_2 b=-z` and `r u=z`.

After subtracting that scalar multiple of the identity, the remaining
map is exactly a morphism `B->I` composed with `T->B` and `I->T`.
Consequently

```
End(T)=k id + k f + k g,
f(x)=z, f(p)=r,     g(y)=z, g(q)=r,
```

with all other basis images of `f,g` zero. Every product of two maps
in `<f,g>` is zero, so this is the radical and `T` is indecomposable.
Every nonzero combination `s f+h g` has image exactly `I` and rank two.
Every endomorphism outside this radical is invertible. Thus rank two is
the minimum among all nonzero endomorphisms. Their common image is the full radical image
`(rad End(T))T`, and `B` is precisely the DIJ quotient.

## Projective dimension and tau-rigidity

Write `P_i=e_i A`. A projective cover of `T` is
`C=P_1^3 + P_3 + P_5`. Label the copies of `P_1` by `P,Q,R` and the
remaining summands by `G,H`. The cover sends their generators to
`p,q,r,l_3,l_5`, respectively.

An injection `delta:P_0+P_2+P_4 -> C` is defined on the generators by

```
e_0 |-> R u + P uab,
e_2 |-> P ua + Q ua + G v,
e_4 |-> Q uc + H w.
```

These vectors lie in the kernel. At vertex 0 the resulting basis images
are

```
R u+P uab,   R uab,   P uab+Q uab+G vb,   -Q uab+H wd.
```

They are independent, as seen from the coefficients of `R u`, `R uab`,
`G vb`, and `H wd`. At vertex 2 the vectors are `R ua` and
`P ua+Q ua+G v`; at vertex 4 they are `R uc` and `Q uc+H w`.
These pairs are independent as well. Hence `delta` is injective.
Its domain has dimension eight, its codomain has dimension 21, and
`dim T=13`, giving a minimal exact resolution

```
0 -> P_0+P_2+P_4 -> P_1^3+P_3+P_5 -> T -> 0.
```

The two Hom spaces into `T` have dimensions 11 and 8, and the kernel
of restriction has dimension `dim End(T)=3`. The restriction map is
therefore surjective. This proves tau-rigidity by the
projective-presentation criterion, and `pd T=1`.

For later use, `Hom(T,B)=k`, since `Hom(I,B)=0`. The two Hom spaces
into `B` have dimensions eight and seven, so the same resolution gives
`Ext^1(T,B)=0`. Applying `Hom(-,B)` to `0->I->T->B->0` now proves
`Ext^1(B,B)=0`.

## The backward Ext group

The kernel `N` of the projective cover `P_1->I` has generators `ua`
at 2 and `uc` at 4, with `(ua)b=uab` and `(uc)d=-uab`.
A map `N->B` is specified by

```
ua |-> alpha e_2 + gamma f_2,
uc |-> beta e_4 + gamma f_4,
uab |-> gamma t.
```

Hence `Hom(N,B)=k^3`. Restriction from `Hom(P_1,B)=B_1=k^2` is
`(s,h) |-> (s,-s,h)`, which has rank two. Therefore
`dim Ext^1(I,B)=1`. Since `Hom(N,I)=0`, we also have
`Ext^1(I,I)=0`.

The entire projective-line pencil of epimorphisms `B->I` consequently
induces zero pullbacks from a one-dimensional space to
`Ext^1(B,B)=0`. This is the full singular obstruction of Claim 35,
with both endpoint bricks rigid and the source brick faithful.

## Infinite projective dimension of the faithful brick

The projective cover `P_2+P_4->N` sends its generators to `ua,uc`.
Its kernel is the simple `S_0`, represented by the vector `(b,d)`.
Thus `Omega^2 I=S_0`. Similarly, `rad P_0` is isomorphic to `N`,
and the same cover shows `Omega^2 S_0=S_0`. The simple `S_0` is
nonprojective. Hence `pd I` is infinite.

Since `pd T=1`, the exact sequence `0->I->T->B->0` gives
`Ext^(n+1)(B,-)=Ext^n(I,-)` for `n>=2`. Thus `pd B` is infinite.
In particular the faithful brick `B` is not tau-rigid, although it is
rigid and the algebra is brick-finite.

## Certificate and verification

Exact command:

```
uv run python experiments/brick-semibrick-bicompact/verify_e6_faithful_contraction.py
```

The session first passed
`uv run python tools/research_preflight.py --profile qpa`.
The verifier uses the QPA Rust port's Python binding (`qpa-rust` 0.1.0;
Python 3.12.11), right modules and row-vector actions. It checks the
specified algebra and modules over `Q`, `F_2`, and `F_3`, including
faithfulness of both modules, the radical and DIJ quotient, the first
syzygy, tau-rigidity, Hom and Ext dimensions, and the periodic syzygies.
It also checks the two explicit radical maps in the proof. This is an
explicit-example verification, not a census of preprojective modules.

The machine-readable certificate, including the full input matrices, is
`data/brick-semibrick-bicompact/e6-faithful-contraction.json`.
The proof above establishes constant minimum rank for every projective
parameter and the assertions in all characteristics; finite field
sampling is not used to assert either conclusion.

## Canonical implications

Strengthen Claim 90 from the unfaithful-quotient `D_4` example to this
faithful-quotient example. The earlier
[`D_4` note](2026-09-05-122539-brick-finite-singular-contraction.md)
remains valid and explains explicitly how its kernel pencil collapses.

A repair of the minimum-image route must use something beyond this local
configuration and faithfulness: for example the unbounded family and
quadratic centralizers forced by Claim 33, or a concrete global torsion
boundary. No implication from those additional hypotheses has been proved.
Neither campaign conjecture is resolved.
