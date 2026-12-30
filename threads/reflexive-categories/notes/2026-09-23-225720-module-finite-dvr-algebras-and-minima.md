# Reflexive minima for module-finite algebras over a complete DVR

Date: 2026-09-23T22:57:20+09:00
Agent: /root
Status: proved/agent

## Scope and conclusions

The owner clarifies that the intended setting is a module-finite algebra
over a complete local base, and asks to investigate the complete DVR case.
Let R be a complete DVR, π a uniformizer, k=R/πR and K=Frac(R). Algebras
are unital with central R-action and finite as R-modules; π-torsion is
allowed unless explicitly excluded. Modules are finitely generated right
modules and reflexivity uses Hom into the algebra, not R-duality.
Equivalences and compatible embeddings are R-linear.

The conclusions are:

1. Natural reflexive corners are characterized by degree-0,1 simple Ext
   tests on both the original algebra and its generic fiber.
2. Every algebra has a minimal compatible corner. Passing corners need
   not be closed under intersection and minimal Morita classes need not
   be unique, even for finite free R-algebras with hereditary generic fiber.
3. If the generic fiber is semisimple, the finite-dimensional minimum
   theorem survives: there is a least representative among module-finite
   algebra representatives, and a unique minimal Morita class. For finite
   free algebras its corner is read from the two socles of Λ/πΛ.

The negative example and all proofs below are symbolic; no computer algebra
or finite census supports the claims. These are new deductions in this
thread, with no claim of literature novelty.

## The centralizer criterion in the finite central-base setting

Fix Λ and an idempotent e. Write B=eΛe and T_e={Y∈mod Λ:Ye=0}.
The two canonical maps are

    λ:Λ → End_B(Λe),       ρ:Λᵒᵖ → End_{Bᵒᵖ}(eΛ).

The localization argument from the finite-dimensional minimum note applies
verbatim here because Hom_B(Λe,Z) is finite over R for finite Z. It gives

    λ is an isomorphism
      ⇔ Hom_Λ(Y,Λ)=Ext¹_Λ(Y,Λ)=0 for every Y∈T_e.           (1)

For completeness, restriction F:N↦Ne is exact, with fully faithful right
adjoint H:Z↦Hom_B(Λe,Z). The unit η_N:N→H(Ne) has kernel and cokernel
in T_e. Every H(Z) is Hom- and Ext¹-orthogonal to T_e: Hom follows from
adjunction, and any extension by Y∈T_e splits by applying restriction and
then adjunction. Conversely, this orthogonality kills ker η_N and splits
the unit sequence; H(Ne) has no nonzero T_e-submodule, so its cokernel
vanishes too. Taking N=Λ proves (1).

The two-sided centralizer/reflexivity calculation also applies verbatim:
λ identifies Hom_B(Λe,B) with eΛ, and ρ identifies its dual back with Λe
through the actual evaluation map. Both maps being isomorphisms therefore
makes Λe reflexive over B and identifies its endomorphism algebra with Λ.
Since B is a summand of Λe, the finite central-base enlargement theorem
gives the corner equivalence. Conversely, a corner equivalence is fully
faithful on Λ and preserves its reflexivity, giving both maps. Thus

    (−)e:ref Λ ≃ ref B  ⇔  λ and ρ are isomorphisms.        (2)

The inputs are proved in the
[finite-dimensional minimum note](2026-09-13-174422-minimal-reflexive-representative.md)
and the
[finite central-base enlargement audit](2026-09-23-215946-ring-extension-and-failure-of-least-representatives.md).
The argument above specifies why their centralizer use extends here.

## Exact criterion using the closed and generic fibers

Put Λ_K=K⊗_RΛ and e_K=1⊗e. Then λ is an isomorphism exactly when:

- Hom_Λ(S,Λ)=Ext¹_Λ(S,Λ)=0 for every simple right Λ-module S with Se=0;
- λ_K:Λ_K→End_{e_KΛ_Ke_K}(Λ_Ke_K) is an isomorphism.

Necessity follows from (1) and localization of Hom for finitely presented
modules. For sufficiency, the simple vanishings imply the same two
vanishings for every finite R-length object of T_e, by induction on length.
For arbitrary Y∈T_e, remove its R-torsion submodule T and write L=Y/T.
The module T has finite length and L is finite free over R. The long exact
sequence reduces the desired Hom and Ext¹ vanishings for Y to those for L.
Use the exact sequence

    0 → L --π→ L → L/πL → 0.

