# Auslander recovery and reflexive minima

Date: 2026-09-13T23:25:50+09:00
Agent: /root
Status: proved/agent for the comparison and support calculation; classical
copresentation and Morita–Tachikawa ingredients checked below.

The owner asks whether recovering an algebra from the first two injective
terms resembles classical recovery from an Auslander algebra for a
structural reason. The common mechanism is reconstruction from an
injective copresentation, equivalently a degree-0,1 localization test.
The outputs must nevertheless be distinguished: classical recovery of
R from its Auslander algebra need not preserve reflexive categories.

All algebras are finite-dimensional over any field k. Modules are right
modules, endomorphism multiplication is composition, and D=Hom_k(−,k).
Category-modules use P_X=E(−,X), P^X=E(X,−), and Hom_E(−,E).

## Why the first two terms occur

Let restriction to a full subcategory be an exact functor res between
large category-module categories, with right adjoint R. Suppose the
adjunction unit is invertible on I⁰ and I¹ in a copresentation

    0→F→I⁰→I¹.

Exactness of res and left exactness of R identify F with the kernel
of I⁰→I¹ before and after applying R res. Thus the unit is invertible
on F. One term gives an embedding; the second specifies its relations
as a kernel. Higher injective terms are not needed for this recovery.

For a finite-dimensional algebra Λ and idempotent e, put B=eΛe.
Restriction is N↦Ne and its right adjoint is

    R(Z)=Hom_B(Λe,Z).

The unit η_N:N→R(Ne) is invertible precisely when

    Hom_Λ(T,N)=Ext¹_Λ(T,N)=0 for every T with Te=0.

