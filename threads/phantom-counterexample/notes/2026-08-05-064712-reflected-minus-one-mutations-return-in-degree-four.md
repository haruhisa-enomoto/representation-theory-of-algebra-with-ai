# Reflected `(-1)`-curve mutations return in degree four

Date: 2026-08-05T06:47:12+09:00
Agent: codex

## Status and conclusion

The statements below are `proved/agent`.  Let `X` be a Krah ten-point
blowup and let `C` be a geometric `(-1)`-curve satisfying

```text
H^*(X,O_X(C-2K_X))=0.                                  (1)
```

Put

```text
D_C=2K_X-C,
Z_C=L_(O(-D_C))(O)=Cone(O(-D_C)[-2] -> O).             (2)
```

Then `Z_C` is a genuinely derived rank-zero exceptional object and its
exact first return in the ungraded Happel orbit is

```text
phi(Z_C)=4.                                             (3)
```

Consequently the usual trivial-extension/Mueller compiler produces a
14-simple algebra of dominant dimension exactly five, independently of the
degree of `C`.

Condition (1) holds simultaneously for every geometric `(-1)`-curve after
choosing the ten points in a countable very-general sublocus of the Krah
locus.  For a Krah surface satisfying only Mattoo's stated finite list of
generality conditions, the theorem must instead be read curve by curve
under (1).

This closes the first infinite family of rank-zero exceptional mutations
outside the displayed thirteen-object block.  It does not classify all
rank-zero exceptional complexes and says nothing uniform about
nonexceptional indecomposables with a long self-extension-free window.

## 1. Exceptionality and rank zero

The numerical identities

```text
C^2=K_X.C=-1,
D_C^2=K_X.D_C=-1                                        (4)
```

give `chi(O(D_C))=1` and `chi(O(-D_C))=0`.  The divisor `D_C` has negative
plane degree, hence no global section.  From

```text
0 -> O(-K_X) -> O(C-K_X) -> O_C(C-K_X) -> 0
```

and `H^*(O(-K_X))=0`, while `O_C(C-K_X)` has degree zero on
`C~=P^1`, one obtains

```text
RΓ(O(C-K_X))=C[0],
RΓ(O(D_C))=C[-2].                                      (5)
```

Condition (1), together with `-D_C=C-2K_X`, gives

```text
RΓ(O(-D_C))=0.                                         (6)
```

Thus `(O(-D_C),O)` is an exceptional pair whose sole forward morphism has
raw degree two, and (2) is exceptional.  Its standard cohomology and
numerical invariants are

```text
H^0(Z_C)=O,       H^1(Z_C)=O(-D_C),
rank(Z_C)=0,      c_1(Z_C)=D_C.                        (7)
```

It is not a shifted sheaf: neither `D_C` nor `-D_C` is effective, whereas
the signed first Chern class of a rank-zero sheaf has effective divisorial
support.

Krah's reflected divisors and the acyclicity of `O(-D_i)` are in
arXiv:2304.01269v2, `phantom_on_rat_surface.tex` lines 440--487.

## 2. Exact Happel return

Set `L=O(-K_X)`.  In the cohomology-sheaf hyper-Ext spectral sequence for
`RHom(Z_C,Z_C tensor L)`, the extreme cross term is

```text
Ext^2(O(-D_C),O(-K_X))
 =H^2(O(D_C-K_X))
 =H^0(O(2K_X-D_C))^*
 =H^0(O(C))^*=C.                                       (8)
```

It lies in total degree one and survives: no differential leaves the last
surface-Ext column, while the only possible incoming differential begins in
the two diagonal groups `H^0(O(-K_X))`, both zero.  The same spectral
sequence vanishes in total degrees at most zero.  Indeed the diagonal terms
are `H^*(O(-K_X))=0`, and for the other cross term

```text
h^0(K_X-C)=0,
h^2(K_X-C)=h^0(C)=1,
chi(K_X-C)=1,
```

so `h^1(K_X-C)=0`.  Therefore

```text
Hom^d(Z_C,Z_C tensor omega_X^(-1))=0 for d<=0,
Hom^1(Z_C,Z_C tensor omega_X^(-1))!=0.                 (9)
```

The standard width in (7) is one, so every twisted self-Hom has raw support
in degrees `[-1,3]`.  In ungraded orbit degrees `n=1,2,3`, only Laurent
exponents `m=0,-1` can contribute.  The `m=0` terms vanish by exceptionality
and the `m=-1` terms vanish by (9).  At `n=4,m=-1`, (8) contributes.  This
proves (3).  P28 supplies locality, and P11's Happel--Mueller calculation
then gives dominant dimension `phi+1=5`.

## 3. Simultaneous very-general acyclicity

The following standard Noether-reduction argument supplies the quantifier
needed above.  If a geometric `(-1)`-curve has class

```text
C=dH-sum_i m_iE_i,       d>0,
```

order `m_1>=m_2>=m_3>=...`.  Adjunction and self-intersection give

```text
sum_i m_i=3d-1,       sum_i m_i^2=d^2+1.
```

The usual Noether inequality obtained from these two identities gives
`m_1+m_2+m_3>d`.  Quadratic Cremona therefore lowers the plane degree while
preserving `K_X`, self-intersection, and effectivity of the proper transform.
Iteration carries every geometric `(-1)`-curve class to some `E_i`.

Each finite Cremona word is defined on a dense open subset of the ordered
ten-point configuration space and induces an isomorphism of the associated
blowups.  Let `U_0` be the Krah open locus on which every `O(-D_i)` is
acyclic.  Intersect, over the countably many Cremona words, the inverse
images of `U_0` with their domains of definition.  Over `C` this countable
intersection is a legitimate very-general nonempty locus.

For a configuration in that locus, choose a word carrying `C` to `E_i`.
Because Cremona fixes the canonical class, it carries

```text
C-2K_X  |->  E_i-2K_X=-D_i.
```

Cohomology is preserved under the induced blowup isomorphism, so the known
acyclicity of `O(-D_i)` proves (1).  Mattoo's finite-generality convention
and Cremona formulas are at arXiv:2510.26107v1,
`Arxiv-10.29.25-Submission.tex` lines 101--175.  The ten-point Weyl group
and its Cremona action are described in arXiv:2211.07724v2,
`mutations_of_num_exc_collections_on_surfaces.tex` lines 1195--1258.

## Canonical implications

- Close the reflected one-arrow mutation family as a Yamagata route: every
  member has the same exact return time four, even though the curve degrees
  are unbounded.
- On an arbitrary Krah surface, retain (1) explicitly rather than silently
  upgrading Mattoo's finite generality convention.
- The concrete residual Yamagata search must leave coherent sheaves, the
  thirteen-object block, this reflected mutation family, and standard
  autoequivalence orbits.  No explicit unbounded-width rank-zero family is
  currently known, but nonexceptional indecomposables are not excluded by
  this note.