The vanishings for L/πL imply that π is surjective on Hom_Λ(L,Λ), which
is zero by Nakayama, and injective on Ext¹_Λ(L,Λ). The generic centralizer
condition, applied to L_K∈T_{e_K}, says that Ext¹_Λ(L,Λ)⊗_RK=0.
This finitely generated R-module is both torsion and π-torsionfree, so it
is zero. Equation (1) now applies. No torsionfreeness of Λ was used.

Applying the opposite argument and (2) proves the following theorem.

**DVR corner theorem.** Natural restriction by e is a reflexive equivalence
if and only if both of the following conditions hold:

1. Every omitted right or left Λ-simple has vanishing Hom and Ext¹ into
   the corresponding regular module.
2. Natural restriction by e_K is a reflexive equivalence for Λ_K.

Condition 2 is the already established finite-dimensional simple Hom/Ext¹
test over K. Thus this is a finite homological test; it does not require
enumerating reflexive Λ-modules. An effective implementation still depends
on effective access to R, K and the specified algebra.

### The combinatorics of passing corners

Take Λ basic, with primitive idempotents e_i indexed by I. Let C⊆I be
the labels detected by right or left Λ-simple Ext in degrees 0,1. For
each right Λ_K-simple V detected in degrees 0,1, put

    J_V={i∈I:V(e_i)_K≠0}.

For each similarly detected left simple W use J_W={i:(e_i)_KW≠0}.
Each J is nonempty. The e_i need not remain primitive over K.
The passing subsets T⊆I are exactly

    C⊆T,       T∩J≠∅ for every one of these generic supports J.       (3)

Consequently the minimal passing corners are the inclusion-minimal sets
satisfying a finite collection of intersection requirements. Unlike the
finite-dimensional case, the generic requirement can say to retain at
least one of two labels without requiring either individually.

More explicitly, let F be C together with all i for which a generic
support J is the singleton {i}. The intersection of all passing subsets
is F: if i∉F, the subset I\{i} still passes. A least passing corner of
this particular Λ exists exactly when F meets every generic support J.
This is a test within the fixed algebra, not a classification of every
minimal algebra elsewhere in the equivalence class.

### Existence of minimal representatives

Since Λ is finite over a complete local ring, it is semiperfect and
proj Λ is Krull–Schmidt with finitely many indecomposables. Choose an
inclusion-minimal passing subset in (3); it exists because I passes.
Its corner D has no proper passing corner, since any such restriction
could be composed with Λ→D. Every full additive summand-closed subcategory
of proj D is generated by a subset of its finitely many indecomposables.
Thus proj D is a minimal compatible representative in the full common
completion. Every module-finite algebra representative contains one obtained
this way. This establishes existence, not uniqueness or leastness.

## Semisimple generic fiber restores the minimum theorem

Suppose Λ_K is semisimple, allowing the zero generic fiber. In this case
the closed simple tests alone suffice in the DVR corner theorem.

To prove this, assume the closed right Hom/Ext¹ vanishings for the
simples omitted by e. If a nonzero right Λ_K-simple V were killed by e_K,
choose a Λ-stable full R-lattice L⊂V: generate an R-lattice spanning V
by Λ. Then Le=0, and the preceding π-sequence argument gives
Hom_Λ(L,Λ)=0. Localization would give Hom_{Λ_K}(V,Λ_K)=0, impossible
for a simple over a nonzero semisimple algebra. Thus e_K is full.
Its generic corner is Morita equivalent to Λ_K, proving condition 2.
If Λ_K=0 this condition is vacuous.

In particular the passing corners form the Boolean interval [C,I]. The
corner D=e_CΛe_C is terminal under proper passing-corner reductions.
The common-enlargement proof of the finite-dimensional minimum theorem
now gives independence from the algebra representative. Here is the scope
check that is essential to reusing that proof.

If M∈ref Λ, then

    End_Λ(M)⊗_RK ≅ End_{Λ_K}(M_K)

is semisimple, because M_K is a finite module over a semisimple algebra.
Thus every realizing ring and every finite common enlargement stay within
this domain. They are finite over R and Krull–Schmidt, and finite adjoining
preserves reflexive completion. In a common enlargement the two realizing
corners both contain C, and hence contain their common passing minimum.
Terminality makes the minimum independent of the chosen representative.

