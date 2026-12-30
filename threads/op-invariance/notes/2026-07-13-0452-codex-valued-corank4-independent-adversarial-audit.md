Date: 2026-07-13 04:52 JST
Agent: codex
Type: proof

# Adversarial audit of the trivially valued corank-four theorem and the finite-field B2 boundary

## Verdict

I independently audited
`2026-07-13-0436-codex-valued-corank4-scope-and-b2-obstruction.md`
and
`2026-07-13-0440-codex-valued-corank4-scope-independent-audit.md`
against the completed corank-four proof and its gate proofs.  Both principal
claims pass:

> **Theorem C4-TV.**  Let `A` be a basic representation-finite
> finite-dimensional algebra over an arbitrary field.  If every arrow of
> its Auslander--Reiten quiver has valuation `(1,1)`, then
>
> ```text
> [q^(|ind A|-4)]R_Q(A;q)=[q^(|ind A|-4)]R_S(A;q).
> ```

> **Valuation-forgetting obstruction.**  Over `F_2`, the triangular
> `F_2/F_4` species in the audited notes has a rooted deleted four-set which
> contains an unvalued marked hook but is ladder-good.  Thus the marked-hook
> proof cannot be extended to valued species by forgetting valuations.

The second statement is not a counterexample to C4 or OP.  General valued
C4 remains open.

No correction to either audited note is required.  The full chain valuation
of the example, not needed there, is recorded in Section 4 below as an
additional consistency check.

## 1. No loops and the exact meaning of trivial valuation

Loop-freeness does not require algebraic closure.  If an irreducible
endomorphism `f:X->X` existed, factor it as

```text
X ->> im(f) >-> X.
```

Irreducibility would make the epimorphism a split monomorphism or the
monomorphism a split epimorphism.  In the first case `f` is monic, and in
the second it is epic.  A monic or epic endomorphism of a finite-length
module is an isomorphism, contradicting irreducibility.  Hence the AR
quiver of an Artin algebra has no loops over any ground field.

For an arrow `X->Y`, ARS VII.1 Proposition 1.3 identifies its two valuation
coordinates with

```text
mult_X(minimal-right-almost-split middle ending at Y),
mult_Y(minimal-left-almost-split middle starting at X).
```

The local source is
`references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`,
lines 11405--11418; mesh rotation transposes the coordinates at lines
11420--11468.  Therefore `(1,1)` gives exactly one object copy on both the
right and left meshes.  This is stronger than saying that the underlying
unvalued quiver has one incidence `X->Y`: the latter suppresses the
dimensions of one irreducible bimodule and does not control either middle
multiplicity.

There is no additional parallel-arrow datum after `(1,1)` is imposed.  A
valued AR quiver has one underlying arrow when `Irr(X,Y)` is nonzero, and
the two dimensions of that bimodule are precisely the two valuation
coordinates.

## 2. Residue division rings do not enter the closure verdict

Let `K` be the kept subcategory and put

```text
Cbar=(mod A)/[add K].
```

Iyama II 1.4(2)(3), in
`references/derived/text/iyama-tau-categories-ii.txt`, lines 395--498,
says that `Cbar` is a tau-category and that its AR species is the
restriction of the original species to the surviving vertices.  Thus:

- surviving irreducible bimodules and residue division rings are retained;
- middle summands are deleted objectwise, with their actual multiplicities;
- an original `(1,1)` arrow remains coefficient one whenever it survives.

Iyama I 7.2 gives, in the split Grothendieck monoid of objects,

```text
theta_0 X=X,
theta_1 X=theta X,
theta_n X=(theta theta_(n-1)X-tau theta_(n-2)X)_+.
```

The corresponding radical layer has simple top `S_Y` with the object
multiplicity of `Y` in `theta_n X`.  At `Y`, the value `S_Y(Y)` is its
residue division ring.  This can change the ground-field dimension of the
layer, but it is nonzero exactly when the object multiplicity is positive.
Consequently the uniform factor-ladder closure test uses no equality
`End(Y)/rad=k` and no scalar choice in a mesh.

