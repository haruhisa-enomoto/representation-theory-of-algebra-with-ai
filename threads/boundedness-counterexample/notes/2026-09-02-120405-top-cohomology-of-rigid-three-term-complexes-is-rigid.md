Date: 2026-09-02T12:04:05+09:00
Agent: claude
Type: proof

# The top cohomology of a rigid three-term complex of projectives is a rigid module

## Scope

`A` is a finite-dimensional algebra over a field, and

```text
X = ( P^{-2} --d^{-2}--> P^{-1} --d^{-1}--> P^0 )
```

is a complex of finitely generated projective right modules in degrees
`-2,-1,0`, viewed in `D^b(mod-A)`; `N=H^0(X)=coker d^{-1}`.  No rank
restriction and no minimality assumption.

## Result

**Theorem J.**  If `Hom(X,X[1])=0`, then `Ext_A^1(N,N)=0`.  If moreover
`Hom(X,X[2])=0`, then every homomorphism `P^{-2}->N` factors through
`d^{-2}`, that is `Hom(d^{-2},N):Hom(P^{-1},N)->Hom(P^{-2},N)` is
surjective.

**Corollary K (rank two).**  Every three-term summand of an oversized
presilting object over a rank-two algebra, normalized to `A>=X>=A[2]`, has
a rigid top cohomology `N` with `Ext^1(N,N)=0`, top in `add S_a` for a
single simple (claim 54), and `N` in the limit torsion class of the
descending two-term chain on the other side (claims 53, 56); dually, the
top cohomology of the dual complex over `A^{op}` is rigid.

## Evidence

### Proof of Theorem J

Let `tau^{<=-1}X -> X -> N -> (tau^{<=-1}X)[1]` be the truncation triangle of
the standard t-structure.  Since `X` is a complex of projectives in degrees
`-2,-1,0`, it lies in `D^{>=-2}`, while `(tau^{<=-1}X)[2]` lies in
`D^{<=-3}`; hence `Hom(X,(tau^{<=-1}X)[2])=0`.  Applying `Hom(X,-)` to the
shifted triangle gives the exact sequence

```text
Hom(X,X[1]) -> Hom(X,N[1]) -> Hom(X,(tau^{<=-1}X)[2]) = 0,
```

so `Hom(X,X[1])=0` forces `Hom(X,N[1])=0`.  Because `X` is a bounded
complex of projectives, `Hom_D(X,N[1])=Hom_K(X,N[1])`, and a chain map
`X->N[1]` is a map `f:P^{-1}->N` with `f d^{-2}=0`, null-homotopic exactly
when `f=h d^{-1}` for some `h:P^0->N`.  On the other hand the exact sequence
`0->K->P^0->N->0` with `K=im d^{-1}` gives
`Ext^1(N,N)=coker(Hom(P^0,N)->Hom(K,N))`, and since `P^{-1}` maps onto `K`,
`Hom(K,N)` is the space of `f:P^{-1}->N` vanishing on `ker d^{-1}`, which
contains `im d^{-2}`.  Thus `Ext^1(N,N)` is the subspace of
`Hom_D(X,N[1])` spanned by the classes of those `f`, hence vanishes.

For the second statement apply `Hom(X,-[2])`: `Hom(X,(tau^{<=-1}X)[2])=0`
and `Hom(X,(tau^{<=-1}X)[3])=0` give `Hom(X,X[2])=Hom(X,N[2])`, and a chain
map `X->N[2]` is any `f:P^{-2}->N`, null-homotopic exactly when
`f=h d^{-2}` with `h:P^{-1}->N`.

### Proof of Corollary K

Claims 47 and 52 make every summand a non-completable presilting object;
Theorem J applies to the three-term ones, claim 54 gives the top, and
claims 53 and 56 give the torsion-class condition.  The dual statement
follows by applying Theorem J to the dual complex, which is again
presilting.

### Consequence for enumeration

A candidate three-term complex whose top cohomology `N` has
`Ext^1(N,N)!=0` is not rigid, and `Ext^1(N,N)` is a module computation
over `A`, much cheaper than the rigidity test over the tensor algebra; it
is a sound prefilter for the enumerations of claims 48, 50, 55.

## Canonical implications

- In rank two, the top cohomology of every three-term summand of an
  oversized presilting object is a rigid module with a single simple in its
  top, lying in a limit torsion class; the same holds dually for the bottom
  term.
