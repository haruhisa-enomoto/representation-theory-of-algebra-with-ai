Date: 2026-09-05T11:46:37+09:00
Agent: Codex (GPT-6)
Type: proof and finite presentation verification
Status: proved/agent

# Projective-dimension-two completion for square-zero extensions of the Kronecker algebra

## Statement and conventions

Let `k` be any field and let `B=k(0 => 1)` be the Kronecker algebra, with
arrows `a,b:0->1`. Products follow traversal order and modules are right
modules. Let `I` be a finite-dimensional `B`-bimodule such that

```text
left multiplication by b: e_1 I e_j -> e_0 I e_j,
right multiplication by a: e_i I e_0 -> e_i I e_1
```

are isomorphisms for each `i,j` in `{0,1}`. In particular all four Peirce
spaces have the same dimension `r`. Form the split square-zero extension
`A=B semidirect I`: its underlying vector space is `B direct-sum I`, with
`I^2=0` and the prescribed bimodule actions.

**Theorem.** Every finite-dimensional self-orthogonal right `A`-module
of projective dimension at most two is partial silting. Consequently it
has at most two nonisomorphic indecomposable summands. The conclusion also
holds for left modules, and for any algebra isomorphic to such an `A`.

Here partial silting means that its projective resolution is a summand
of a silting object in `K^b(proj-A)`. No finite-global-dimension assumption
on `A` is made. This is a restricted Boundedness theorem, not a resolution
of Boundedness or of rank-two three-term completion in general.

**Corollary for the existing hosts.** All sixteen finite-global-dimension
orbit algebras of claim 37 over `GF(2)` satisfy Boundedness for modules of
projective dimension at most two, without a module-dimension bound.

The proof has two parts. A minimal resolution forces a strict inequality
between the two components of the dimension vector. An explicit sequence
of tilting modules then gives a finite completion certificate.

## 1. The projective modules and the resolution inequality

Assume `r>0`; the case `r=0` is hereditary. Put `V=e_1 I e_0`. The four
Peirce spaces can be written

```text
V,       bV,       Va,       bVa.
```

All these copies have dimension `r`. Set `P_i=e_i A`. Their dimension
vectors and Loewy lengths are

```text
dim P_0 = (r+1,r+2),    Loewy length P_0 = 4,
dim P_1 = (r,r+1),      Loewy length P_1 = 3.
```

Indeed `rad P_0` has components `bV` and `ka+kb+bVa`, and
`rad P_1=V+Va`. We have `rad^2 P_1=Va`, `rad^3 P_0=bVa`, and
`rad^4 A=0`. Every radical endomorphism of either indecomposable
projective belongs to `I`, so annihilates its `I`-part.

Let `N` have projective dimension two and `Ext^2_A(N,N)=0`. Its minimal
resolution has an injective first differential with image in the radical
of the middle projective. That radical has Loewy length at most three.
Therefore the first projective has no `P_0` summand and is `P_1^s`, `s>0`.

The last projective has no `P_1` summand. To see this directly, the
vanishing of `Ext^2(N,N)` makes

```text
Hom(P_middle,N) -> Hom(P_1^s,N)
```

surjective. Every map in its image lands in `rad N`, since the first
differential is radical. If `S_1` occurred in `top N`, projectivity would
give a map `P_1->N` not landing in the radical, a contradiction. This is
also the module case of claim 60. Thus the resolution is

```text
0 -> P_1^s -> P_0^u direct-sum P_1^v -> P_0^t -> N -> 0.       (1)
```

We claim `s=u`. The outgoing differential from `P_0^u` has entries in
`e_0 I e_0=bV`, and hence annihilates `(bV)^u` at vertex zero. Exactness
and `dim (P_1^s)e_0=rs` give `rs>=ru`. Conversely, restrict the injective
first differential to `(rad^2 P_1)^s=(Va)^s`. Its components into `P_1^v`
are zero, since they multiply two elements of `I`; its components into
`P_0^u` land in `(bVa)^u`. Injectivity gives `rs<=ru`. Hence `s=u>0`.

The image `Omega N` lies in `rad(P_0^t)`. Taking its vertex-zero
dimension in (1) gives

```text
dim (Omega N)e_0 = u+rv <= rt.
```

Writing `dim N=(x,y)` and `h=t-v`, we therefore obtain

```text
0 < u <= r h,                y-x = h > 0.                    (2)
```

This argument uses `Ext^2(N,N)=0`, but not `Ext^1(N,N)=0`.

## 2. An explicit descending sequence of tilting modules

Let `V_{-1}=e_1 B`, `V_0=e_0 B`. For `m>=1`, let `V_m` be the
Kronecker module with presentation

```text
0 -> (e_1 B)^m --sigma_m--> (e_0 B)^(m+1) -> V_m -> 0,
```

