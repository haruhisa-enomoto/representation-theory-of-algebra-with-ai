# Completion of the split-basic Keller campaign

Date: 2026-08-31T08:55:11+09:00
Agent: codex

## Scope and verdict

Let `k` be a field, let `Lambda` be a finite-dimensional split basic
`k`-algebra, and choose a Wedderburn complement

```text
Lambda=E direct-sum J,       E=k^r,       J=rad(Lambda).
```

Put `A=Lambda^op`, so left `Lambda`-modules are Keller's right `A`-modules.
This note completes the approved campaign at status `proved/agent`: for
arbitrary radical multiplication on `J`, there is an isomorphism

```text
C_sg,L(A,A) ~= C(S_dg(A),S_dg(A))
```

in `Ho(B_infinity)` whose map on cohomology is Keller's specified canonical
map `Phi_A`.

The proof is assembled below only after rechecking the two possible points of
circularity: the twisted linear coefficient is a quasi-isomorphism before
canonicality is invoked, and the split relative-to-absolute zigzag induces the
identity on singular Ext.  Split nonbasic algebras, nonsplit descent, and
Keller's broader noetherian scope are not asserted here.

## 1. The relative comparison is noncircular

Let `mu:J tensor_E J -> J` be the actual multiplication, and let `L_mu` be
the CKWW dg Leavitt algebra.  Primitive twisting of the Chen--Li--Wang
square-zero comparison gives a well-defined `B_infinity` morphism

```text
F^mu:C_sg,R,E(Lambda,Lambda)^opp -> C_E(L_mu,L_mu).       (1.1)
```

The correction forced by nonzero `mu` is the connection on the small
two-term Leavitt bimodule `P_mu`.  If `u` is its suspended cell and
`(m_i,f_i)` is a left dual basis of `J`, then

```text
nabla(u)=sum_i f_i u partial_-(m_i).                      (1.2)
```

The preceding campaign notes prove the following facts.

1. The unchanged map `pi:Bar_E(L_mu)->P_mu`, whose arity-one component is
   the universal derivation, is a surjective dg quasi-isomorphism.
2. `P_mu` is the two-sided base change of the standard relative semi-free
   bimodule resolution of the conilpotent cobar algebra
   `T_E(J^vee)` through CKWW's derived localization.  Hence it is a finite
   relative semi-free, and therefore dg-projective, `L_mu`-bimodule
   resolution.
3. Consequently `pi` admits a dg section and deformation-retract homotopy,
   so

   ```text
   pi^*:Hom_(L_mu^e)(P_mu,L_mu)
         -> Hom_(L_mu^e)(Bar_E(L_mu),L_mu)                (1.3)
   ```

   is a homotopy equivalence.

As graded modules, evaluation on the two cells identifies

```text
Hom_(L_mu^e)(P_mu,L_mu)=Z_E(L_mu) direct-sum s^(-1)Z_E(L_mu)=W.
```

The parallel-word map

```text
rho:C_sg,R,E(Lambda,Lambda)^opp -> W                      (1.4)
```

is the same graded isomorphism as in the square-zero comparison.  Primitive
twisting gives

```text
F_1^mu=pi^* rho                                           (1.5)
```

as a graded map and makes the left side a cochain map.  Since `pi` is
surjective, `pi^*` is injective on cochains.  Applying this injectivity to
the failure of `rho` to commute with the two differentials shows that the
failure is zero.  Thus `rho` is a chain isomorphism for the corrected small
differential.  Equations (1.3)--(1.5) prove directly that `F_1^mu` is a
quasi-isomorphism.  No invertibility statement about `Phi_A` is used in this
argument.

## 2. Audit of the canonical-action component

For completeness, the component calculation from the preceding note can be
formulated without identifying two full bar representatives.

Represent a relative singular cochain at a finite form stage by

```text
f:(sJ)^tensor(m+p) -> (sJ)^tensor p tensor_E Lambda.
```

Its action on a complex `X` of left `Lambda`-modules is the map obtained by
tensoring the output of `f` with `X`.  For a cocycle representing a singular
bimodule morphism, this is the derived tensor action used in Keller's
functor `H`.  Passing to the singular quotient and restricting to the CKWW
generator `E` therefore computes the restriction of Keller's class.

The two cells of `P_mu` compute exactly the two pieces of that restricted
class:

- the degree-zero cell records the object component at `E`;
- the suspended cell records the homotopy needed for naturality across the
  noncommutative-form stabilization inverted in the singular Yoneda
  category.

This description follows from the base-changed universal-one-form
resolution, not from an analogy with the square-zero bar retract.  More
explicitly, CKWW represent the inverse of stabilization using
`C_X=Cone(i_X)` and the degree `-1` map

```text
kappa_X(a tensor x,0)=s overline(a) tensor x,
delta(kappa_X)=pr-theta_X(m_X,0).                         (2.1)
```