This also checks a possible hidden factor-category issue: quotienting by
`[add K]` neither creates new irreducible arrows between surviving
indecomposables nor changes their residue division rings.  Hence trivial
valuation of the original AR species supplies coefficient-one recursion in
every deleted four-vertex factor species.

If all residue division rings do equal `k`, then both dimensions of every
irreducible bimodule are the same integer `(m,m)`.  ARS VII.2 Proposition
2.2 and Corollary 2.3, local lines 11761--11792, force `m=1` in finite
representation type.  Thus split residue rings are a sufficient condition,
not a necessary part of Theorem C4-TV.

## 3. Gate-by-gate transfer of the completed C4 proof

I traced the dependencies of
`2026-07-13-0345-codex-corank4-complete-assembly.md` and
`2026-07-13-0415-codex-corank4-complete-assembly-independent-audit.md`.
The field scope transfers as follows.

1. **Factor ladder and rooted-wall reduction.**  The factor-Hom identity,
   Iyama's ladder theorem, and Theorem R are Artin-category statements.
   The first retains actual species multiplicities; the rooted/corooted
   inclusion--exclusion uses only the underlying incidence and partial
   translation.
2. **Marked-hook law.**  The acyclic ladder calculation uses exactly the
   coefficient-one cancellation `(x-x)_+`.  Every other acyclic case is a
   positive object-multiplicity argument.  The cyclic checker is likewise
   a coefficient-one checker.  Its AR filters use translation incidence,
   positive composition lengths, CBHR, and absence of sectional cycles.
   Lemmas C/D/X and the R11 four-sequence argument use middle
   multiplicities, but no scalar normalization; under `(1,1)` their
   displayed copies are exactly the required ones.  In particular the
   unit-trick Lemma E from the corank-three proof is not an input here.
3. **Hook satellites and overlap.**  Once the marked-hook law holds, the
   satellite formula and `K4=W4tot-B4` are ordinary vertex-set
   inclusion--exclusion.  Raw B4 uses translation incidence and
   composition-length defects.  Active cross-isolation was proved for
   Artin AR quivers; its strict decorated coordinates require only the
   supplied coefficient-one occurrences.
4. **`q0` and ordered E1.**  The fixed-wall theorem is already stated for
   every representation-finite Artin algebra.  The ordered E1 theorem is
   stated for a valuation-one AR quiver.  Its decorated grids, folds,
   return residues, and orbit labels count arrow occurrences and use no
   mesh scalars.  CBHR and ARS's no-sectional-cycle result apply to Artin
   algebras over arbitrary fields.
5. **Assembly and duality.**  The remaining equations are integer
   incidence identities.  Passing to `A^op` transposes valuations, so the
   hypothesis `(1,1)` is preserved.

Thus every gate either is already field-free or needs precisely the two
coefficient-one middle multiplicities supplied by `(1,1)`.  I found no use
of a basis of an irreducible Hom-space, a decomposition
`endomorphism = scalar + radical`, a scalar mesh relation, or a residue
division ring being commutative.  Theorem C4-TV follows.

## 4. Independent reconstruction of the F2/F4 species

Put

```text
k=F_2,
K=F_4=F_2[omega]/(omega^2+omega+1),
Lambda=[[K,K],[0,k]].
```

For a right `Lambda`-module `M`, `X=Me_1` is a right `K`-space and
`Y=Me_2` a right `k`-space.  Multiplication by
`e_1 Lambda e_2=K` gives

```text
f:X tensor_K K -> Y,
```

equivalently a `k`-linear map `f:X->Y`.  This confirms the right-module
orientation.  The indecomposable projectives are

```text
P=(K,K,id),          Q=(0,k).
```

With `lambda(a+b omega)=b`, put

```text
U=(K,k,lambda),      W=(K,0).
```

For an arbitrary triple, a complement of `im f` splits off copies of `Q`.
After making `f` surjective, let `L=ker f`.  The sum of all `K`-subspaces
of `L` is its unique largest `K`-subspace and splits off copies of `W`.
In the quotient, if `v_1,...,v_s` is a `k`-basis of the remaining kernel,
then it is `K`-linearly independent: a relation