**Semisimple generic-fiber theorem.** Among R-linear module-finite algebra
representatives of this reflexive class, proj D is the least compatible
representative, D is unique up to Morita equivalence, and every basic
representative reduces to D up to R-algebra isomorphism. All ring
representatives are of the form

    End_D(D⊕X),       X∈ref D,

where D is basic and repetitions are allowed. In particular the unique
minimal Morita class is also the unique class attaining the least number
of simple modules. The same common-enlargement argument shows that the
object D belongs to add M for every realizing object M under any R-linear
equivalence. No finite reflexive-type or Gorenstein assumption is used.

### The finite free case: two socles suffice

Suppose also Λ is R-free, and write Λ̄=Λ/πΛ. Every Λ-simple is a
Λ̄-simple. Central regular-element change of rings gives

    Hom_Λ(S,Λ)=0,       Ext¹_Λ(S,Λ)≅Hom_{Λ̄}(S,Λ̄),

and likewise on the left. In degree one this can be seen directly by
applying Hom_Λ(S,−) to 0→Λ --π→Λ→Λ̄→0: π acts as zero on
Ext¹_Λ(S,Λ) since it annihilates S.

For an R-free algebra with semisimple generic fiber, C is therefore just
the union of the labels in the right and left socles of Λ̄. The Ext²
groups of Λ are unnecessary. This includes orders in semisimple
K-algebras, a narrower class than arbitrary module-finite R-algebras.

## Explicit failure for finite free algebras with hereditary generic fiber

The following construction works over every complete DVR, in any residue
characteristic. It gives two non-Morita-equivalent minimal representatives
in one reflexive-equivalence class.

### A pair of rank-17 algebras

For a 3×2 matrix D=(d_ij) of nonnegative integers, define A(D) by vertices
a₁,a₂,a₃,c,b₁,b₂ and arrows

    x_i:a_i→c,       y_j:c→b_j,       z_ij:a_i→b_j,

with relations x_i y_j=π^(d_ij) z_ij. Path multiplication here means
first x_i and then y_j. There are no paths of length three. The six
idempotents and the eleven arrows form an R-basis, so A(D) is free of
rank 17. Its generic fiber is the path algebra KQ of the quiver having
only the five arrows x_i,y_j; each z_ij is eliminated after inverting π.

Set

             [0  0]                  [0  3]
    D₊ =     [1  0],       D₋ =      [0  2],
             [3  0]                  [0  0]

and A₊=A(D₊), A₋=A(D₋). Both algebras are basic: their semisimple
quotients are k⁶ and all primitive endomorphism rings are R.

### A common rank-25 algebra

In the matrix algebra M₇(K), with indices a₁,a₂,a₃,c,d,b₁,b₂, take the
following R-subalgebra Γ. Each displayed entry means that R-submodule
of K; a blank entry is zero.

    [ R  0  0   R     R  R   R    ]
    [ 0  R  0   πR    R  R   πR   ]
    [ 0  0  R   π³R   R  R   π³R  ]
    [ 0  0  0   R     R  R   R    ]
    [ 0  0  0   π³R   R  R   π³R  ]
    [ 0  0  0   0     0  R   0    ]
    [ 0  0  0   0     0  0   R    ].

This is closed under multiplication. For example, writing u=(0,1,3),
the middle two by two block is [[R,R],[π³R,R]], a source row into that
block is [π^(u_i)R,R], its two outgoing columns are [R,R]ᵗ and
[R,π³R]ᵗ, and the source-to-sink entries are R and π^(u_i)R.
The inequalities 0≤u_i≤3 verify all products involving this block;
all other products are diagonal actions or zero. It is free of rank 25.
The displayed diagonal idempotents are primitive and pairwise inequivalent;
the only generic pair of equivalent positions is c,d, whose two integral
off-diagonal products lie in π³R. Hence Γ is basic with seven simples.

Let e₊=1−e_d and e₋=1−e_c. Choosing the displayed generators of each
matrix entry gives

    e₊Γe₊≅A₊,       e₋Γe₋≅A₋.

For e₊ the two source-to-sink multiplication coefficients are π^(u_i),1;
for e₋ they are 1,π^(3−u_i), exactly the displayed matrices D₊,D₋.

### Both corner restrictions are reflexive equivalences

We verify the closed simple tests by inspecting Γ̄=Γ/πΓ. On the right,
multiplication by E_{c,b₂} injects Γ̄e_c into Γ̄e_{b₂}: each nonzero
entry in column c has exactly the same R-valuation as the corresponding
entry in column b₂. Multiplication by E_{d,b₁} similarly injects Γ̄e_d
into Γ̄e_{b₁}. Both multipliers are radical elements, so neither c nor d
occurs in the right socle.

