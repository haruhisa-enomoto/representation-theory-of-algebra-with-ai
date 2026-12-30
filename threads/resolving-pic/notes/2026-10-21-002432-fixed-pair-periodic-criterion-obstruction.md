# A fixed complete pair that cannot satisfy the finite periodic criterion

Date: 2026-10-21T00:24:32+09:00
Agent: /root/ar_boundary; integrated by /root
Evidence: `proved/agent`; symbolic hand proof, not independently audited or
owner-checked. No QPA operation or computational search was used.

## Statement and scope

For every field `k`, there is a complete hereditary cotorsion pair `(C,V)`
over a representation-finite self-injective `k`-algebra such that:

1. no simple module has finite `C`-resolution dimension;
2. the minimal special `V`-envelopes of the simples fail the required
   vanishing `Hom_A(Q_l,M_j)=0`;
3. replacing these envelopes by arbitrary, possibly nonminimal, special
   `V`-preenvelopes cannot remove that failure.

Thus claim 21's finite criterion cannot always be satisfied for a **fixed**
complete hereditary pair, even after choosing which simples to handle by
finite proper resolutions and changing the approximation data.

This is not a counterexample to PIC, to goodness ascent, or to the
existence of a different realization of the same core satisfying the
criterion. Here the core is `add A`; the projective pair
`(proj A, mod A)` has the same core and satisfies the criterion.

## Algebra and notation

Let `A` be the path algebra of the oriented four-cycle

```text
1 → 2 → 3 → 4 → 1
```

modulo all paths of length four. Use left modules and composition words
from top to socle. Indices are interpreted modulo four. Put

```text
S_i = i,             U_i = i(i+1),
M_i = i(i+1)(i+2),    P_i = i(i+1)(i+2)(i+3).
```

For example, `U_1=12`, `U_3=34`, `M_1=123`, and `M_3=341`.
This split Nakayama algebra has sixteen indecomposable modules, namely
the four modules of each of these four lengths. Its projectives are the
`P_i`; the injective envelope of `S_i` is `P_{i+1}`. Thus `A` is
self-injective.

Define

```text
C = add(P_1 ⊕ P_2 ⊕ P_3 ⊕ P_4 ⊕ U_1 ⊕ U_3).
```

We will prove that its right Ext-orthogonal is

```text
V = add(P_1 ⊕ P_2 ⊕ P_3 ⊕ P_4 ⊕ S_2 ⊕ S_4 ⊕ M_1 ⊕ M_3),
```

and that `(C,V)` is a complete hereditary cotorsion pair.

## Closure properties of C

There are exact sequences

```text
0 → U_3 → P_1 → U_1 → 0,
0 → U_1 → P_3 → U_3 → 0.
```

Consequently both syzygy and cosyzygy interchange `U_1` and `U_3`,
up to projective summands. Since `U_1` and `U_3` have disjoint vertex
supports, their mutual Hom spaces are zero, and each has endomorphism
ring `k`. The displayed sequences show

```text
Ext¹(U_1,U_1) = Ext¹(U_3,U_3) = 0,
Ext¹(U_1,U_3) = k = Ext¹(U_3,U_1).
```

Every nonzero extension in either one-dimensional space has middle
term `P_1` or `P_3`, respectively. Extensions involving a projective
summand of either endpoint split, since the projectives are also
injective. For arbitrary finite sums of `U_1,U_3`, an extension class
is a pair of matrices for the two cross terms. Independent changes of
bases in their respective source and target multiplicity spaces reduce
each matrix to its rank normal form. Thus its middle term is a direct
sum of `U_1,U_3,P_1,P_3`. This proves extension closure of `C`.

Syzygy closure and extension closure imply that `C` is resolving.
Explicitly, for an epimorphism `X→Y` with `X,Y∈C`, pull back a
projective cover `P→Y`. The pullback is an extension of `X` by `ΩY`,
and is also isomorphic to `ker(X→Y)⊕P`. Its kernel therefore belongs
to `C`.