```text
sum_i (b_i+c_i omega)v_i=0
```

would put the nonzero vector `sum_i c_i v_i` and its `omega` multiple in
the kernel, producing a forbidden `K`-line; if that vector is zero,
`k`-linear independence kills all coefficients.  Extending to a `K`-basis
puts the kernel in normal form

```text
K^r direct-sum k^s direct-sum 0.
```

The corresponding summands are `W`, `U`, and `P`, together with the
already split `Q`.  Hence these are all indecomposables and `Lambda` is
representation-finite.

Direct morphism calculation gives the Hom cardinalities

| source / target | `Q` | `P` | `U` | `W` |
|---|---:|---:|---:|---:|
| `Q` | 2 | 4 | 2 | 1 |
| `P` | 1 | 4 | 4 | 4 |
| `U` | 1 | 1 | 2 | 4 |
| `W` | 1 | 1 | 1 | 4 |

and division endomorphism rings

```text
End(Q)=End(U)=k,       End(P)=End(W)=K.
```

For `pi=(id,lambda):P->U`, `ker pi=Q`.  Checking each of the four
indecomposable sources shows that every non-retraction to `U` factors
through `pi`; `pi h=pi` for `h in End(P)` forces `h=1`.  Thus

```text
0 -> Q -> P -> U -> 0
```

is almost split.

For `g:U^2->W` with `g_X=[1,omega]`, its `K`-kernel is generated by
`(omega,1)`.  The induced kernel structure map is

```text
z |-> (lambda(omega z),lambda(z)):K -> k^2,
```

an isomorphism, so `ker g=P`.  Since `{1,omega}` is a `k`-basis of `K`,
all non-retractions from `U` to `W` factor through `g`; the `P,Q,W`
source checks are immediate from the Hom table.  The equation `gH=g` for
`H in M_2(k)` forces `H=1`.  Therefore

```text
0 -> P -> U^2 -> W -> 0
```

is almost split.

The full valued AR chain is consequently

```text
Q -(2,1)-> P -(1,2)-> U -(2,1)-> W.
```

Indeed `rad P=Q^2`, the first almost-split middle ending at `U` contains
one `P`, and the second middle ending at `W` contains two `U`; mesh
rotation transposes the adjacent valuations.  In particular

```text
tau(U)=Q, theta(U)=P,
tau(W)=P, theta(W)=2U.
```

## 5. The marked-hook failure and verifier rerun

For `A=Lambda x k`, let `R` be the isolated projective-injective of the
semisimple factor and delete

```text
D={P,U,W,R},          keep {Q}.
```

The set is rooted from `P` and `R`.  Its underlying unvalued graph has the
marked hook

```text
P->U->W,       tau(W)=P,
N^-(U) cap D={P},      N^-(W) cap D={U},
U not projective.
```

But restriction to the factor species gives

```text
theta_bar(W)=2U, tau_bar(W)=P,
theta_bar(U)=P,  tau_bar(U)=0,
```

so the positive ladder is

```text
W, 2U, (2P-P)_+=P.
```

It reaches the deleted projective.  The other deleted objects are also
covered, and `add(Q)` is quotient-closed because `Q` is simple.  Thus this
is a literal failure of the valuation-forgetting marked-hook law over the
finite perfect field `F_2`.

I reran

```text
bash tools/uv-run python experiments/op-invariance/valued_b2_hook_boundary.py
```

at 04:46 JST.  It reproduced the Hom table above, both right-almost-split
factorization tables, both right-minimal stabilizer tests, the second
kernel isomorphism, and the ladder `W,2U,P`.  The regenerated paired files

```text
data/op-invariance/valued_b2_hook_boundary.json
results/op-invariance/valued_b2_hook_boundary.md
```

agree with the stated certificate.

## Proposed ledger changes

None without owner instruction.  If the owner records the preceding
result, cite this note as an independent adversarial audit of Theorem C4-TV
and the finite-field B2 obstruction; keep C4 for genuinely valued AR
species open.
