# Socle extensions at a homogeneous brick mouth

Date: 2026-11-06T20:36:33+09:00
Agent: Codex

Status: proved/agent. Constructing-agent proof, not independently audited
or owner-checked. No historical novelty is claimed. This removes the
extension-class hypothesis from the indecomposable-factor case of the
preceding control criterion; existence of such a cut is not established
for every mouth.

Let A be finite dimensional over an algebraically closed field k. Let M
be the mouth of a homogeneous stable tube, with End_A(M)=k. Fix a short
exact sequence

```text
e₀: 0 → U --i--> M --q--> V → 0,
```

where U,V are nonzero and Hom_A(U,V)=0. Then Hom_A(V,U)=0 as well:
composing such a map with q and i gives a noninvertible endomorphism of
the brick M. Put

```text
B=End_A(U),  C=End_A(V),  E=Ext¹_A(V,U),
R=rad B,    S=rad C.
```

The left B-action on E is pushout, and the right C-action is pullback.
We do not assume tameness.

## 1. The theorem

The two endomorphism rings have the same vector-space dimension, say b,
and dim E=2b. There is a class e₁∈E such that

```text
R e₁=0,      e₁ S=0,      e₁∉B e₀+e₀ C.             (1)
```

If U and V are indecomposable, the extension pencil e₀⊗α+e₁⊗β
defines a faithful exact functor from the whole Kronecker category whose
restriction to L is controlled by add(U⊕V) and whose image contains the
whole prescribed tube. If either U or V is a brick, both are bricks and
this functor is full on the whole Kronecker category.

In particular, a brick homogeneous mouth with a simple composition factor
of multiplicity one admits such a full Kronecker realization. The proof
below constructs an appropriate cut rather than assuming one.

When U,V are indecomposable and b>1, the joint annihilator

```text
soc_(B–C) E = {e∈E : R e=0=e S}
```

is one dimensional, and every nonzero element in it satisfies (1).
For decomposable factors, (1) still holds for a suitable e₁, but it does
not by itself imply control. In particular, the four-subspace obstruction
in the preceding note remains relevant.

## 2. Duality balances the endomorphism dimensions