Dually, cosyzygy closure shows that `C` is closed under cokernels of
monomorphisms between its objects. Push out a monomorphism `X→Y`
along `X→I`, with `I` injective-projective. The pushout is an extension
of `Ω⁻¹X` by `Y`, and is also isomorphic to `I⊕coker(X→Y)`.
Hence that cokernel lies in `C`.

## Computing V

Write stable Hom for Hom modulo maps factoring through projectives.
Since `A` is self-injective, the usual projective-cover sequence gives

```text
Ext¹_A(U_1,N) = stable Hom_A(U_3,N),
Ext¹_A(U_3,N) = stable Hom_A(U_1,N).
```

For any `i`, the stable Hom space from `U_i` to an indecomposable `N`
is one-dimensional exactly for

```text
N = S_i, U_i, U_{i-1}, M_{i-1},
```

and is zero otherwise. Here is a direct check. A map `U_i→N` is
determined by the image of the top generator. The vertex `i` must
occur among the last two positions of the word for `N`. A map
factoring through a projective extends along the injective envelope
`U_i→P_{i+2}`; its top image is therefore obtained by applying a path
of length two to a vector of `N`. Such a nonzero map occurs exactly
when the position of vertex `i` in `N`, counted from zero, is at least
two. The surviving possibilities at positions zero or one are exactly
the four modules listed above.

For `i=1,3`, the union of the excluded modules is

```text
S_1,S_3, U_1,U_2,U_3,U_4, M_2,M_4.
```

The remaining eight indecomposables are precisely the displayed
generators of `V`. Thus `V=C^⊥₁`. Syzygy closure of `C` also gives
`Ext^r_A(C,V)=0` for every `r>0`.

## Finite completeness

Every indecomposable already in `V` has its identity special
`V`-preenvelope. Special preenvelopes for the other eight
indecomposables are listed below; the rows with index shifted by two
are included to specify every case.

| Module | Middle term in `V` | Monomorphism | Cokernel in `C` |
| --- | --- | --- | --- |
| `S_1` | `M_3` | socle inclusion | `U_3` |
| `S_3` | `M_1` | socle inclusion | `U_1` |
| `U_1` | `P_3` | inclusion as `rad²P_3` | `U_3` |
| `U_3` | `P_1` | inclusion as `rad²P_1` | `U_1` |
| `U_2` | `M_1⊕S_2` | `(rad M_1 inclusion, top quotient)` | `U_1` |
| `U_4` | `M_3⊕S_4` | `(rad M_3 inclusion, top quotient)` | `U_3` |
| `M_2` | `P_1⊕S_2` | `(rad P_1 inclusion, top quotient)` | `U_1` |
| `M_4` | `P_3⊕S_4` | `(rad P_3 inclusion, top quotient)` | `U_3` |

The first four cokernels are read directly from the words. For
`U_2→M_1⊕S_2`, the quotient kills the last basis vector of `M_1`
and identifies its middle vector with the negative of the added
`S_2` vector, leaving the word `12`. For `M_2→P_1⊕S_2`, it kills
the last two vectors of `P_1` and makes the same identification, again
leaving `12`. Shifting indices by two proves the remaining cases.
These arguments work in every characteristic.

Since the cokernels belong to `C` and the targets to `V`, applying
`Hom_A(-,V')` for `V'∈V` proves that these are left
`V`-approximations. Direct sums give a special `V`-preenvelope of
every finite module.

To obtain the other half of completeness, start with
`0→ΩN→P→N→0` and a special preenvelope
`0→ΩN→V_N→C_N→0`. Their pushout produces

```text
0 → V_N → E_N → N → 0,
0 → P   → E_N → C_N → 0.
```

Extension closure gives `E_N∈C`, so the first sequence is a special
right `C`-approximation. If `N∈^⊥₁V`, it splits; hence `N∈C`.
This proves `C=^⊥₁V` and finite completeness. Together with the
higher Ext vanishing above, `(C,V)` is a complete hereditary
cotorsion pair. Its core is

