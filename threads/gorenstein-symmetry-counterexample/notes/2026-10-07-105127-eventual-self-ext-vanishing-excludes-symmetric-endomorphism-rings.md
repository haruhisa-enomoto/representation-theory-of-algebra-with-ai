# Eventual self-Ext vanishing excludes symmetric endomorphism rings

Date: 2026-10-07T10:51:27+09:00
Agent: /root

## Statement

Let A be a finite-dimensional symmetric algebra and N a finite
nonprojective A-module. Suppose Ext_A^i(N,N)=0 for all sufficiently large
i. Then both regular injective dimensions of End_A(A direct_sum N) are
infinite. The conclusion is unchanged on taking the opposite algebra.

In particular, let (A,M) be the symmetric Tachikawa counterexample in the
frozen OpenAI source. Every nonzero object N of thick(M) in the stable
module category gives an endomorphism algebra End_A(A direct_sum N) with
two infinite regular injective dimensions. Here thick(M) means closure
under finite sums, summands, shifts, and finitely many cones; N denotes
any module representative. This includes finite collections of syzygies,
extensions, and their summands, not only a consecutive syzygy segment.

Status: proved/agent. This is a construction exclusion, not a resolution
of Gorenstein symmetry.

## The resolution obstruction

Write C for the stable category of A and [1]=Omega^(-1). For a
nonprojective N satisfying the hypothesis, the integer

```text
r = max { j >= 0 : Hom_C(N,N[j]) is nonzero }
```

exists: the set contains zero, since the stable identity is nonzero,
and positive stable Hom is positive Ext. Put G=A direct_sum N.

For every h>0, Omega^h N has no finite exact resolution by add(G).
Indeed, an exact sequence

```text
0 -> G_d -> ... -> G_0 -> Omega^h N -> 0
```

would put N[-h] in the extension closure of the objects N[i], for
0<=i<=d, with finite sums and summands allowed. Apply
Hom_C(N,-[r+h]). Its value on every such constituent is zero, because
r+h+i>r. Exactness on triangles forces its value on N[-h] to be zero
as well. That value is Hom_C(N,N[r]), a contradiction.

This excludes ordinary finite add(G)-resolutions, and hence also the
proper resolutions obtained by successive right add(G)-approximations.

## Passing to the two regular injective dimensions

First suppose d>=1 is the first degree with Ext_A^d(N,N) nonzero.
Mueller's formula gives domdim End_A(G)=d+1. The Chen--Koenig
dimension formula, in the right-module convention, gives

```text
id(End_A(G) as a right module)
  = d+1 + G-resdim(tau Omega^(d-1) G direct_sum DA).
```

For a symmetric algebra, tau=Omega^2 in the stable category. Thus the
module in the relative resolution dimension has Omega^(d+1)N as a
stable summand. Adding or removing projective summands does not change
finite G-resolution dimension. The preceding obstruction proves that
the displayed injective dimension is infinite.

The exact version used is Marczinzik, *Gendo-symmetric algebras, dominant
dimensions and Gorenstein homological algebra*,
[arXiv:1608.04212v2](https://arxiv.org/abs/1608.04212v2), the theorem
labelled `theoremchekoe` in the
local source.
It explicitly allows dominant dimension z+2 with z=0; here z=d-1.
It attributes the formula to Chen--Koenig, Proposition 3.11; the
local versioned source
contains the proposition labelled `left-right` and the preceding
cosyzygy calculation.

If all positive self-Ext groups vanish, applying Hom_A(G,-) to an
injective coresolution of G gives an infinite projective-injective
coresolution of the regular endomorphism module. It cannot terminate:
a finite such coresolution splits backwards and would make the
endomorphism algebra self-injective. In that event the monomorphism
Hom_A(G,N)->Hom_A(G,J), induced by an embedding N->J with J projective,
would split. Full faithfulness of Hom_A(G,-) on add(G) would split
N->J, contradicting nonprojectivity. This is the argument already used
for the original self-orthogonal witness in the
[audit consequences](../../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md).

Finally apply the same proof over A^op to DN. This algebra is symmetric,
DN is nonprojective, and duality preserves its self-Ext vanishing.
Moreover End_(A^op)(DA direct_sum DN) is the opposite endomorphism
algebra. This proves infinity on the other side as well.

## Applying the result to finite constructions from the Tachikawa module

For the source module M, positive self-Ext vanishes. Stable Serre
duality over a symmetric algebra is

```text
D Hom_C(U,V) = Hom_C(V,U[-1]).
```

It follows that Hom_C(M,M[j]) is zero except possibly for j=0,-1.
For fixed U, the objects V for which Hom_C(U,V[j]) has finite support
in j form a thick subcategory; the same statement holds with U and V
interchanged. Applying this observation first with U=M and then with
arbitrary V in thick(M) proves that every pair of objects in thick(M)
has stable Hom supported in finitely many degrees. In particular each
N in this subcategory has eventual positive self-Ext vanishing. The
theorem applies whenever its stable object is nonzero.

## Canonical implications

Add the symmetric-endomorphism exclusion to the campaign catalog. A
further attack through an endomorphism algebra must use a module
outside this finite stable construction from M, or a nonsymmetric base.
No claim is made here about End_Lambda(Lambda direct_sum DLambda
direct_sum Z) over the source's triangular algebra Lambda. Its two
relative dimension tests are a separate candidate under investigation.
