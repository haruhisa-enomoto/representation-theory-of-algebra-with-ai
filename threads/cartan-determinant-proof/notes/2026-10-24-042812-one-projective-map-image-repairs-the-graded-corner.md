# One missing image repairs the fixed graded corner

Date: 2026-10-24T04:28:12+09:00
Agent: /root/graded_realization; recorded by /root
Status: verified-computationally over GF(2), for this one fifteen-object
category; proved/agent for scalar extension and the explanation using the
two presentations. No independent proof audit or owner check.

Adjoining the single missing image H=(2,2,1,0) to the certified fourteen-object
category repairs its graded projective corner: the new corner has global
dimension four, with simple projective dimensions 1,2,3,4. Its graded Cartan
determinant is one. This is an actual finite-global-dimension calculation;
it is not inferred from the determinant.

The result concerns the fixed algebra and category below. It does not give
a universal finite-closure theorem or a full CDC proof.

## Source and selective enlargement

Over k=GF(2), set R=k<x,y>/(x²,y³,yx−xy²). Let A be QPA's ADR algebra
End_R(R⊕R/J³⊕R/J²⊕R/J)^op, and use right A-modules. Its projectives are

```text
P0=(6,5,3,1), P1=(5,5,3,1), P2=(4,4,3,1), P3=(2,2,2,1).
```

Write Ki=ΩSi. The preceding certificate uses the basic generator

```text
M14=P0+P1+P2+P3+S0+S1+K1+S2+K2+S3+K3+L1100+L2100+L1010.
```

The last three modules are the selected images of radical-basis maps
numbered 2,3 in End(K2) and 0 in End(K3), using zero-based indices. Their
dimension vectors are (1,1,0,0), (2,1,0,0), and (1,0,1,0). The previous
corner is infinite-global-dimensional: its right-opposite modules U,V
satisfy ΩU=U⊕V and ΩV=U; see the [singular-corner note](2026-10-24-042529-a-fibonacci-syzygy-system-and-its-missing-source-image.md) and its certificate.

The lift f:P2→P3 of the arrow defining U has the QPA vertex matrices

```text
[[0,1],[1,0],[0,0],[0,0]],
[[1,0],[0,1],[0,0],[0,0]],
[[0,1],[0,0],[0,0]],
[[0]].
```

Put H=image(f). QPA certifies dimvec H=(2,2,1,0), End_A(H)=GF(2), and
0→P3→P2→H→0. Thus H is a missing indecomposable brick of projective
dimension one. Set M15=M14⊕H. No other object is added.

Let Γ15=End_A(M15)^op and B15=e gr_rad(Γ15)e, where e selects the original
four projectives. The End algebra has dimension 273 and radical dimension
258; all fifteen residue endomorphism algebras have dimension one. The
radical-power dimensions are

```text
273,258,231,199,165,131,99,73,50,31,18,9,4,1,0.
```

All fifteen dimensions of diagonal rad/rad² are zero. The ordinary corner
still has dimension 48 and the original Cartan matrix.

## Presentation and the repaired product

The regular matrix algebra of D15=B15^op has the following supported QPA
bound-quiver presentation. The vertices v1,v2,v3,v4 correspond to the old
projective labels P3,P2,P1,P0. Products are written in traversal order.

```text
a1,a2 : v1→v2,    a3 : v2→v1,
a4 : v2→v3,       a5 : v2→v4,
a6 : v3→v2,       a7 : v3→v4,       a8 : v4→v3.
```

Writing b=a5a8a6, the relations are

```text
a1a3, a2a3, a2a4, a2a5, a4a6, a4a7, a7a8, a3a1+b.
```

In characteristic two the final relation says a3a1=b. By comparison, the
previous corner had a3a1=0, a1b=0, ba3=0, and b²=0. The latter three
relations follow from the new relation and a1a3=0, but a3a1 itself is now
nonzero. This is exactly the product whose original A-module lift was
nonzero and whose former principal symbol vanished.
The presentation map also records the grading change: a1 now has degree
three, while a3 has degree two and b has degree five. Thus the restored
relation is homogeneous. Previously a1 had degree two and the nonzero
source composite had been lost in the degree-four quotient.

The presentation explains the disappearance of the earlier syzygy system.
Previously the kernel of e_v2D→a1D was the direct sum a3D⊕bD. In D15,
bD is contained in a3D. Moreover, left multiplication by a3 identifies
e_v1D15 with a3D15: the seven nonzero paths

