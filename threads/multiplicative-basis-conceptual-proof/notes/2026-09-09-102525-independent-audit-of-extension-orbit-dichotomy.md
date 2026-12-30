Date: 2026-09-09T10:25:25+09:00
Audit completed: 2026-09-09T10:09:26+09:00
Agent: Codex /root/ext_submodule_audit

# Independent audit of the fixed-endpoint extension-orbit dichotomy

Audited proof: [2026-09-09-102525-fixed-endpoint-extension-orbits-and-nonuniseriality.md](2026-09-09-102525-fixed-endpoint-extension-orbits-and-nonuniseriality.md),
read as a frozen scratch candidate before durable promotion.
The cited block and subbimodule constructions were checked at the level of
their compatibility and radical arguments, including the current proof in
`threads/multiplicative-basis-conceptual-proof/notes/2026-09-09-094028-extension-subbimodules-and-ambient-radical-loss.md`.
No classification, literature theorem, computation, or canonical claim was
used as evidence for the candidate.

## Verdict and scope

The argument passes as stated. For fixed nonzero indecomposable U,V with
`Hom_A(U,V)=0`, every nonsplit extension has indecomposable middle term,
and middle-term isomorphism classes are exactly the endpoint-unit orbits
on E. If E is uniserial as an endpoint bimodule, there are exactly
`dim_k E+1` middle-term isomorphism classes. Otherwise there is an affine
k-family of pairwise nonisomorphic indecomposable middle terms with these
same endpoints. The proof works in characteristic two.

This is a theorem about a pair already satisfying the stated hypotheses.
It supplies no compression theorem for decomposable endpoints and no
existence theorem for a suitable pair in an arbitrary representation-infinite
algebra. The candidate's final reference to the separate finite-quotient
problem is only a scope statement and was not used as a mathematical input.

## Endpoint-unit orbits and nonsplit indecomposability

Write the extensions as `0→U→M→V→0` and `0→U→M′→V→0`. Any A-map M→M′
preserves the designated copy of U because its composite from that copy to
the quotient V is zero by `Hom(U,V)=0`. If the middle map is an isomorphism,
the inverse has the same preservation property, so its endpoint maps are
inverse to the first endpoint maps. Those maps are units in End(U) and
End(V). The pushout/pullback compatibility equation is consequently the
usual endpoint-unit orbit relation. Conversely that orbit relation gives
an isomorphism of extensions after changing the endpoint identifications,
and therefore an isomorphism of their middle terms. The use of an inverse
in the right endpoint action is merely the chosen group-action convention.

For a nonsplit extension, let h be an idempotent endomorphism of M. Its
induced endomorphisms p of U and s of V are idempotents. Since the endpoints
are indecomposable, each is zero or identity. If they differ, the extension
compatibility equation has one side the original nonzero class and the
other side zero, which is impossible. If both are zero, there is a map
g:V→U with h equal to the composite `M→V→U→M`. Its square is zero because
the quotient map kills the designated submodule. Idempotence then gives
h=0. If both are identities, apply the previous case to 1−h, obtaining
h=1. Thus End(M) has no nontrivial idempotent, which is equivalent to
indecomposability of the finite-dimensional module M. The zero Ext class
has the split middle term U⊕V, which is decomposable because both endpoints
are nonzero.

## The bimodule radical and one-sided uniseriality

The endpoint endomorphism algebras R,S are finite-dimensional local
k-algebras, with residue fields k. In `Λ=R⊗S^op`, the ideal
`J_R⊗S^op+R⊗J_(S^op)` is nilpotent and has quotient k, so it is `J_Λ`.
The two summand ideals commute; no characteristic-sensitive binomial
argument is necessary. In particular Λ is local and its unique simple
module has k-dimension one.

Both `J_R E` and `E J_S` are Λ-submodules: the endpoint radicals are
two-sided ideals, and the two endpoint actions commute. If E is uniserial,
these submodules are comparable. Their sum equals `J_Λ E`, so one of
them equals that sum. Suppose it is `J_R E`; the other case exchanges the
sides. Since `E J_S⊆J_R E`, commutation of the two actions gives
`(J_R^j E)J_S⊆J_R^(j+1)E` for every j. Induction now proves
`J_Λ^jE=J_R^jE`: applying J_Λ to the latter expression adds its left and
right radical actions, the latter already contained in the former.

