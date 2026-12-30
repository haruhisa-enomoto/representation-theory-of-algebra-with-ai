# Tensor powers recover the count, but approximation finiteness does not tensor formally

Date: 2026-10-11T17:15:36+09:00
Agent: gpt-6-astra
Status: proved/agent for the numerical theorem and construction obstruction; tensor preservation of goodness remains open in this investigation

## Scope and purpose

This is a direct attack on the full summand count, not on the common
Frobenius consequence or restricted ARC. The target remains unresolved.
All algebra tensor products below are over a field k, all modules are finite
left modules, and all cotorsion-pair completeness assertions concern finite
modules. The numerical application assumes split finite-dimensional algebras;
in particular it applies over an algebraically closed field. It does not
supply a reduction from arbitrary Artin algebras to that case.

The argument has two completed parts:

1. The repetitive Grothendieck modules of the tensor powers of a split algebra
   determine its number of simples, even when its Cartan matrix is singular.
2. Taking the extension-and-summand closure of external tensor products of
   approximation-finite resolving categories does **not** preserve
   approximation finiteness, even for representation-finite factors.

Consequently, goodness of arbitrarily high tensor powers of a Wakamatsu
module would prove the required count for that module. This goodness
hypothesis is not established, and the natural construction from the given
complete pairs is insufficient.

## The numerical reconstruction theorem

Write L=Q[t,t^{-1}]. For an n by n rational matrix C, with n>0, put

```text
M_d(C) = coker_L(C^{tensor d} + t (C^transpose)^{tensor d}),
h_d(C) = rank_L M_d(C) + dim_Q tors_L M_d(C).
```

The torsion submodule is finite-dimensional over Q: L is a Laurent
polynomial PID and its cyclic torsion modules are finite-dimensional.
Thus h_d is an isomorphism invariant of M_d, not of a chosen presentation.

**Theorem.** One has

```text
lim_(d -> infinity) h_d(C)^(1/d) = n.
```

More precisely, h_d(C)=n^d if C is nonsingular. If r=rank_Q C<n, then

```text
max(0, n^d - 2 r^d) <= h_d(C) <= n^d.
```

**Proof.** First consider any N by N pencil P(t) with entries of degree at
most one, of rank rho over Q(t). Its cokernel has free rank N-rho.
The product of the nonzero Smith factors is, up to units, the gcd of its
nonzero rho by rho minors. Each such minor has degree at most rho.
After inverting t, its torsion contribution has Q-dimension equal to the
breadth of that gcd, hence at most rho. Therefore

```text
rank_L coker P + dim_Q tors_L coker P <= N.
```

The same conclusion is immediate for rho=0. Apply this with N=n^d.
If C is nonsingular, the determinant of the pencil has nonzero constant
and leading coefficients, both coming from nonsingular matrices. Its
breadth is N. There is no free part, so h_d=N.

If C is singular of rank r, the pencil has rank at most 2r^d. Its free
cokernel therefore has rank at least n^d-2r^d. Combining the two bounds,
for all sufficiently large d,

```text
n (1-2(r/n)^d)^(1/d) <= h_d(C)^(1/d) <= n.
```

The lower bound tends to n. This proves the theorem. In the singular case
it is already the free rank alone that has exponential growth rate n. In
the nonsingular case the torsion dimension supplies the count instead.

## Application to good Wakamatsu modules

For a split finite-dimensional algebra A, let C_A have as its j-th column
the composition multiplicities of the indecomposable projective P_j. The
injective Cartan matrix is C_A^transpose. The rational shift-equivariant
stable Grothendieck module of the repetitive algebra is

```text
G(A) = coker_L(C_A + t C_A^transpose).
```

This presentation and its invariance under the repetitive equivalence of a
good Wakamatsu bimodule are the existing
[repetitive K0 argument](../../proj-inj/notes/2026-07-21-081621-repetitive-k0-cartan-obstruction.md).
The degree shift, rather than only the underlying abelian group, is retained.
Its literature inputs are Wei, arXiv:1601.01390v1, and Chen–Wei,
arXiv:1610.09649v1, especially the latter's graded construction at TeX
lines 436–441. A reversal of the grading convention does not change h_d.

Splitness gives

```text
s(A^{tensor d}) = s(A)^d,
C_(A^{tensor d}) = C_A^{tensor d}.
```

Indeed tensor products of the simple modules are exactly the simples of the
tensor algebra, their projective covers are the corresponding tensor
products of projective covers, and composition multiplicities multiply.
The reconstruction theorem consequently gives

```text
s(A) = lim_(d -> infinity)
       (rank_L G(A^{tensor d})
        + dim_Q tors_L G(A^{tensor d}))^(1/d).
```

**Conditional counting theorem.** Let T be a finite good Wakamatsu
A-module, put B=End_A(T)^op, and suppose A and B are split over k.
If T^{tensor d} is good over A^{tensor d} for an unbounded set of positive
integers d, then

```text
|T|_A = s(B) = s(A).
```

**Proof.** Finite-dimensional Hom–tensor identities give

```text
End_(A^{tensor d})(T^{tensor d})^op = B^{tensor d}.
```

At every d covered by the hypothesis, goodness gives an L-module
isomorphism G(A^{tensor d}) ~= G(B^{tensor d}). Their h-invariants agree.
Take d-th roots along the unbounded set and use the reconstruction theorem
for both algebras. The limits are s(A) and s(B), respectively. Finally,
s(B)=|T|_A by Krull–Schmidt theory.