```text
e_v1, a1, a2, a1a4, a1a5, a1a5a8, a1a5a8a7
```

map to the distinct normal paths a3,b,a3a2,ba4,ba5,ba5a8,ba5a8a7.
Thus a3D15 is projective, and the former kernel recursion is replaced by
a projective kernel. The full simple-resolution certificate below establishes
finite global dimension without relying on this explanatory observation.

## Actual minimal simple resolutions

Write Qi for the indecomposable B15-projective with the original label Pi,
and Ti for its simple top. QPA's exact minimal covers give the following
projective terms, starting at degree zero. The last displayed term maps
injectively, and the next term is zero.

| Simple | Degree 0 | Degree 1 | Degree 2 | Degree 3 | Degree 4 | pd |
| --- | --- | --- | --- | --- | --- | ---: |
| T0 | Q0 | Q1 | 0 | 0 | 0 | 1 |
| T1 | Q1 | Q0+Q2 | Q1 | 0 | 0 | 2 |
| T2 | Q2 | Q0+Q1+Q3 | Q0+2Q2 | Q1 | 0 | 3 |
| T3 | Q3 | 2Q2 | Q0+Q1+2Q3 | Q0+2Q2 | Q1 | 4 |

Each cover source is checked projective, each cover is checked surjective,
and equality of its top with the target top verifies minimality. For every
nonzero kernel, the QPA kernel inclusion and cover pass the short-exact
sequence check. At each zero-kernel endpoint, the cover is checked to be an
isomorphism and its two-term complex is checked to have zero homology in
both degrees. The initial depth-eight bound suffices; it is not extended.
Consequently gldim B15=4.

The zero-kernel endpoint uses a documented API workaround. In qpa-rust
0.2.1, `short_exact_sequence_with` rejects this boundary even for the cover
of a projective over GF(2)(1→2), although the cover is an isomorphism and its
two-term complex is exact. The small isolation used the projective of dimension vector (1,1).
No failed nonzero-kernel check is suppressed and no engine is modified.

The exact graded Cartan matrix is

```text
[1+t³+t⁵+t⁸+t¹⁰+t¹³, t²+t⁴+t⁷+t⁹+t¹², t²+t⁵+t⁷+t¹⁰, t⁵+t⁸]
[t+t⁵+t⁶+t¹⁰+t¹¹,    1+t⁴+t⁵+t⁹+t¹⁰,  t²+t³+t⁷+t⁸,  t⁵+t⁶]
[t³+t⁸+t¹⁰,           t²+t⁷+t⁹,          1+t⁵+t⁷,       t³+t⁵]
[t⁵,                   t⁴,                t²,              1].
```

The verifier checks C(0)=I, C(1)=C(A) in the established transpose
convention, and det C(t)=1 exactly over Z[t].

## Scalar extension

The same fixed repair works after extension from GF(2) to any field K of
characteristic two. This deduction is by /root, using the recorded
computational inputs. All fifteen source endomorphism residue algebras
are GF(2), so Gamma15/rad Gamma15 is the split algebra GF(2)^15.
Finite-dimensional Hom spaces commute with scalar extension, and this
split semisimple quotient gives

```text
rad(Gamma15 tensor K) = (rad Gamma15) tensor K.
```

Thus the categorical corner after extending the fifteen modules is
B15 tensor K. Flat scalar extension preserves the certified projective
resolutions, and their minimality is preserved because the differentials
remain radical maps. The four nonzero terminal projectives remain nonzero.
Consequently the simple projective dimensions are still 1,2,3,4 and the
corner still has global dimension four. This extends only the displayed
example, not every algebra over K.

## Evidence and canonical implications

The [full computation manifest](../../../results/cartan-determinant-proof/h15-repair.md)
records the standalone program, exact regeneration command, local certificate,
versions, resource limits, and checks of all four finite resolutions. It
reconstructs the fifteen objects directly and needs no prior scratch output.

The first missing image extracted from the actual singular syzygy system
repairs this fixed corner. This is a positive finite example of replacing a
failed grading by another categorical radical grading. It preserves the
Cartan matrix and restores finite global dimension without asserting
preservation of all original module labels. There is no universal rule here
for choosing such images or proving that repeated repairs terminate.
