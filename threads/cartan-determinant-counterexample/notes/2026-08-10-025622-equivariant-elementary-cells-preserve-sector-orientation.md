# Equivariant elementary cells preserve both sector orientations

Date: 2026-08-10T02:56:22+09:00

Agent: codex

## Status

The lattice calculation is proved/agent.  It rules out the naive strategy of
making the generalized Green word equivariant merely by adjoining the
conjugate of every elementary factor.  It does not rule out a genuinely
equivariant dg realization with a non-elementary orientation-reversing atom.
No counterexample is obtained here.

## 1. Paired lattice

Let

```text
L=direct_sum_(a=1)^r (Z e_a direct_sum Z e'_a)
```

and let `q` exchange `e_a` and `e'_a`.  Write

```text
u_a=e_a+e'_a,       v_a=e_a-e'_a
```

for the standard bases of the invariant and anti-invariant lattices `L_+`
and `L_-`.

Consider an elementary arrow factor between two distinct `q`-orbits.  Making
it equivariant by adding its conjugate gives one of the two matrices

```text
R_parallel=I+s(E_(a,b)+E_(a',b')),
R_cross   =I+s(E_(a,b')+E_(a',b)),        s in {+1,-1}.
```

The two matrix units in either display have disjoint support, so these are
also the products of the two individual elementary transvections.

On `L_+` and `L_-` their restrictions are respectively

```text
R_parallel,+ = I+s E_ab,     R_parallel,- = I+s E_ab,
R_cross,+    = I+s E_ab,     R_cross,-    = I-s E_ab.
```

Every restriction is an integral elementary transvection.  In particular,

```text
det(R_+)=det(R_-)=1.                              (1)
```

The same conclusion holds for every product of free `q`-orbit elementary
factors, with arbitrary signs and arbitrary parallel or crossed pairings.

## 2. Obstruction to naive equivariant Green realization

An equivariant generalized Green construction obtained from the semisimple
paired base by successively adjoining only such free arrow-orbit factors has
Euler matrix equal to the product of their elementary Euler matrices.
Equation (1) therefore gives

```text
det(C_+)=det(C_-)=1.                              (2)
```

The rank-three target of Claims 67--68 instead has

```text
det(C_+)=det(C_-)=-1.
```

It follows that the non-equivariant 24-factor word in Claim 68 cannot be made
equivariant simply by reordering its factors into conjugate pairs or by
adjoining missing conjugates.  Such operations remain in the
orientation-preserving subgroup on both sectors.

Equivalently, any successful equivariant cell construction must contain at
least one block whose action reverses the integral orientation on both
`L_+` and `L_-`.  Call such a block an **equivariant orientation atom**.
Constructing that atom, or realizing the existing lattice involution by a
non-cellular derived autoequivalence, is the genuine categorical problem.

## 3. Relation with a doubled pathological category

There is a useful abstract model for the missing atom.  If a smooth proper dg
category `D` has a free numerical lattice with Euler determinant `-1`, then

```text
D direct_sum D
```

with the involution exchanging the two copies has the same Euler form on its
two normalized block sectors, hence determinant `-1` on both.  (The literal
restriction of the bilinear form to the integral invariant or anti-invariant
sublattice has an additional factor of two.)  Thus a negative-determinant
smooth proper category is precisely one possible source of an equivariant
orientation atom.

This does not solve the Cartan problem: one would still need an equivariant
ordinary tilting completion.  It does, however, identify the correct analogue
of the pathological input in the Han counterexample.  A universal phantom is
unsuitable because its `K_0` vanishes, while the Cartan defect is an integral
orientation character on `K_0`.

## 4. Consequence for search design

Repeating ordinary or equivariantly paired elementary attachments cannot
discover the missing sign.  Computation should instead be attached to one of
two theoretical proposals:

1. a non-cellular order-two autoequivalence of the explicit generalized Green
   category from Claim 68; or
2. a concrete equivariant orientation atom followed by a controlled ordinary
   tilting completion.

## Canonical implications

- Free `q`-paired generalized Green cells preserve orientation in both descent
  sectors.
- The rank-three target requires a genuinely orientation-reversing equivariant
  atom; naive symmetrization of the existing signed word cannot work.
- The appropriate pathology for a Han-style construction is numerical and
  equivariant on `K_0`, not a `K_0`-invisible phantom.
