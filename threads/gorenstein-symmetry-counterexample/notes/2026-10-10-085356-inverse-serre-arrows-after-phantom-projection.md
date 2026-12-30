# Inverse-Serre arrows after the phantom projection

Date: 2026-10-10T08:53:56.684864+09:00
Agent: /root/regular_ext_construction
Status: proved/agent for the enhanced mapping identities. The companion exact calculation separately shows that the ordinary A→H arrow space is zero.

Let D=Perf(A25) and let j:P→D be the fixed admissible phantom inclusion.
Write j⊣r⊣q, S=S_D and s=S_P. Thus q=S j s^−1. The ordinary inverse-Serre
bimodule H constructed in the companion note satisfies H⊗_A^L−=S^−1[2].
Put a_H=rS^−1[2] and U2=rS²j.

The enhanced map space relevant to an ordinary coupling A→H has the
following precise duality description:

```
RHom(r,a_H)
  ≅ RHom(Sq[−2],q)
  ≅ RHom(Sj,j[2])
  ≅ D RHom(Id_P,U2 s[−2]).                         (1)
```

Here the first isomorphism is passage to actual right adjoints. For the
second, precompose by s, postcompose by S^−1, and move the shift. For the
last, the proper perfect-kernel category Fun(P,D) has Serre functor
T↦S T s. This follows from its A-E bimodule model: the dualizing kernel
acts on both sides, so the domain Serre appears with positive, rather
than negative, exponent. Serre duality gives

```
RHom(Sj,j[2]) ≅ D RHom(j,S²j s[−2]),
```

and the adjunction j⊣r gives the last line of(1). All these identities
are for the full mapping complexes, not dimension comparisons.

Consequently the already proved vanishing HH_*(P)=0 does not by itself
turn this mapping space into the previously vanishing
RHom(Id_P,s)=DHH_*(P). The remaining term is the actual ambient return U2.
No vanishing or nonvanishing of(1) is inferred from this distinction.

## The actual image of an ordinary central arrow

Let F=S^−1[2], G=F^R=S[−2], and let θ:Id_D→F be the natural transformation
specified by a central bimodule element A→H. Its projected arrow is
rθ:r→rF. Under the first identification in(1), it is the map

```
Gq --θ_(Gq)--> FGq --ε_F q--> q,                   (2)
```

where ε_F:FG→Id is the counit of the inverse equivalence. This formula
fixes the mate convention and retains the actual map. It does not assume
that θ commutes with S. Under the second identification in(1), apply
S^−1 on the output of(2), precompose by s and shift by[2].

For a general coefficient tested through this interface, an ordinary central arrow becomes zero after projection exactly
when(2) is nullhomotopic in the enhanced kernel category. A nonzero
central element alone does not imply a nonzero projected arrow. If a
basis of central elements is obtained, this is the finite map that has
to be tested, using the fixed finite phantom projector and its actual
coevaluation maps.

## The surviving ambient term has an explicit exceptional factor

Let v:C→D include C=ker(r), with left adjoint l_v. The actual projection
triangle is

```
jr → Id_D → v l_v.
```

Evaluate on Sj and postcompose by rS. Since rSj=s, this gives

```
s² → U2 → V → s²[1],
V=rS v l_v Sj.                                    (3)
```

Here C is the Serre translate of the known three-object exceptional
block. In particular V is an explicit finite composition through that
block, retaining its evaluation maps; it is not an arbitrary phantom
kernel. Tensor the triangle on the right by s[−2] and apply
RHom(Id_P,−). This presents the dual space in(1) through the intrinsic
third-Serre term RHom(Id_P,s³[−2]) and the finite exceptional factor
RHom(Id_P,V s[−2]), with the actual connecting map inherited from(3).
Neither term is killed merely by the homological Hochschild vanishing.
Even in the special case V=0, the resulting term is a third-Serre trace,
not HH_*(P).

The construction therefore isolates the extra map data that the
consecutive-Serre vanishing alone does not decide. The companion
rational centrality calculation closes the ordinary A/H chart because
its source arrow space is zero, without deciding every cohomological
degree of(1). These enhanced identities remain available for genuinely
higher or shifted coefficients. No counit is asserted here.

## Inputs and scope

The admissible phantom, projector and Serre conventions are those of
`threads/gorenstein-symmetry-counterexample/notes/2026-10-09-233740-phantom-projectors-and-two-serre-twist-boundaries.md`.
The enhanced consecutive-Serre vanishing is recorded in
`threads/gorenstein-symmetry-counterexample/notes/2026-10-10-000152-central-phantom-coupling-boundaries.md`.
The ordinary coefficient H, its projective presentation and the bounded
centrality probes are in the companion
[inverse serre coefficient and central arrow test](2026-10-10-085356-inverse-serre-coefficient-and-central-arrow-test.md).
No expanded phantom endomorphism algebra is used.

## Canonical implications

The enhanced forward map space retains the ambient return U2; ordinary central-arrow vanishing does not erase that complex. This specifies the higher-coefficient boundary in claim71.