The direct localization proof is in the
[minimum note](2026-09-13-174422-minimal-reflexive-representative.md#one-sided-localization-lemma).
For N=Λ this unit is the left-action double-centralizer map
Λ→End_B(Λe). Testing the two vanishings on simples suffices, since
the modules killed by e have finite length. Applying the same argument
to Λᵒᵖ gives the other double-centralizer map. Both are isomorphisms
exactly when restriction preserves the reflexive categories.

This is the structural source of the degrees 0,1 in the reflexive
corner test. The simple Ext centralizer criterion itself is classical;
the exact source matching is recorded in the
[Cunningham–Rutter–Turnidge and Ma–Sauter comparison](2026-09-13-192934-literature-for-the-degree-zero-one-criterion.md).

## What dominant dimension adds

Suppose Γ has dominant dimension at least two. Its initial injective
copresentation

    0→Γ→I⁰→I¹

has both I⁰ and I¹ projective-injective. Let Q be the basic additive
generator of the projective-injectives. Then add I⁰=add Q: each
projective-injective summand of Γ embeds into I⁰ and, being injective,
splits off; conversely I⁰ is projective-injective. Also I¹∈add Q.
Because Q is injective, applying Hom_Γ(−,Q) to this copresentation
is exact. This is the two-term Q-copresentation that yields the
double-centralizer property used in Morita–Tachikawa.

In the unrestricted reflexive construction the injective terms need
not be projective. Instead, one retains their standard-injective labels
on both category-module sides. Restriction fixes the corresponding
standard injectives, and the kernel argument above reconstructs the
representables. Thus dominant dimension is a special case where the
injective objects used for reconstruction also lie in the original
projective category.

## Exact support calculation for a module category

Let E=mod R for a finite-dimensional algebra R. Write Σ_r(E) and
Σ_l(E) for the standard-injective labels in the first two terms of
right and left representables, respectively. Then

    Σ_r(E)=ind(proj R),
    Σ_l(E)=ind(inj R).

Here ind means indecomposable isomorphism classes. In fact all these
labels already occur in degree zero; degree one adds no new labels.

**Proof.** For a finite projective R-module P put
νP=D Hom_R(P,R), an injective R-module. There is a natural identity

    Hom_R(−,νP)=D Hom_R(P,−).

Consequently the representable P_{νP} is itself the standard injective
I_P in Mod E. Every indecomposable projective P therefore occurs as a
right-side injective label in degree zero. An ordinary injective
copresentation 0→X→νP₀→νP₁, after applying Hom_R(−,−)|E, gives a
copresentation of P_X using I_{P₀},I_{P₁}. Passing to minimal terms
does not introduce other labels. This proves the first equality.

Dually, a projective presentation P₁→P₀→X→0 yields a copresentation
of P^X by P^{P₀},P^{P₁}. The displayed identity also gives

    P^P=D P_{νP}=J_{νP}.

Thus precisely the injective R-modules occur as the left-side labels,
again already in degree zero. ∎

It follows that the minimum reflexive algebra with maximum E=mod R is

    End_R(G),       G=basic(R⊕DR),

where basic removes repeated isomorphic indecomposable summands.
Equivalently it is the basic algebra of End_R(R⊕DR). This agrees with
the generator-cogenerator classification: every generator-cogenerator
contains R⊕DR in its additive closure.

## Compare the two recoveries from a classical Auslander algebra

Now let R be basic and representation-finite, M its basic additive
generator, and Γ=End_R(M). The functor

    H=Hom_R(M,−):mod R→proj Γ

is an equivalence. Also ref Γ=proj Γ and hence ref Γ≃mod R.
The projective-injective right Γ-modules are precisely H(inj R).
Their basic sum is Q=H(DR). Full faithfulness and finite duality give

    End_Γ(Q)≅End_R(DR)≅R.

This is classical recovery in the stated right-module convention.
Equivalently the corresponding projective-injective corner of Γ is R.

Our two-sided reflexive minimum instead retains the vertices for both
projective and injective R-modules, and gives

    Γ_min≅End_R(basic(R⊕DR)).

The right-side simple support of Γ consists of the vertices labelled
by projective R-modules, and the left-side support consists of those
labelled by injective R-modules. The support calculation above applies
because mod R≃proj Γ, so representables become projective Γ-modules.

There is an indexing distinction even on the same injective term:
H(νP) is a projective Γ-module indexed by the injective R-module νP,
but as an injective Γ-module it is D Hom_R(P,M), whose simple socle
is indexed by the projective R-module P. Thus reading off the
projective summands of I⁰ and reading off its simple-socle labels are
different operations. This is why the shared use of I⁰,I¹ does not
make the two reconstruction rules identical.

Classical recovery requires mod R to be the original module category;
reflexive minimization requires preservation of ref Γ≃mod R. It does
not require the smaller algebra's whole module category to be E.

The two outputs are Morita equivalent precisely when R is self-injective.
If R is self-injective, add(R⊕DR)=add R. Conversely, if R is not
self-injective, some indecomposable injective is nonprojective, so
basic(R⊕DR) has more summands than R. Its endomorphism algebra then
has more simple modules than R and cannot be Morita equivalent to it.

For example, take R=k(1→2). Every indecomposable R-module is projective
or injective. Its Auslander algebra is Γ=k(1→2→3)/J², and our
minimum leaves Γ unchanged. Classical recovery gives the two-vertex
algebra R. This is the previously recorded ref-rigid example and
demonstrates the difference without a self-injective specialization.

## Checked literature and significance

Norihiro Hanihara, *Reflexive modules and Auslander-type conditions*,
arXiv:2412.19625v1, `source/reflexive.tex`, lines 702–728, states
Morita–Tachikawa and proves the equivalence
Hom_R(M,−):mod R≃ref End_R(M) for every finite generator-cogenerator M.
[Public version](https://arxiv.org/abs/2412.19625v1).

Biao Ma and Julia Sauter, *On faithfully balanced modules, F-cotilting
and F-Auslander algebras*, arXiv:1901.07855v2,
`source/Correspondences.tex`, lines 623–637, Lemma labelled `cogen-k`,
identifies the two-term Hom-exact copresentation condition cogen¹(Q)
with invertibility of the corresponding evaluation map. This is the
general copresentation-duality framework behind the dominant-dimension
argument. Only this absolute statement is used; no relative bridge
research is initiated. [Public version](https://arxiv.org/abs/1901.07855v2).

The shared degree-0,1 mechanism is therefore structural, with classical
localization and double-centralizer antecedents. The two-sided minimum
and its independence of realization remain the assembled agent theorem;
this explanation does not settle its precise literature attribution.

## Canonical implications

For an abelian maximum E=mod R, the canonical support is exactly the
union of projective and injective R-modules. Its reflexive minimum is
the basic algebra of End_R(R⊕DR). This must not be confused with
classical recovery of R from its Auslander algebra. The first two
injective terms enter both constructions through copresentation and
double-centralizer arguments, but their labels and outputs differ.
