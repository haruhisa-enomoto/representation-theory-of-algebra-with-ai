# A pseudo-Anosov Serre functor and Harder–Narasimhan filtrations

Date: 2026-12-16T11:12:39+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use the [category obtained by inverting the embedding](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md).
Its heart 𝓗 is a union of full wide subcategories 𝓗_m equivalent to
finite A-modules. Inclusions between consecutive stages act by F. Let Φ
be the degree twist. It acts on the triangulated category 𝒱 by its Serre
functor followed by [−d]. Use any field and the five levels of the
[simplified construction](2026-12-12-gorenstein-symmetry-simplified-proof.md),
taking the matrix parameter sufficiently large.

In K₀(𝓗) let p be the coordinate at the source and r the sum of all
coordinates, in the basis of the initial stage. At stage zero these
are the source dimension and the total dimension. They extend to 𝓗
by the integral inverse of the multiplicity matrix. In particular they
need not be positive on the larger category. Write

    τ = σ+2,          λ+1/λ = τ,       λ>1,
    w = r−λp,         ρ = r−p/λ,       Z = w + i ρ.                    (1)

**Theorem.** On 𝒱 there is a locally finite Bridgeland stability
condition with this central charge and heart 𝓗. It has the support
property relative to the rank-two lattice (p,r). The shifted Serre
functor Φ is pseudo-Anosov with stretch λ. More precisely

    Z(ΦX) = λ⁻¹ Re Z(X) + i λ Im Z(X),

and Φ transports the slicing by the increasing lift of the argument
map fixing phase zero. The diagonal action gives an isometric real
line for the Bridgeland metric, on which Φ acts by translation of
length log λ. For each nonzero object, mass grows at exponential rate
log λ in both time directions. The same stability construction works
on Dᵇ(𝓗) with its twist, without asserting that twist is a shifted
Serre functor there.

Here are two concrete features.

* For each X∈𝓗 and each positive lower phase bound, all subobjects of
  X whose central charges have at least that phase already occur in
  one finite stage. Thus its Harder–Narasimhan filtration stabilizes
  after finitely many iterations. No ascending or descending chain
  condition on the heart is available.
* The old simples and all their twists are stable in this heart
  without simple objects. At a single phase the category of semistable
  objects contains as a Serre subcategory the finite-dimensional
  representations of a free associative algebra on n generators, where
  n is the number of vertices. In particular the hyperbolic action
  coexists with stable families of arbitrarily large dimension.

## 1. Measuring failure to be a submodule

The main point is a lower bound for w on subobjects. Write
D_X(E) for the sum of E and the images of E by the individual arrows of
the ordinary presentation, where E is any family of subspaces of the
vertex spaces of X. Put

    δ_X(E) = dim D_X(E) − dim E.

This is one step of closing under arrows. It vanishes precisely for
submodules. The dimensions are ordinary sums over vertices. When
working at one step X→F X, use p,r,w,ρ for the stage coordinates.

Take an arbitrary family E in F X. Its space at p is a subspace of
⊕X_i. Let P_i be the projection of this subspace into X_i, and put
b=dim E_p, e=Σ dim P_i, so b≤e. Use the following two features of
the actual matrices.

1. At v≠p the space D_{F X}(E)_v contains the subspace B_v consisting
   of all z_v common copies of ⊕P_i and the extra copy of P_v. This
   uses the individual units directly from p, one for each label and
   target coordinate. At p it is E_p.
2. There is a fixed number h of families of arrows, independent of
   the large matrix parameter, with the following property. On the
   first step 0→1 of the line, for each family one arrow Y acts on the
   common input H⊗(⊕X_i) by a row of the old arrows in the family.
   The outputs are at the **same** common coordinate x of vertex 1
   in their respective output labels. Other columns are zero. As the
   families vary these entries include a generating set of all the
   old arrows.