Every nonzero layer of the Λ-radical filtration of a uniserial E is a
simple module. Indeed, it is semisimple and still uniserial, so it cannot
have two nonzero simple summands. Its dimension is therefore one. These
are the very same layers of the R-radical filtration. For a nonzero left
R-submodule N choose j with `N⊆J_R^jE` but `N⊄J_R^(j+1)E`.
One-dimensionality gives `N+J_R^(j+1)E=J_R^jE`. Nakayama applied to
`J_R^jE/N` yields `N=J_R^jE`. The zero submodule is a radical power by
nilpotence. This proves uniseriality on the left, with no unstated
commutativity hypothesis on R or S.

## Exact orbit count

For a nonzero vector x in the jth layer stratum, its cyclic R-submodule
is `J_R^jE`, either by the preceding submodule characterization or by
Nakayama applied to that radical power. If x,y lie in the same stratum,
then y=rx for some r∈R. The element r cannot lie in J_R, since that would
put y in the next radical power. Hence r is a unit. Thus the unit group
on the chosen uniserial side is transitive on each nonzero stratum.

Endpoint units preserve each Λ-radical power: every such power is an
endpoint subbimodule, and multiplication by the unit and its inverse gives
equality. The combined unit action therefore cannot join different strata.
Each nonzero layer has dimension one, and there are exactly dim_k E such
layers. These give precisely dim_k E nonzero orbits, with one additional
zero orbit. The proved orbit correspondence gives the claimed number of
middle-term isomorphism classes. When E=0, only the split class remains,
so the same formula applies.

## Infinite alternative and characteristic

If every nonzero Λ-radical layer of E had dimension one, the same
Nakayama argument applied to Λ-submodules would make E uniserial.
Consequently a nonuniserial E has some radical power E0 whose own top
`E0/J_ΛE0` has dimension at least two. Choose representatives e1,e2
independent in that quotient. The subbimodule construction yields the
extensions with classes `e1+λe2` for λ∈k by using the Kronecker objects
`(k,k;1,λ)`. Its compatibility argument is applicable within E0, regardless
of whether these classes survive in the top of the whole E. It proves
pairwise nonisomorphism of the middle terms; the affine dependence comes
from the fixed derivation representatives in the block matrices.

Alternatively, nonisomorphism follows directly from the orbit result:
endpoint units act on `E0/J_ΛE0` by nonzero scalar multiplication. An
equality between the classes of `e1+λe2` and `e1+μe2` first forces the
scalar to be one by the e1 coefficient, then λ=μ by the e2 coefficient.
These extension classes are nonzero, so the earlier idempotent argument
already proves their middle terms indecomposable.

An algebraically closed field is infinite, including in positive
characteristic. Thus the affine family is infinite. No division by 2,
sign distinction, or characteristic-dependent structure theorem appears
in either half of the dichotomy.

## Addendum: the numerical sufficient test

Checked on 2026-09-09T10:22:43+09:00 after its insertion into the candidate.
The additional inequality is correct. A nonzero E uniserial on the left
has a one-dimensional top as an R-module. Any lift x of a nonzero top
vector generates E by Nakayama, so `R→E`, `r↦rx`, is surjective and
`dim_k E≤dim_k R`. If E is instead uniserial on the right, the analogous
surjection from S gives `dim_k E≤dim_k S`. The previously proved
one-sided uniseriality alternative therefore yields
`dim_k E≤max(dim_k R,dim_k S)` for every uniserial E. The zero module
satisfies the inequality as well.

Its contrapositive gives exactly the stated sufficient test for
nonuniseriality, under the original indecomposable and Hom-separation
hypotheses. It is not necessary: the checked A(4,3) detector has Ext
dimension two and endpoint End dimensions two and two, but its Ext
bimodule is a two-dimensional semisimple module and hence nonuniserial.
No equivalence or universal pair-existence statement follows from this
numerical bound, and the proof works in every characteristic.