Its external part is

```text
delta_ex(kappa_X)
 (s overline(alpha) tensor (a tensor x,0))
   =-s overline(alpha) tensor ax.                         (2.2)
```

The formulas hold for an arbitrary extension `E->Lambda`; actual radical
multiplication is already present in the action and differential.

At `X=E`, CKWW's tensor--Hom identification sends stabilization to the
Casimir insertion and identifies `End_SY(E)` with `L_mu^op`.  If a basis
cochain has corresponding Leavitt word `w`, then:

- an `E`-output cochain has object value `w` and zero suspended-cell value;
- a `J`-output cochain has object value zero, while (2.2) gives

  ```text
  D(alpha)=-alpha u |-> -alpha w                         (2.3)
  ```

  for every primal radical generator `alpha`.

The second line determines the suspended-cell value.  Indeed,

```text
sum_i f_i D(m_i)=-sum_i f_i m_i u=-u,
```

and applying (2.3) plus the Casimir relation gives `u |-> w`.  These are
precisely the two values prescribed by `rho`.  The `E`- and `J`-output
cochains span every form stage, and the CKWW Casimir formula is the same
formula that identifies successive stabilization stages.  Thus the equality
holds on the colimit.

This calculation determines the morphism represented on the cofibrant
resolution `P_mu`.  Precomposition with `pi` changes only its representative,
not its derived class.  It follows that

```text
H(F_1^mu)=Phi_A                                             (2.4)
```

after the fixed opposite reversal and the CKWW dg Morita equivalence.  The
argument does not assert equality between the direct action cochain and
`F_1^mu` as maps on the full bar resolution; the deformation-retract
homotopy is exactly what makes such an equality unnecessary.

## 3. Fresh audit of split normalization

Let `B` be a finite-dimensional algebra and let `E_0,E_1` be split
semisimple subalgebras.  Put

```text
Gamma=[ B  B ]       and       S=E_0 direct-sum E_1.
      [ 0  B ]
```

The two diagonal restrictions give strict `B_infinity` morphisms from the
`S`-relative right singular complex of `Gamma` to the two relative right
singular complexes of `B`.  A fresh check of the recorded proof gives the
following.

1. An `S`-balanced word is left-diagonal, right-diagonal, or crosses the
   upper-right regular bimodule `U={}_B B_B` exactly once.  This decomposes
   the middle cochain complex into two diagonal columns and one suspended
   mixed column.
2. The mixed undeleted bar complex

   ```text
   tilde-Bar_E0(B) tensor_B sU tensor_B tilde-Bar_E1(B)
   ```

   is acyclic before deletion and becomes a projective `B`-bimodule
   resolution of `U` after deletion.  Genuine mixed terms are induced from
   the semisimple algebra `E_0 tensor E_1^op`; boundary terms are projective
   because the `E_i` are separable and `U` is projective on both sides.
3. The explicit mixed-form cokernel and stabilization identify the
   cohomology of the mixed singular column with

   ```text
   Hom_Dsg(B^e)(U,Sigma^*U).
   ```

   The stabilization defect of the right diagonal section is exactly
   cancelled by the corresponding defect of its mixed lifting; hence the
   stagewise short exact sequences really pass to the colimit.
4. Since `U=B`, the connecting map in the resulting long exact sequence is

   ```text
   (-id,id):HH_sg^*(B) direct-sum HH_sg^*(B) -> HH_sg^*(B).
   ```

   It is surjective, and the image of the middle cohomology in the two
   diagonal groups is the diagonal graph.  Projection to either factor is
   therefore an isomorphism.
5. Restriction preserves ordered cups and braces term by term.  Both maps
   are strict `B_infinity` quasi-isomorphisms, and the diagonal-graph
   description proves that both induce the canonical identity on singular
   Ext.

Taking `E_0=E` and `E_1=k1_B` gives, in `Ho(B_infinity)`, a canonical
relative-to-absolute isomorphism

```text
C_sg,R,E(B,B) ~= C_sg,R(B,B)                              (3.1)
```

inducing the identity on singular Ext.  This is the homotopy-coherent
replacement for the false strict separability-section comparison.

## 4. Target normalization and the sink guard

For a dg algebra `D` containing a split semisimple degree-zero subalgebra
`E'`, the quotient from the absolute normalized bar resolution to the
`E'`-relative normalized bar resolution is a homotopy equivalence of dg
bimodule resolutions.  Precomposition gives a strict `B_infinity`
quasi-isomorphism

```text
C_E'(D,D) -> C(D,D).                                     (4.1)
```

The ordinary separability contraction commutes with the internal dg
differential because `E'` is closed and concentrated in degree zero.

There is one edge case hidden by the notation `C_E(L_mu)`.  If the radical
quiver has sinks, successive sink deletion kills some primitive idempotents,
so the structural map `E->L_mu` need not be injective.  Let