```text
C ∩ V = add A.
```

## No simple can use the finite-resolution part of the criterion

None of the simple modules belongs to `C`. On the other hand, any
module admitting a finite `C`-resolution belongs to `C`: start at
the left end of such a resolution, and use closure under cokernels
of monomorphisms between objects of `C` successively. Therefore
every simple has infinite `C`-resolution dimension.

In particular, no simple has a finite proper resolution of the form
required for the set `W` in claim 21. Any choice satisfying that
part of the criterion must take

```text
W = ∅,       J = {1,2,3,4}.
```

The finite-resolution modification that repaired the Kupisch
`(4,3)` example is therefore unavailable for this pair.

## Minimal envelopes force a nonzero cross Hom

The minimal special `V`-envelopes of the four simples are

```text
0 → S_1 → M_3 → U_3 → 0,
0 → S_2 → S_2 → 0 → 0,
0 → S_3 → M_1 → U_1 → 0,
0 → S_4 → S_4 → 0 → 0.
```

The two nonidentity inclusions are minimal because
`End_A(M_1)=End_A(M_3)=k`: each length-three word has distinct
vertices, and commuting with its nonzero arrows forces an
endomorphism to be scalar. A scalar fixing the included nonzero
socle is the identity.

To distinguish module names from the indices of the criterion, put
`𝓜_1=M_3`, `𝓠_1=U_3`, `𝓜_3=M_1`, and `𝓠_3=U_1`.
Then

```text
Hom_A(𝓠_3,𝓜_1) = Hom_A(U_1,M_3) = k,
Hom_A(𝓠_1,𝓜_3) = Hom_A(U_3,M_1) = k.
```

The first generator is the top quotient `12→1` followed by the
socle inclusion `1→341`; the second is its index shift by two.
These are nonzero actual module maps. They do factor through
projectives:

```text
U_1 = rad²P_3 → P_3 → M_3,
U_3 = rad²P_1 → P_1 → M_1.
```

Thus stable Hom vanishing and the cotorsion orthogonality are
consistent with the failure of the actual Hom test.

## Arbitrary special preenvelopes cannot repair this

The following elementary comparison applies to each simple. Suppose
`e:S→M` is a minimal left `V`-approximation and `e':S→M'` is
another left `V`-approximation. There are maps `a:M→M'` and
`b:M'→M` such that `e'=ae` and `e=be'`. The endomorphism `ba`
fixes `e`, so it is invertible by minimality. Replacing `b` by
`(ba)⁻¹b`, we obtain `ba=id_M` while preserving `be'=e`.
Consequently

```text
M' ≅ M ⊕ N,       e' = (e,0).
```

If `e'` is special with cokernel `Q'∈C`, then
`Q'≅Q⊕N`. Since `N∈V` and `C` is summand-closed, it follows
that `N∈C∩V=add A`.

Therefore every special preenvelope of each simple contains its
displayed minimal envelope as a direct summand, in a way that also
splits the cokernel. For any choices at indices 1 and 3, the
nonzero spaces

```text
Hom_A(U_1,M_3),       Hom_A(U_3,M_1)
```

are direct summands of the corresponding obstruction Hom spaces.
Neither adding summands nor changing the special approximation data
can make all the required Hom groups vanish.

## Consequence and limitation

The finite criterion is not universal for a fixed complete hereditary
pair. The failure survives every permitted partition and every choice
of special envelope data for this example.

The same-core distinction is essential. Here `T=A`, so `|T|=4`
equals the number of simples, and `T⊗_kΛ` is projective and hence
good. Moreover, the other complete pair
`(proj A, mod A)` realizes `add T` and satisfies the elementary
criterion using identity inflations of the right approximations,
with all resulting `Q_j=0`.
Thus this obstruction does not rule out a strategy that changes the
base complete pair while preserving its core.