On the left, multiplication by E_{a₁,c} injects e_cΓ̄ into e_{a₁}Γ̄,
and multiplication by E_{a₃,d} injects e_dΓ̄ into e_{a₃}Γ̄. The relevant
row valuations agree, so neither c nor d occurs in the left socle either.
Each a_i does occur in the left socle, since its column has no other
entries; each b_j occurs in the right socle, since its row has no other
entries. Consequently the closed critical set is exactly

    C={a₁,a₂,a₃,b₁,b₂}.

The generic idempotents e₊ and e₋ are full, because c and d become
equivalent after π is inverted. Their generic restrictions are Morita
equivalences. The DVR corner theorem now gives

    ref A₊ ≃ ref Γ ≃ ref A₋.                              (4)

### Minimality and absence of a least representative

The generic fiber KQ of either A₊ or A₋ is hereditary. Each of its
simples has nonzero Hom or Ext¹ into KQ: otherwise dualizing its
projective resolution of length at most one gives an isomorphism of
projectives, whose dual forces the original simple to be zero. Thus the
finite-dimensional corner criterion forces retention of every generic
vertex. Every primitive idempotent of A₊ or A₋ stays primitive at the
generic fiber. Neither algebra therefore has a proper reflexively
equivalent natural corner, and both are minimal compatible representatives.

Inside ref Γ their projective subcategories intersect in add(e_CΓ).
This intersection is not a representative: its generic corner omits the
middle projective type of KQ and fails the generic condition. Since both
larger representatives are minimal and distinct, there cannot be a least
compatible representative. The passing corners of this particular Γ
are exactly e₊, e₋ and 1.

### A ring invariant separates their Morita classes

For A=A(D), let N be its largest nilpotent ideal. It is exactly the
ideal spanned by all arrows: N³=0 and A/N≅R⁶ has no nonzero nilpotent
ideal. Furthermore

    N/N² ≅ R⁵ ⊕ ⨁_(i,j) R/(π^(d_ij))

as R-modules. Its R-torsion length is therefore Σd_ij, equal to 4 for
A₊ and 5 for A₋. The center of each ring is R: commuting with the six
vertex idempotents forces a central element to be diagonal, and the
connected nonzero arrow spaces force all six diagonal scalars to agree.
Thus the torsion length is invariant even under abstract ring isomorphisms,
which can at most induce an automorphism of the center DVR.

The rings are not isomorphic. Basic semiperfect Morita-equivalent rings
are isomorphic, so A₊ and A₋ are not Morita equivalent. This is an
explicit failure of uniqueness of minimal Morita type in the requested
module-finite setting, even with no R-torsion.

## Literature and remaining scope

The localization/centralizer method is classical. The earlier
[source check](2026-09-13-192934-literature-for-the-degree-zero-one-criterion.md)
verifies Cunningham–Rutter–Turnidge, *Rings of quotients of endomorphism
rings of projective modules*, Pacific J. Math. 41 (1972), 647–668,
Theorem 2.6, pp. 656–657, in its right-perfect setting, and checks
finite-dimensional enlargement sources. That right-perfect hypothesis
does not cover DVR orders automatically. The elementary proof above
supplies the precise new scope rather than attributing it to that theorem.
Publisher source: https://msp.org/pjm/1972/41-3/pjm-v41-n3-p07-s.pdf.

The shifted degrees 1,2 from the preceding constant-family result remain
correct for Λ=R⊗_kB when R=k[[π]]. They are not the general DVR formula:
the exact general statement is the closed-plus-generic degree-0,1 test.
For semisimple generic fiber and R-free Λ, degrees 0,1 reduce further to
the two special-fiber socles. No classification of all minimal algebras
in an arbitrary nonsemisimple-generic equivalence class is asserted;
the finite intersection test describes corners of a specified algebra.

## Canonical implications

Claim 87 records the DVR corner theorem, its finite intersection
requirements, and existence of minimal compatible corners. Claim 88 gives
the canonical minimum theorem when the generic fiber is semisimple.
Claim 89 records the explicit non-Morita-equivalent rank-17 minimal pair
with hereditary generic fiber. These settle the existence and general
uniqueness questions over a complete DVR, with a positive semisimple
generic-fiber boundary. They replace the ledger's unresolved general-DVR
minimum statement without altering the earlier constant-family theorem.