The rigidity and long exact sequences in
[the extension-control note, section 1](2026-11-06-201517-problem-12-extension-control.md#1-the-factors-of-a-brick-mouth-are-rigid)
give

```text
Ext¹_A(U,U)=Ext¹_A(V,V)=0,
Hom_A(U,M) ≅ B,         Hom_A(M,V) ≅ C,
E/(B e₀+e₀ C) ≅ Ext¹_A(M,M) ≅ k.                    (2)
```

The maps b↦b e₀ and a↦e₀ a are injective, because
Hom_A(M,U)=Hom_A(V,M)=0. The kernel describing endomorphisms of
the extension is precisely {(λ1_B,λ1_C):λ∈k}. Consequently

```text
B e₀ ∩ e₀ C = k e₀,
dim E = dim B + dim C.                               (3)
```

There are also surjections

```text
q*: E → Ext¹_A(M,U),       ker(q*)=B e₀,
i_*: E → Ext¹_A(V,M),      ker(i_*)=e₀ C,             (4)
```

where i_* denotes pushout along i. Their surjectivity
uses the two rigidity assertions in (2). Thus the Ext spaces in (4)
have dimensions dim C and dim B respectively.

Since τM≅M≅τ⁻¹M, Auslander–Reiten duality gives

```text
dim Ext¹_A(M,U) ≤ dim Hom_A(U,M)=dim B,
dim Ext¹_A(V,M) ≤ dim Hom_A(M,V)=dim C.
```

The first inequality gives dim C≤dim B, and the second gives the reverse.
They are equalities. In particular, the stable or costable quotients of
the displayed Hom spaces lose no dimension: the relevant maps factoring
through projectives or injectives are zero. The duality pairings with
these full Hom spaces are therefore perfect.

## 3. A dual functional detects the bimodule socle

Choose an identification Ext¹_A(M,M)≅k and write

```text
ℓ:E→k,       ℓ(e)=i_*q*e.
```

It is understood that the right-hand side is evaluated under that
identification. By (2),

```text
ker ℓ = B e₀+e₀ C.                                  (5)
```

Write DE=Hom_k(E,k), with its usual C–B-bimodule structure:
(a f b)(e)=f(b e a). Naturality of the two perfect duality pairings
from section 2 gives

```text
ℓ B = (B e₀)^⊥,        C ℓ = (e₀ C)^⊥.              (6)
```

Here perpendicular means annihilator in DE. To see the first equality
explicitly, the perfect pairing between Ext¹_A(M,U) and Hom_A(U,M)
identifies the functional e↦ℓ(b e) with the map i b:U→M, up to one
fixed nonzero normalization scalar. All b∈B occur, so these are all
functionals on E/B e₀. For the second equality, the other duality pairing
identifies e↦ℓ(e a) with a q:M→V, again up to a fixed nonzero scalar.
Thus these are all functionals on E/e₀ C. This uses naturality in U
and V with M fixed, so no compatibility between choices of translates
of U or V is assumed.

Suppose b>1. The C–B-submodule CℓB is all of DE. Indeed, its
annihilator N in E is a B–C-submodule and, by (6) and (3), satisfies

```text
N ⊆ (ℓB+Cℓ)^⊥ = B e₀∩e₀ C = k e₀.
```

If N were nonzero, the line k e₀ would be a B–C-submodule. Then
B e₀ would be one dimensional, contradicting the injectivity of
B→E and b>1. Hence N=0, proving DE=CℓB.

For completeness, the dual argument also gives E=B e₀ C: the
annihilator of B e₀ C is a C–B-submodule contained in kℓ by (5).
If nonzero, it would make kℓ stable under B, contrary to
dim ℓB=b>1 from (6). Thus both E and DE are generated by the
distinguished elements as bimodules. Only the assertion about DE is
needed below.

For finite-dimensional algebras over an algebraically closed field,
the radical of C⊗B^op is S⊗B^op+C⊗R^op. Indeed, this ideal is
nilpotent and its quotient is a tensor product of semisimple split
algebras, hence semisimple. Consequently

```text
rad_(C–B)(DE) = S DE + DE R.
```

The generator ℓ cannot belong to this radical. Otherwise DE=CℓB
would equal its own radical, contrary to Nakayama's lemma. Under the
perfect evaluation pairing DE×E→k, the annihilator of this radical is
exactly soc_(B–C) E. Hence there exists e₁ in that socle with ℓ(e₁)≠0.
Equation (5) gives precisely (1).

If b=1, then B=C=k, E has dimension two, and its bimodule socle is
all of E. Any e₁ outside k e₀ satisfies (1). This treats the remaining
case without the cyclicity argument.

If U,V are indecomposable and b>1, B and C are local and their residue
fields are k. Their tensor product is local as well. The cyclic module
DE=CℓB therefore has one-dimensional top. Duality makes soc_(B–C) E
one dimensional, and ℓ is nonzero on it. This proves the additional
assertion of section 1.

## 4. Controlled and full realizations

When U,V are indecomposable, B=k·1⊕R and C=k·1⊕S. The criterion
in [the preceding note, section 4](2026-11-06-201517-problem-12-extension-control.md#4-a-sufficient-lift-when-both-factors-are-indecomposable)
therefore applies to the e₁ just constructed. It gives control by
add(U⊕V) on all of L, not just on the chosen source tube.

The image of e₁ in Ext¹_A(M,M) is nonzero. Since that space is one
dimensional and contains the almost split class, the first image
self-extension is almost split. The brick-mouth first-extension test
from claim 20 identifies every higher image module with the corresponding
module of the prescribed tube. Faithfulness and exactness on the whole
Kronecker category are part of the extension-pencil construction.

If either factor is a brick, section 2 gives B=C=k. Then e₀,e₁ are
a basis of E. The equation for a map between two image extensions is

```text
e₀⊗(bα−α′a) + e₁⊗(bβ−β′a) = 0.
```

It is exactly the two Kronecker morphism equations, and the lift is
unique because Hom_A(V,U)=0. Thus the functor is full on mod K(2),
including its simple objects.

## 5. A multiplicity-one factor supplies a brick cut

Suppose a simple module T occurs exactly once as a composition factor
of M. We construct a nonzero proper U⊂M with Hom_A(U,M/U)=0 and
with one of U,M/U a brick. The dimension equality then makes both
factors bricks, so section 4 gives a full exact realization.

Let N be the largest submodule of M having no composition factor T.
Such an N exists because this class is closed under extensions and
quotients, hence under sums of submodules. Set Q=M/N. The module Q has
no simple submodule other than T: the preimage of any other simple
submodule would enlarge N without adding a composition factor T.
Since [Q:T]=1, its socle is the single simple T.

A finite-length module with simple socle T and [Q:T]=1 is a brick.
Indeed, every nonzero submodule contains T. A nonzero noninvertible
endomorphism of Q would have nonzero kernel and image, both containing
T. Additivity of composition multiplicities in the kernel-image sequence
would give [Q:T]≥2, a contradiction. Thus every nonzero endomorphism is
invertible, and its finite-dimensional division endomorphism algebra is k.

If N≠0, take U=N and V=Q. The quotient is nonzero, and
Hom_A(N,Q)=0: any nonzero image would contain T, which cannot be a
composition factor of N. This is the required cut with a brick quotient.

It remains to treat N=0. Then M itself has simple socle T. Let U be
the trace in M of the projective cover P(T), namely the sum of the images
of all maps P(T)→M. It is nonzero, has top consisting only of copies
of T, and M/U has no composition factor T. For the last assertion,
every map P(T)→M factors through U by its definition; exactness of
Hom_A(P(T),−) gives Hom_A(P(T),M/U)=0. Over the algebraically closed
field, this Hom dimension is the multiplicity of T in M/U.

Since [U:T]=1, the top of U is the single simple T. The dual of the
preceding socle argument proves that U is a brick. Moreover U≠M:
otherwise M would have both top T and socle T, and their projection
and inclusion would compose to a nonzero noninvertible endomorphism
of the nonsimple brick M. The mouth M is nonsimple by claim 19.
Finally Hom_A(U,M/U)=0, since any nonzero quotient of U has T in its
top whereas M/U has no composition factor T. This gives the required
cut in the remaining case.

## Canonical implications

Claim 20 gains equality of the two endomorphism dimensions. Claim 21's
radical-annihilated transverse lift is now automatic for any orthogonal
cut of a brick homogeneous mouth. If both factors are indecomposable,
this proves the controlled realization; if one is a brick, it proves a
full realization. A multiplicity-one simple composition factor of the
brick mouth guarantees a cut with brick factors, and therefore a full
realization. No additional tameness hypothesis is used.

The remaining existence question in this route is an orthogonal cut with
indecomposable factors. The earlier maximal-isotypic construction supplies
an orthogonal cut for every brick mouth, but its factors may decompose.
For decomposable factors, annihilation by the radicals does not supply
the complements k·1⊕rad used in the control proof. A new control argument
or a different cut is still required. Non-brick mouths also remain outside
this theorem. Problem 12 is unresolved. No data files are produced.