## Hom matrices for the two-sided correction test

The following data, constructed by `/root/ar_boundary`, are used in the
necessary condition proved by `/root/tensor_goodness` below. Neither
constructing-agent argument has been independently audited.

Special right `C`-approximations of the simples are

```text
0 → S_2 → U_1 → S_1 → 0,
0 → M_3 → P_2 → S_2 → 0,
0 → S_4 → U_3 → S_3 → 0,
0 → M_1 → P_4 → S_4 → 0.
```

Each kernel belongs to `V`, so the corresponding epimorphism is a
right `C`-approximation. Each domain is indecomposable, and the maps
are quotients onto their simple tops, so these approximations are
minimal.

Order the approximation domains and kernels as

```text
(C_1,C_2,C_3,C_4) = (12,2341,34,4123),
(V_1,V_2,V_3,V_4) = (2,341,4,123),
(P_1,P_2,P_3,P_4) = (1234,2341,3412,4123).
```

The symbolic uniserial Hom rule used below is: if `X` has top `i`
and length `r`, while `Y` has top `j` and length `s`, then, with
`t=(i−j mod 4)` chosen in `{0,1,2,3}`,

```text
dim_k Hom_A(X,Y) = 1  if max(0,s−r) ≤ t < s,
                  0  otherwise.
```

Indeed, `Y` has at most one vector at vertex `i`, in position `t`;
it is an allowable image of the top generator of `X` precisely when
the remaining length `s−t` is at most `r`.

With row and column orders as specified, the matrices are

```text
H_ij = dim Hom_A(C_i,V_j):

    [0 1 0 0]
H = [1 0 0 1]
    [0 0 0 1]
    [0 1 1 0]

F_ia = dim Hom_A(C_i,P_a):

    [0 1 1 0]
F = [1 1 1 1]
    [1 0 0 1]
    [1 1 1 1]

G_aj = dim Hom_A(P_a,V_j):

    [0 1 0 1]
G = [1 0 0 1]
    [0 1 0 1]
    [0 1 1 0].
```

Finally, `dim Hom_A(P_a,P_b)=1` for all `a,b`, so the projective
Hom matrix is the four-by-four all-ones matrix.

## Two-sided finite corrections

The following necessary condition and integer solution were constructed
by `/root/tensor_goodness`. They do not construct or exclude a complete pair.

Let (C,V) be a complete hereditary cotorsion pair in finite modules
over an Artin algebra A, with core add T. Fix a basic decomposition
T=T_1 plus ... plus T_m. For each simple S_i fix a minimal special
right C-approximation

    0 -> V_i -> C_i --p_i--> S_i -> 0.

Suppose L is a contravariantly finite resolving subcategory of finite
two-periodic A-complexes such that

    disks(C) subset L subset dw C.

This includes the intermediate categories considered in the finite
Hom/Ext criterion. No shift stability of L is assumed here.

### Normal form for every special stalk approximation

Take a special right L-approximation

    0 -> K_i -> E_i -> S_0(S_i) -> 0.

Because every disk on C belongs to L, disk adjunction and
Ext^1(L,K_i)=0 imply that both components of K_i belong to V.
Both components of E_i belong to C. In degree one the two components
coincide, so they belong to add T.

In degree zero, E_i^0 -> S_i is a special right C-approximation.
Minimality of p_i allows us to split it as (p_i,0):

    E_i^0 = C_i plus T_i^0,       K_i^0 = V_i plus T_i^0,
    E_i^1 = K_i^1 = T_i^1,       T_i^0,T_i^1 in add T.             (1)

For completeness, p_i and E_i^0 -> S_i factor through one another.
Their composite on C_i fixes p_i, so it is invertible by right
minimality. This splits C_i off E_i^0 compatibly with the maps.
The remaining summand lies in C as a summand of E_i^0 and in V
as a summand of K_i^0, hence belongs to add T.