Thus tensor preservation of goodness would prove resolving PIC over an
algebraically closed field. Only a sufficient criterion has been proved:
neither its necessity nor the tensor-preservation assertion is established.
The full Artin-algebra target would still require an additional argument.

## What tensoring does preserve

Ordinary Wakamatsu tilting does survive external tensor products over k.
Self-orthogonality follows from the Ext Künneth formula. Tensoring proper
add T-coresolutions of the regular modules and taking the first-quadrant
total complex gives a coresolution by the tensor-product module. Each
term is a finite sum, and the Hom-exactness follows by tensoring the
Hom-exact complexes. The degree-zero augmentation is the tensor product
of the regular modules. Balanced endomorphism identities, when included
in the definition, tensor by the finite-dimensional Hom–tensor identity.
These facts do not construct complete cotorsion pairs in finite modules.

Here is the natural attempt at that extra step. Given resolving C_i with
finite relative injective cogenerators T_i, let C_1 box C_2 denote the
extension-and-summand closure of the modules X_1 tensor X_2 with X_i in C_i.
It is resolving: the tensor product of projective presentations expresses
the first syzygy of X_1 tensor X_2 as an extension of
Omega X_1 tensor X_2 and P_1 tensor Omega X_2; the horseshoe lemma then
propagates syzygy closure to extensions and summands.

The module T_1 tensor T_2 is a relative injective cogenerator of this
category. Relative injectivity follows from Künneth and dimension shifting.
For cogeneration, compose the two inflations

```text
X_1 tensor X_2 -> T'_1 tensor X_2 -> T'_1 tensor T'_2,
```

where T'_i is in add T_i and the factor cokernels belong to C_i. The
composite cokernel is an extension of external products. The construction
extends to finite extensions by the injective horseshoe construction, and
to summands by adding a complementary summand to the cokernel. If each C_i
has a finite extension-and-summand generator, so does C_1 box C_2, by
tensoring filtrations. None of this proves approximation finiteness.

## An explicit failure of the natural tensor category

The following is a symbolic argument over every field, not a computational
counterexample or a refutation of resolving PIC.

Set

```text
A = k[x]/(x^2),       B = k[y]/(y^2),
R = A tensor B = k[x,y]/(x^2,y^2),
C_1 = mod A,         C_2 = proj B,
M = R/(x) = k tensor B.
```

Both C_i are contravariantly finite resolving categories. Their complete
hereditary pairs are (mod A,proj A) and (proj B,mod B), respectively,
because A and B are self-injective. Their cores are add A and add B.
Every A-module is a sum of copies of A and k, so

```text
C := C_1 box C_2 = add Filt{R,M}.
```

The exact sequence

```text
0 -> M --multiplication by x--> R -> M -> 0
```

identifies both a syzygy and a cosyzygy of M with M. More precisely, its
left-hand map sends the class of r to xr. Since R is self-injective,
horseshoe constructions show that C is resolving and has enough relative
injectives, precisely add R. It is also the resolving closure of M.

Every object of C is free on restriction to B. This holds for R and M;
extensions of free B-modules split over B, and summands of finite free
B-modules are free because B is local. In particular every object of C
has even k-dimension.

Suppose C were contravariantly finite. A minimal right C-approximation of
the simple R-module k would, by Wakamatsu's lemma, give

```text
0 -> K -> E -> k -> 0,
E in C,             Ext_R^1(C,K)=0.
```

The map is surjective because C contains R. The periodic projective
resolution of M has all differentials multiplication by x. Therefore

```text
Ext_R^1(M,K) = ker(x:K->K) / xK.
```

Its vanishing says ker x=xK, and rank–nullity then gives
`dim_k K=2 dim_k xK`, an even integer. But E also has even dimension,
contradicting `dim_k E=dim_k K+1`. Hence C is not contravariantly finite.

Even the tensor-square version with identical input categories fails:
use the category (mod A) times (proj B) over A times B. One component of
its external tensor-square closure is the category C just exhibited;
approximation finiteness in a direct product would imply it in that
component.

Importantly, the tensor-product core here is R itself, which **is** good:
it is the core of (proj R,mod R). Thus this example disproves preservation
for the category constructed from the given pairs, not preservation of
goodness of the module through some other pair. It also shows why finite
extension generation and a finite injective cogenerator do not suffice.

## Precise remaining obstruction

The numerical argument genuinely recovers the full count; it does not
merely compare the projective and injective classes when they are nested.
Its missing hypothesis is goodness of arbitrarily high tensor powers.
A proof must supply complete hereditary pairs in finite modules, possibly
quite different from the external-product closure of the original pairs.
Neither ordinary Wakamatsu tensor preservation nor completeness in all
modules supplies this. The construction above rules out treating the
natural tensor-category argument as a formal solution.

The restricted separated-monic transfer theorem in arXiv:2210.17231v2
concerns tensoring with an acyclic monomial bound-quiver algebra; it does
not assert the required arbitrary tensor-power preservation. No general
preservation theorem was located or established in this investigation.

## Canonical implications

- Add the tensor-power reconstruction and its conditional good-Wakamatsu
  counting consequence to the resolving-PIC claim catalog.
- Retain resolving PIC as open, with the full Artin-algebra scope unchanged.
- Record the explicit failure of approximation finiteness for the natural
  external tensor category as a boundary of this direct counting route.
- No manuscript edits, independent proof audit, numerical computation, or
  data outputs were part of this checkpoint.