where `sigma_m` has `b` on its diagonal, `a` immediately below that
diagonal, and zero elsewhere. Thus `dim V_m=(m+1,m+2)`, also for
`m=-1,0`. Elementary calculations with these bidiagonal matrices give

```text
End_B(V_m)=k,
Ext^1_B(V_m,V_n)=0                    when m<=n+1,
0 -> V_{m-1} -> V_m^2 -> V_{m+1} -> 0  for m>=0.             (3)
```

These assertions include the projective endpoints. For example, the
Hom complex for the displayed presentations gives
`dim Hom_B(V_m,V_n)=max(n-m+1,0)` and
`dim Ext^1_B(V_m,V_n)=max(m-n-1,0)` for nonnegative indices; the
sequence in (3) is the usual inclusion/projection sequence for successive
bidiagonal pencils. Signs in that sequence can be chosen over any field.

Set `U_m=V_m tensor_B A`. Tensoring the presentation by `I` preserves
injectivity: its matrix has the invertible map given by left multiplication
by `b` on its diagonal. Thus `Tor^B_1(V_m,I)=0`, and also
`Tor^B_1(V_m,A)=0`. Consequently `pd_A U_m<=1`, the sequences (3)
remain exact after tensoring, and

```text
g(U_m)=(m+1,-m),     dim U_m=(m+r+1,m+r+2),                 (4)
```

including `U_{-1}=P_1` and `U_0=P_0`.

As a right `B`-module,

```text
Res_B U_n = V_n direct-sum W_n,       W_n=V_n tensor_B I.
```

The right action of `a` on `W_n` is invertible: the corresponding map
`I e_0 -> I e_1` is an isomorphism of left `B`-modules, so remains an
isomorphism after tensoring. Also `dim W_n=(r,r)`, by the same injective
pencil computation. Applying `Hom_B(-,W_n)` to the presentation of `V_m`
gives a surjective map because the `a` entries are invertible. Therefore
`Ext^1_B(V_m,W_n)=0` for every `m,n>=-1`.

Adjunction applied to the induced projective resolution now gives

```text
Ext^1_A(U_m,U_n)=Ext^1_B(V_m,V_n)       for all m,n>=-1.     (5)
```

Each `U_m` is indecomposable. Reduction modulo `I` gives a surjection
`End_A(U_m)->End_B(V_m)=k`. The kernel consists of maps into `U_m I`,
and its square is zero: an `A`-linear map of this kind kills `U_m I`
because `I^2=0`. Hence the endomorphism ring is local. The different
dimension vectors in (4) distinguish the `U_m`.

It follows from (3) and (5) that

```text
T_m=U_m direct-sum U_{m+1},     m>=-1,
```

is tilting. Vanishing follows from (5), and generation follows backwards
through (3), starting with `T_{-1}=P_1 direct-sum P_0=A`.
Moreover these are consecutive left mutations:

```text
A=T_{-1} > T_0 > T_1 > T_2 > ... .                         (6)
```

For precision, the injection `U_{m-1}->U_m^2` is a left
`add U_m`-approximation because `Ext^1(U_{m+1},U_m)=0`.
It is minimal: a redundant summand would split a copy of `U_m` off its
cokernel `U_{m+1}`, contradicting indecomposability and their distinct
dimension vectors. Thus its cone realizes the left mutation. All
`T_m` are two-term silting objects in the standard window.

## 3. The finite exit and completion

Now assume also `Ext^1(N,N)=0`. Then the resolution of `N` is presilting.
By (2), `top N` is supported at vertex zero and `y=x+h` with `h>0`.
The first torsion class in (6) is `Fac P_0`: both summands of `T_0`
are generated by `P_0` and `P_0` is a summand. It contains `N`.

If `N` belongs to `Fac T_m`, then `Ext^1_A(T_m,N)=0`. This follows from
`pd T_m<=1`, self-orthogonality of `T_m`, and a surjection from a sum
of copies of `T_m` to `N`. The Euler characteristic of its projective
resolution therefore gives

```text
0 <= dim Hom_A(T_m,N)
   = (2m+3)x-(2m+1)y
   = 2x-(2m+1)h.                                         (7)
```

The last expression is negative for `m=ceil(x/h)`. Thus `N` exits the
descending torsion classes (6) at a finite step, bounded explicitly in
terms of its dimension vector.

The first exit makes the preceding two-term silting object minimal among
the two-term silting objects above `N`. Here are the ingredients of the
rank-two argument, to specify the dependence on claims 53 and 56.

* An interior vertex of the two-term silting poset has one upper and one
  lower mutation. It has exactly two mutations; the mutation theorem for
  torsion classes gives at least one in either direction, by comparison
  with the top and bottom torsion classes.
* Every strictly smaller two-term silting object lies below that unique
  lower mutation, by the same theorem.