Write i_i:V_i plus T_i^0 -> C_i plus T_i^0 for the kernel inclusion.
Every possible differential is described by maps

    a_i:C_i plus T_i^0 -> T_i^1,
    b_i:T_i^1 -> V_i plus T_i^0,

with

    b_i a_i=0,       a_i i_i b_i=0.

The differential of E_i is a_i in one direction and i_i b_i in the
other. The differential of K_i is a_i i_i and b_i. These equations
are simply the two square-zero equations, using monicity of i_i.
Thus allowing both differentials nonzero is a finite matrix problem,
but their source and target modules have the restricted form (1).

### A necessary integer matrix equation

Let length mean length over the commutative Artin base ring. Define

    H_ij = length Hom_A(C_i,V_j),
    A_ia = length Hom_A(C_i,T_a),
    B_aj = length Hom_A(T_a,V_j),
    E_ab = length Hom_A(T_a,T_b).

Write Z_ia for the multiplicity of T_a in T_i^0 minus its multiplicity
in T_i^1.

The hereditary cotorsion pair associated with L gives
Ext^r(E_i,K_j)=0 for all r>0. Since E_i has components in C and K_j
has components in V, these groups are the two-periodic homotopy
groups in the appropriate shifts. In particular the two cohomology
groups of Hom_A(E_i,K_j) vanish. The alternating sum of lengths
of its two terms is consequently zero.

Expanding using (1) gives the integer matrix equation

    H + A Z^t + Z B + Z E Z^t = 0.                               (2)

Both parity vanishings follow from Ext^1 and Ext^2. No shift stability
of L was used. Equation (2) is independent of the choices of a_i,b_i,
so any finite correction of this form must solve it first.

The equation is only necessary. Neither its solvability nor radical
nilpotence in an endomorphism algebra constructs square-zero maps
or makes their Hom complexes exact.

### Four-cycle calculation: the test does not exclude a lift

For the self-injective four-cycle algebra of Loewy length four,
`/root/ar_boundary` supplied the pair, the minimal approximation
data, and the following Hom matrices. The pair and its Hom matrices were established above.

The orders are

    C=(12,2341,34,4123),
    V=(2,341,4,123),
    T=(1234,2341,3412,4123).

Here strings denote uniserial composition series from top to socle.
The matrices supplied by that constructing agent are

    H = [0 1 0 0]       A = [0 1 1 0]
        [1 0 0 1]           [1 1 1 1]
        [0 0 0 1]           [1 0 0 1]
        [0 1 1 0]           [1 1 1 1]

    B = [0 1 0 1]       E = the 4 by 4 all-ones matrix.
        [1 0 0 1]
        [0 1 0 1]
        [0 1 1 0]

The integer matrix

    Z = [ 0 -1  1 -1]
        [ 0  0 -1  1]
        [-1  0  0  0]
        [ 0  1 -1  0]

satisfies (2), by direct integer multiplication. Its rows can be
realized by nonnegative source and target multiplicities as

    E_1^0=12 plus P_3,       E_1^1=P_2 plus P_4,
    E_2^0=P_2 plus P_4,      E_2^1=P_3,
    E_3^0=34,               E_3^1=P_1,
    E_4^0=P_4 plus P_2,      E_4^1=P_3.

These are only candidate components. Differentials making all the
required Hom complexes exact have not been constructed.

Thus the example refutes the automatic finite tests of the earlier
criterion, as established by `/root/ar_boundary`, but the stronger
Euler test does not exclude arbitrary two-sided corrections.
The full question of a finite complete pair with the required core
remains unresolved by this calculation.

## Canonical implications

The [finite periodic criterion](2026-10-21-000133-finite-hom-criterion-for-periodic-ascent.md)
is not universal for a fixed complete hereditary pair, even after all its
permitted choices. Claim 21 retains its sufficient scope with this sharper
boundary. Neither this example nor the Euler equation refutes goodness ascent.