```text
E_L=im(E->L_mu)=E/ker(E->L_mu).
```

Then `E_L` is again a product of copies of `k`, the `E`-actions on `L_mu`
factor through `E_L`, and the normalized relative bar and cochain complexes
over `E` are canonically those over `E_L`.  Apply (4.1) to `E_L`.  If every
vertex is deleted, `L_mu=0`; both the dg singularity category and the
relevant complexes are acyclic, so the same conclusion holds.

## 5. Assembly and identification of the map

Apply (3.1) to `B=Lambda`, then use the standard left--right/opposite
`B_infinity` identification.  Combine it with (1.1), (4.1), CKWW's dg
Morita equivalence, and ordinary Hochschild Morita invariance.  In
`Ho(B_infinity)` this gives the zigzag/composite

```text
C_sg,L(A,A)
  ~= C_sg,R(Lambda,Lambda)^opp
  ~= C_sg,R,E(Lambda,Lambda)^opp
  --F^mu--> C_E(L_mu,L_mu)
  ~= C(L_mu,L_mu)
  ~= C(S_dg(A),S_dg(A)).                                 (5.1)
```

Every arrow in (5.1) has now been checked at the required level:

- the first is the explicit left--right word reversal;
- source normalization induces the identity on singular Ext by Section 3;
- `F^mu` is a `B_infinity` quasi-isomorphism by Section 1 and induces
  Keller's action by Section 2;
- target normalization represents the same derived Hochschild class; and
- the final arrow is the Hochschild comparison attached to the CKWW compact
  generator/dg Morita equivalence.

The two opposite operations cancel: CKWW first gives
`End_SY(E)=L_mu^op`, while left `Lambda`-modules are right
`A=Lambda^op`-modules and Hochschild word reversal replaces the remaining
opposite.  Therefore the map induced by (5.1), rather than merely an
unspecified graded-algebra isomorphism, is exactly `Phi_A`.

This proves the campaign target for every finite-dimensional split basic
algebra over every field and for arbitrary radical multiplication.

## 6. Boundary and literature check

The proof uses splitness at two exact places: the basis-level
Chen--Li--Wang comparison over `E=k^r`, and the split triangular
normalization.  It does not provide descent for a nonsplit separable quotient
or a Morita extension to split nonbasic algebras with nonzero radical
multiplication.

A current check did not find an earlier source proving this exact scope.
The local catalog contains the 2025 Memoirs version of Chen--Li--Wang only
through its arXiv source; its theorem remains the radical-square-zero case
and its closure under one-point (co)extensions and singular equivalences with
levels.  CKWW provide the arbitrary-multiplication dg Leavitt model but state
the bounded bimodule resolution as an expectation rather than construct this
`B_infinity` comparison.  A forward-citation query for Keller's paper
completed through both Semantic Scholar and OpenAlex (31 deduplicated
results).  Review of the plausible mathematical leads, together with focused
current search, found only the known special cases; a 2024 workshop account
still presents the general statement as a conjecture.  No scholarly graph is
exhaustive, so this is not claimed as a novelty proof.

## Source locators

- Keller, arXiv:1809.05121v10, TeX lines 627--664: the derived bimodule
  action, quotient, and definition of `Phi`.
- Chen--Li--Wang, arXiv:2007.06895v3, TeX lines 1387--1404 and
  1466--1485: Hochschild dg Morita invariance and ordinary relative
  normalization; lines 2552--3060: the triangular mixed-column proof and
  the stabilization defect.
- CKWW, arXiv:2109.11278v3, TeX lines 1378--1465: noncommutative forms and
  the cone homotopy; lines 1604--1711: `End_SY(E)=L_mu^op`; lines
  1762--1788: the dg Leavitt model of the singularity category; lines
  2143--2228: derived localization.
- Braun--Chuang--Lazarev, arXiv:1505.01146v3, TeX lines 1066--1075:
  derived Cohn localization is a homological epimorphism.
- [Corrected general dg Leavitt resolution](2026-08-31-083206-general-corrected-dg-leavitt-resolution.md).
- [Semi-free realization and reverse contraction](2026-08-31-084137-semifree-dg-leavitt-resolution.md).
- [Canonical action on the corrected resolution](2026-08-31-084520-canonical-action-on-corrected-resolution.md).
- [Triangular normalization proof](2026-08-07-215444-separable-triangular-normalization-and-proof.md).

## Canonical implications

- The approved split-basic arbitrary-radical campaign is complete with a
  positive `proved/agent` result.
- A new catalog claim records the exact strong theorem.  Claims 2, 4, and 5
  remain useful as its independently reusable inputs; claim 1 remains useful
  because it covers split nonbasic algebras in the radical-square-zero case.
- The circulation manuscript is still outside this campaign and remains
  unrepaired.  Its old deformation paragraph must be replaced by the
  corrected semi-free-resolution argument before circulation.