* Therefore, at the first exit in (6), no strictly smaller object than
  its predecessor can still have a torsion class containing `N`.

The relevant mutation theorem is Demonet--Iyama--Jasso,
arXiv:1503.00285v6, `content.tex` lines 393--401 and 506--524; these
statements apply over an arbitrary field. If the predecessor is `P`,
Aihara--Mizuno's minimality proposition gives `P>=N>=P[1]`, since
`N>=A[2]`. Their two-term completion proposition makes `N` partial
silting. Exact source: arXiv:1509.07387v3, `arxiv-source.tex` lines
424--445 and 601--605. This is the mechanism of claims 53 and 56,
now supplied with an explicit chain and a proved exit bound.

Projective-dimension-at-most-one self-orthogonal modules are already
two-term presilting and hence partial silting. This proves the theorem.
The number of summands is at most two because any basic silting object
has exactly two indecomposable summands.

The hypotheses are preserved on passing to the opposite algebra, after
swapping the vertices and interchanging the names of the two forward
arrows. Left multiplication by the new `b` is old right multiplication
by `a`, and right multiplication by the new `a` is old left multiplication
by `b`. This proves the left-module assertion.

## 4. Identification of the sixteen hosts

Here is a small explicit certificate, not an inference from the old module
censuses. For commuting endomorphisms `S,T` of a space with basis `c,d`,
use the quadratic relations

```text
a v = b S(v),       v b = T(v) a       for v in span{c,d}.  (8)
```

There are five normal forms needed here:

```text
(S,T)=(0,0), (0,J), (0,D), (0,F), (J,J),
J=[[0,0],[1,0]], D=[[0,0],[0,1]], F=[[0,1],[1,1]].
```

Rows specify images of the basis vectors. These formulas are over `GF(2)`.
In each form `(T tensor S)` is nilpotent. The relations (8) imply
`v a w=T(v) a S(w)`, and iteration shows that every return/forward/return
path is zero. Hence the return-arrow ideal has square zero and paths of
length four vanish. The remaining paths have basis

```text
e_0,e_1,a,b, c,d, bc,bd, ca,da, bca,bda.
```

This also follows by constructing the bimodule with four copies of
`span{c,d}`, left `b` and right `a` identity maps, and left `a` and
right `b` given by the commuting matrices `S,T`. It gives the required
split extension and proves linear independence of the displayed paths.

The accompanying verifier supplies, for every orbit in claim 37, an
explicit invertible change of the forward and return arrows, with
optional opposite and vertex swap, identifying its quadratic relation
planes with one of these five forms. Since the length-four relations are
already consequences of (8), these identifications are of the full
algebras. The theorem applies also to the rows that use an opposite.

See [the finite verification manifest](../../../results/boundedness-counterexample/kronecker-square-zero-pd2.md)
and [the verifier](../../../experiments/boundedness-counterexample/verify_kronecker_square_zero_pd2.py).
The finite checks establish the presentation identifications and sample
the lifting formulas; the unbounded conclusion comes from Sections 1--3.

## 5. A stronger exclusion in the zero-matrix subfamily

When `S=T=0`, no module of projective dimension exactly two has vanishing
second self-Ext, even without an assumption on its first self-Ext.
Indeed, in (1) the outgoing map from `P_0^u` kills all of `(bP_1)^u`.
Since `s=u`, exactness identifies the kernel with this submodule, so

```text
Omega N = K^u direct-sum P_1^v,      K=P_0/bP_1.
```

The resolution `0->P_1 --b--> P_0->K->0` gives
`Ext^1(K,N)=coker(b:N e_0->N e_1)`. Multiplication by `b` on `P_0^t`
has rank `t`, so its rank on the quotient `N` is at most `t`. Using (2),

```text
dim Ext^2(N,N)
 = u (y-rank b_N)
 >= u ((r+1)(t-v)-u)
 >= u(t-v) > 0,
```

a contradiction. If `S_1` occurs in the top, the elementary top argument
in Section 1 already contradicts `Ext^2(N,N)=0`. Thus all tops are covered.

## Scope of the remaining obstruction

This closes the projective-dimension-two module route over all sixteen
existing finite-global-dimension hosts, in every module dimension. It
does not close projective-dimension-three modules there, or three-term
presilting complexes with nonzero negative cohomology. In the latter
case the first differential need not be injective, so the equality
`s=u` and inequality (2) do not follow. It also leaves rank-two algebras
outside the specified square-zero Kronecker extensions open.

## Canonical implications

- Add the restricted completion and Boundedness theorem to the claim
  catalog. The sixteen-host module-stalk problem of projective dimension
  two is closed without a dimension bound.
- Retain the general rank-two completion problem and the existing
  three-term top-cohomology candidates: those are not resolved by this
  module theorem. No Boundedness counterexample has been found.