For the second feature see Part 1, “Providing the paths” in the
simplified proof. The paths q_α there are Y₁ A_{0,h'} for the chosen
columns h'. A common input column is obtained by a single incoming
unit. The scalar units, incoming rows, transposed outgoing columns and
transposed step columns give the families. Concretely the scalar units
outside the large spaces give a fixed number, one row handles an
entire family indexed by a basis of H, and one row handles all tags at
one step. Thus h is bounded with the number of levels and the line
length fixed. The extra output position exchanged in that proof is
distinct from x. Take λ>4(h+1), which is possible with precisely the
same construction.

Let R be the sum of the excess dimensions of D_{F X}(E)_v over B_v
for v≠p, and put δ=δ_{F X}(E). Then

    δ_X(P) ≤ R + h δ.                                                (2)

Indeed the common space H⊗(⊕P_i) at vertex 0 is contained in D_{F X}(E)_0.
Its intersection with E_0 has codimension at most δ in that common
space. Every one of the h rows takes this intersection into D_{F X}(E)_1.
On the whole common space, the sum of the row images modulo B_1
has dimension δ_X(P), because they output at x, where B_1 has precisely
⊕P_i. Restricting the domains loses at most hδ in dimension. The
restricted images together cost at most the excess at vertex 1.
This proves (2). No bound on the number of individual arrows is needed.

Counting the baseline spaces gives the identity

    r(E)+δ = b + (σ+1)e − p(P) + R.

Since τ=λ+λ⁻¹ it becomes

    w(E) = λ⁻¹ w(P) + (λ−1)(e−b) + R − δ.

Combining these two estimates gives

    w(E)+2δ ≥ λ⁻¹(w(P)+2δ_X(P))
                + (λ−1)(e−b) + (1−2/λ)R + (1−2h/λ)δ.               (3)

All three error terms have coefficients greater than one half. If E
is a submodule and e=b and R=0, then P is a submodule by (2), and E
is exactly F P. Indeed at the source equality gives the whole direct
sum of projections and at the other vertices it gives precisely B_v.

## 2. Bounded phases occur at a finite stage

First take X at stage zero. A subobject U of X in 𝓗 can be represented
by a submodule of F^m X at some least m≥0. Apply (3) successively,
using the projected families at the previous levels even when they
are not submodules. Since w(F X)=λ⁻¹w(X), its value on U as a class
in 𝓗 is λ^m times the last-stage value. The last projected family
in X has w at least −(λ−1)dim X_p. If m>0 the first step downwards
costs at least one half by minimality. Thus

    w(U) ≥ −(λ−1)dim X_p + ½ λ^m                  when m>0,           (4)

and the same lower bound without the last summand holds for m=0.
In particular the subobjects of fixed X have w bounded below.
Moreover 0<ρ(U)≤ρ(X) for nonzero U. A positive lower bound on
arg Z(U) gives an upper bound on w(U), and (4) then bounds m.
For X in a later stage, apply the same argument in those coordinates.
The change to the initial coordinates rescales w and ρ by reciprocal
positive constants and preserves the order of phases.

A charge in the upper half-plane has phase arg Z divided by π.
Every nonzero object has a nonzero subobject of largest phase.
Indeed test subobjects of phase at least its own, all in one stage,
where there are only finitely many possible dimension vectors.
Among the maximal-phase subobjects take one of maximal ρ. It is
semistable. Every nonzero subobject of its quotient has smaller phase,
by considering the inverse image and using additivity. Repeat in that
quotient. This process terminates. Every nonzero prefix of the filtration
has phase at least that of the initial object, since the remaining
quotient has phase no larger than the last factor of the prefix.
All such prefixes therefore lie in one finite stage, where strict
chains are bounded in length. This proves the Harder–Narasimhan
property and also the asserted stabilization. Indeed a given finite
filtration with semistable factors stays such in every stage containing
it, as the ambient subobjects include the subobjects seen at each stage.

## 3. The hyperbolic action

By the bounded-heart construction of stability conditions the filtration
gives a slicing. The two real coordinates of Z form an invertible real
linear map on the quotient lattice (p,r)≃ℤ². This gives the support
property on this lattice and proves local finiteness directly. In any
sector of phase width <1, projection of each semistable ray onto the
central ray is at least a fixed positive multiple of its norm. Nonzero
lattice vectors have norms bounded away from zero. Thus the projection
counts strict factors in that sector with a positive lower bound, as
required for finite length. For the original Euler parameters (p,r)
also gives the numerical lattice of 𝒱. On the initial stage its Euler
pairing is E+(−1)^d(ET₀)ᵗ, whose rank-two quotient is nondegenerate
by the [original calculation](2026-12-16-103736-prescribing-the-euler-form-and-the-ordinary-cartan-group.md#3-original-parameters).
The same pairing persists in the union. With other enhancements we
specify the lattice (p,r) independently of any Euler radical.

On this lattice Φ acts by (p,r)↦(r,τr−p). Therefore it acts on
(w,ρ) as (w/λ,λρ). This linear map preserves the upper half-plane
and the order of arguments. Since Φ is an exact autoequivalence of
the heart, it transports semistability and the whole filtration by
this change of phases. This is the pseudo-Anosov equation, with lift
fixing phase zero. In particular if a nonzero object has semistable
factors of charges w_j+iρ_j, then

    mass(Φ^m X) = Σ_j √(λ^{-2m} w_j² + λ^{2m} ρ_j²).

Neither coordinate of a nonzero semistable can vanish, by irrationality
and the lattice. This proves both exponential rates, including objects
of zero total class.

For the metric assertion, let σ_s have charge
e^{−s}w+i e^s ρ and phases given by this same increasing rescaling.
The semistables are unchanged and the same factors compute mass.
The log mass ratios are bounded by |s−t| between σ_s and σ_t.
The derivative of the argument of a rescaled vector has absolute
value at most 1, by 2|ab|≤a²+b², so the phase changes are bounded
by |s−t|/π. The bound on log mass is attained as a supremum using
the iterates Φ^m of any nonzero semistable, whose directions tend
to the imaginary axis. Thus the Bridgeland distance is exactly
|s−t|. With the left action on stability conditions by transport,
Φ sends σ_s to σ_{s−log λ}. No point of the same component can
have smaller displacement: compare its m-fold displacement with
m log λ by the triangle inequality and divide by m.

## 4. Stable objects from the finite stages

There is a useful sufficient condition for stability to survive every
stage. Suppose X is a nonzero A-module with p(X)>0, put c₀=r(X)/p(X),
and suppose that for every subspace U of X_p the submodule AU generated
by U is spanned by U and its images under **single** arrows from p.
This holds in particular on the first two vertices. Suppose X is
semistable at stage zero. For objects with p>0 the phase increases with
p/r, as is immediate from (1). Hence for every family P of vertex
subspaces of X one has

    r(P) − c₀ p(P) + δ_X(P) ≥ 0.                                   (5)

Indeed the one-step enlargement contains A P_p, with precisely the same
p-space, and this submodule satisfies the inequality without an error.

Define c_{j+1}=τ−1/c_j and a₀=1, a_{j+1}=1+h a_j/c_j. One has
c_j=r(F^j X)/p(F^j X) and c_j≥τ−1 for j≥1. Thus a_j≤1+h for
all j, and a_j<c_j for j≥1. The counting formula of §1 gives

    r(E)−c_{j+1}p(E)+a_{j+1}δ
      ≥ (r(P)−c_j p(P)+a_j δ_X'(P))/c_j
            + (c_{j+1}−1)(e−b) + (1−a_j/c_j)R,                    (6)

where X'=F^j X and E lies one stage above it, with δ measured there.
Use (2) and the definition of a_{j+1} to absorb the error hδ.
This proves (5) at every later stage with coefficient a_j, so X
is semistable in 𝓗. If c₀>1 then any equal-phase subobject has
R=0 and e=b in (6), hence descends. Repetition brings it all the
way to stage zero. Thus stability at stage zero implies stability
in 𝓗 under these hypotheses.

For X=S_p, c₀=1. Equality still descends down to stage one, and
there the whole object F S_p is generated by its one-dimensional
p-space. Thus no proper subobject of the same phase exists. For
X=S_i with i≠p one can use (4) directly. A subobject first appearing
at m≥1 has w≥λ/2>1 and ρ≤1, hence strictly smaller phase than S_i.
All the simples and their twists are stable.

Finally restrict to the first two vertices p,o. There are n+1
independent arrows from p to o, one per label and one extra, with
no relations supported on those two vertices. Take an isomorphism
on the first arrow and arbitrary operators on the other n after
this identification. The resulting modules are semistable with c₀=2
since every source subspace maps injectively along the first arrow.
Their maps are precisely the intertwiners for n operators. By (6)
every subobject of equal phase descends, and the first arrow is an
isomorphism there and on the quotient. Extensions remain on these
vertices since the stage is extension closed, and the first arrow
in an extension remains invertible. This proves the Serre-subcategory
assertion. The simple representations are stable. In any size l fix
the first two operators as the two opposite shifts on a basis of
length l. They generate all matrix units by taking the projection
to the first position and applying the shifts on both sides. One
can vary the remaining n−2 operators freely, giving (n−2)l² parameters
of pairwise nonisomorphic absolutely stable objects, with the same
description over extension fields.

## Literature and conventions

* [Bridgeland](https://arxiv.org/abs/math/0212237v3), local TeX lines
  1137–1160, 1239–1246 and 1772–1783, for the bounded heart, local
  finiteness and the generalized metric.
* [Dimitrov, Haiden, Katzarkov and Kontsevich](https://arxiv.org/abs/1307.8418v1),
  DHKK15.tex lines 2169–2208, for the rescaling definition and the
  example of a shifted Serre functor on wild Kronecker quivers.
  [Fan, Filip, Haiden, Katzarkov and Liu](https://arxiv.org/abs/1910.12350v5),
  lines 385–421 and 613–644, for the class map and the two definitions
  by mass and by diagonal action. The growth calculation here is direct.
  The category after inverting the embedding has no split generator,
  so it is important to distinguish mass growth from the generator
  entropy calculated on a single stage.
* Local paths are references/items/arxiv/ followed by the versioned
  identifier with old-style slash replaced by hyphen, then
  /source/arxiv-source.tex except for DHKK15.tex named above.

## Canonical implications

The graph gives the two irrational eigenfunctionals. The uniform row
operators give the estimate (2) that turns them into a stability
condition. This uses the actual action of the algebra in the GSC
examples. A positive multiplicity matrix alone was not used to
deduce existence of Harder–Narasimhan filtrations.
