# A graded cusp comparison for the stable two-cycle

Date: 2026-09-16T01:47:07+09:00
Agent: Codex

## Outcome and exact remaining question

This note constructs algebraic Frobenius extriangulated categories
with two nonprojective indecomposables having nonzero stable arrows
in both directions. The construction realizes every pair of
nonnegative projective almost-split multiplicities r,s with r+s>0.
It also proves that the same multiplicity relations are necessary
for arbitrary connected projective-brick input with this specified
stable triangulated category, and calculates all its Hom dimensions.

These are `proved/agent`, not owner-checked. They do not classify
every extriangulated structure with those invariants and do not yet
prove realization for every category with this stable two-cycle.
In particular, equality of Hom dimensions is not being substituted
for matching the four elementary extension realizations.

The new comparison source is the cusp exact category with a
Z/2 grading. Unlike gluing orthogonal stable blocks, this source
already contains both stable arrows and their nonzero actions on
extensions. A precise distinction from the one-nonprojective proof
is that its cross modules can fail to be faithful over the stable
endomorphism algebra. Section 5 identifies the resulting check
which cannot simply be copied from that earlier proof.

## 1. The two-graded cusp exact category

Put H=k[[t²,t³]]=k+t²k[[t]] and M=k[[t]], over any field k.
Give both rings the Z/2 grading determined by deg t=1:

    H_even=k[[t²]],       H_odd=t³k[[t²]],
    M_even=k[[t²]],       M_odd=tk[[t²]].

Let H_i,M_i, i∈{0,1}, be the graded shifts with the element
1 in degree i, and use only degree-zero module morphisms. All
indices below are modulo two; write j=1−i. Multiplication by
t gives maps z_i:M_i→M_j.

The cusp calculations in
[the ungraded cover](2026-09-16-003728-cusp-covers-and-arbitrary-multiplicity.md#1-two-short-exact-sequences-over-the-cusp-ring)
refine by degree. In particular the following are graded short
exact sequences:

    0→M_j --[−t³,t²]^T--> H_i⊕H_j --[1,t]--> M_i→0,          (2)
    0→M_i --[t,−t²]^T--> M_j⊕H_i --[t,1]--> M_i→0.           (3)

Their classes are δ_i and η_i=z_j*δ_i. For the latter
identity, the middle map (a,b)↦(b,a) from (2) to (3),
with first map z_j and last map 1, is a genuine morphism
of short exact sequences. Each formula is degree zero with
the indicated shifts. The grading uses no division by two.

The graded Hom spaces are the appropriate even or odd parts
of End_H(M)=M, Hom_H(H,M)=M, Hom_H(M,H)=t²M and
End_H(H)=H. Apply graded Hom to (2). Restriction has image
the corresponding degree part of t²M, giving

    Ext¹_gr-H(M_i,H_a)=0,
    dim_k Ext¹_gr-H(M_i,M_a)=1                 for every i,a.

The cross-endpoint class δ_i and self-extension class η_i
are bases of these groups. Modulo projective factorizations, the
full endomorphism algebra on M₀⊕M₁ is

    Γ=k(0 --z₀--> 1 --z₁--> 0)/(z₁z₀,z₀z₁).                 (4)

Here the endomorphism ring of each individual object is k and
each cross Hom space is one-dimensional. Sequence (2) gives
ΩM_i≅M_j stably. A graded lift of z_i to the projective
middles, using the same matrix [[0,t²],[1,0]] as in the
ungraded calculation, gives

    z_i^*δ_j=−z_j*δ_i.                                       (5)

We denote this specified stable triangulated category by T₂.
The notation includes its triangles and the action (5), not
merely the additive algebra Γ.

Let B be the full category of finite sums of M₀,M₁,H₀,H₁
in graded H-modules. It is extension-closed. To verify this,
identify extension matrices with stable Hom matrices over Γ,
after the syzygy swap. Eliminate unit entries in matching vertex
blocks by elementary row and column operations. The remaining
entries are radical and split into two independent scalar matrices,
one for each arrow; reduce each by ordinary rank normal form.
Thus every extension is a sum of copies of (2), (3) and splits.
The endpoint operations lift to graded module automorphisms:
invertible matrices modulo t² lift in the t-adically complete
graded endomorphism ring, or by the elementary operations just used.

All resulting middle objects belong to B. The H_i are projective
and injective in B, and (2) supplies enough of both, because
syzygy swaps the two M_i. Hence B is Frobenius exact with
projective-injectives the finite sums of H₀,H₁. Splicing (2)
gives finite-generated projective resolutions in every degree.
The stable category is exactly T₂.

## 2. Free projective morphisms and the finite quotient family

Fix r₀=r≥0, r₁=s≥0 and m=r+s>0. Let A be the
two-object projective category on H₀,H₁. Its augmentation
onto k² kills all coefficients of positive t-degree. Define
a map to S=Mat_m(k) by sending its two vertex identities
to complementary projections of ranks r,s. This is allowed
when one rank is zero: that vertex identity then maps to zero.

Adjoin finitely many free symbols in the projective vertex blocks
whose images span the corresponding blocks of S. Let K be
the resulting free k-linear category, or equivalently the algebra
with its two vertex idempotents. Evaluation gives a surjection

    π:K→S.

Use restricted Yoneda for B into modules over A and extend
scalars to K. Write N_i for the induced modules from M_i
and h_i for the induced projective H_i. The exact category
B_Z of finite sums of N₀,N₁,h₀,h₁ is Frobenius and has
the same extension groups and the tensor images of (2)–(3).
This is the one-block case of the word calculation in Sections
2–4 of [stable-block gluing](2026-09-16-012807-stable-block-gluing.md):
positive words restrict to sums of projectives, which contribute
zero Ext¹ from the old modules. That calculation does not
require the old nonprojective objects to be stably orthogonal.

Let J=ker π and quotient B_Z by the categorical ideal
generated by its projective block components. Chen's selected
injective-to-projective morphism theorem makes the quotient
algebraic and Frobenius with unchanged E. Denote the images
of N_i by X_i and those of h_i by P_i. Its projective
generator P=P₀⊕P₁ has End(P)=S, and after idempotent
completion P_i≅Q^(r_i) for one projective-injective Q with
End(Q)=k.

Here are full cross-Hom calculations, before splitting P. The
right projective module associated with M_i has, modulo the
augmentation ideal of A, one basis element at each vertex:
1 at i and t at j. Tensoring with S therefore gives

    Hom(P,X_i)≅e_i S⊕e_j S≅S

as a right S-module. For maps in the other direction, the
corresponding two basis elements are t² at i and t³ at j
in Hom(M_i,H₀⊕H₁), modulo the left augmentation action.
Consequently Hom(X_i,P)≅S as a left S-module. These are
the actual quotient modules: the categorical ideal components
are right, respectively left, multiplication by J. Thus

    dim C(Q,X_i)=dim C(X_i,Q)=m.                              (6)

Multiplication by z_i on Hom(Q,X_i) has rank r_i: the
coefficient 1 at vertex i goes to t at vertex i in the
other module, while the coefficient t at vertex j goes
to t² and vanishes in the quotient. Dually, precomposition
by z_j on Hom(X_i,Q) has rank r_i.

Every reverse composite P→X_i→P has a coefficient in
t²M inside A and is killed by π. Hence for
I=[Q](X₀⊕X₁,X₀⊕X₁),

    I²=0,       I·C(Q,X₀⊕X₁)=0,
    C(X₀⊕X₁,Q)·I=0.                                        (7)

The stable quotient is unchanged and has algebra Γ in (4).
Each I block is an image of the finite-dimensional tensor
C(Q,X_a)⊗_k C(X_b,Q), so all Hom spaces are finite.
Equation (7) and the stable diagonal k show that each X_i
has local endomorphism ring. They are distinct because they
remain distinct stably, and neither is Q. The idempotent
completion therefore has exactly these three indecomposables:
the finite endomorphism algebra of X₀⊕X₁⊕P has only
these three primitive-idempotent isomorphism classes.

Call the resulting category C_{r,s}. It is connected, since
both cross Hom spaces with Q have positive dimension m.
Its elementary conflations are

    X_j→Q^m→X_i              for the class δ_i,
    X_i→X_j⊕Q^(r_i)→X_i      for the class η_i.                (8)

Their maps are inherited from (2)–(3). The first deflations
and inflations are minimal: their m components are the bases
in (6). The classes η_i are almost split. Indeed radical
endomorphisms of X_i factor through Q, mixed stable arrows
kill η_i because Γ has square-zero radical, and all maps
involving Q kill E. These are exactly the annihilation
properties of an almost-split extension.

Section 3 calculates all remaining dimensions, applying equally
to C_{r,s}. No assertion that these examples exhaust the
structures with these dimensions has entered the construction.

## 3. Constraints on arbitrary projective-brick input

Let C now be any connected Hom-finite, idempotent-complete
k-linear Frobenius extriangulated category with indecomposables
X₀,X₁,Q, projective-injectives add Q, End(Q)=k, and
stable triangulated category identified with T₂. Write

    U_i=C(Q,X_i),       V_i=C(X_i,Q),
    I_{ab}=[Q](X_b,X_a).

All projective reverse composites vanish, so (7) holds. The
cross spaces are modules over Γ. Minimal projective and
injective approximations give conflations

    X_j→Q^(m_i)→X_i,
    dim U_i=m_i,       dim V_j=m_i.                           (9)

There are almost-split conflations

    X_i→X_j⊕Q^(r_i)→X_i.                                    (10)

Their stable middle and endpoints are those of T₂, and their
projective multiplicities r_i can be zero. Let α_i denote
the action of a lift z_i:X_i→X_j on U_i. The lift is
irrelevant to this action by (7). Minimality of the sink in
(10), evaluated at Q, gives

    r_i=dim U_i−rank α_j.

Exactness at U_j⊕k^(r_i) gives

    rank α_i=dim U_j+r_i−dim U_i.

Substitute the first equation and apply the same two equations
with i,j reversed. The result, together with its dual, is

    m₀=m₁=m>0,          r₀+r₁=m,
    dim U_i=dim V_i=m,
    rank(z_i:U_i→U_j)=r_i,
    rank(−∘z_j:V_i→V_j)=r_i.                                (11)

If m were zero, all cross spaces with Q would vanish,
contrary to connectedness. Thus write r=r₀,s=r₁ with
r,s≥0 and r+s=m>0. These are precisely the parameter
values attained by Section 2.

The whole nonprojective Hom matrix is also forced. Put
d_{ab}=dim C(X_b,X_a), with the first index the target.
Apply C(X_b,-) to (9). Its map into C(X_b,X_i) has
image I_{ib} of codimension one, since every stable Hom
block of Γ is one-dimensional. The preceding map into
V_b^m factors through the corresponding one-dimensional
stable Hom block. If b=j it has rank one, from the
identity at X_j. If b=i it has rank one exactly when
precomposition V_j --z_i--> V_i is nonzero, namely when
r_j>0 by (11). Exactness therefore gives

    d₀₁=d₁₀=m²,
    d₀₀=m²+1−1_{s>0},
    d₁₁=m²+1−1_{r>0}.                                      (12)

In particular

    dim End(X₀⊕X₁⊕Q)
      =(2m+1)²                 if r,s>0,
      =(2m+1)²+1               if exactly one of r,s is zero. (13)

This proves (12)–(13) for the constructed family as well.
For example its smallest cases, (r,s)=(0,1),(1,0), have
total dimension ten. The balanced case r=s=1 has dimension
twenty-five. These are symbolic consequences, not census data.

All C_{r,s} are nonexact. If r,s>0, then m≥2 and
the nonzero ideals I_{ii}, of dimension m²−1, are killed
by the projective inflations by (7). If r_i=0, the
inflation starting at X_i in (9) kills the nonzero stable
arrow z_j by the last rank identity in (11). Thus some
inflation is not monic in every case. They are not triangulated,
because Q is a nonzero projective-injective. Nevertheless they
are fully realized by the algebraic construction above.

## 4. Radical projective corners reduce to this comparison problem

Keep the last section's hypotheses except End(Q)=k, replacing
it by a finite-dimensional local S with S/rad S=k.
Let n be the categorical ideal generated by rad S on Q.
As in the previous nilpotent quotient arguments, its four block
types have powers given by J^l, UJ^l, J^lV, UJ^lV,
where U=C(Q,X₀⊕X₁), V=C(X₀⊕X₁,Q), and J=rad S.
Thus n is nilpotent, and C/n has unchanged E and stable
triangulated category. Its indecomposables remain distinct.

The quotient has End(Q)=k. Its nonprojective objects still
have nonzero cross maps, since those are already nonzero
stably. At least one cross space with Q remains nonzero
by Nakayama, and (11) in the quotient then makes both
nonprojective objects attached to Q. Thus it is connected.
The images of the original generator and almost-split
conflations retain their middle objects and extension classes.
It follows that (11)'s multiplicity conclusions hold upstairs:

    m₀=m₁=r+s.

The dimensions in (12) give lower bounds on the corresponding
Hom spaces upstairs. This is only a reduction to a projective-
brick category with the displayed constraints. It is not a
classification of that quotient as C_{r,s}, or a lift of
its algebraicity to C.

## 5. The missing normal form and a genuine faithfulness issue

To extend the comparison to arbitrary input, one would need
maps z_i:X_i→X_j, a_i:P_i→X_i, b_i:X_i→P_i, with
P_i=Q^(r_i), satisfying simultaneously

    z_j z_i=a_i b_i,                                        (14)

and realizing all four classes in (8) by the graded versions
of the cusp maps, including their labels and both E-actions.
This note does not establish those simultaneous normal forms.

One useful tensor calculation identifies why the earlier
one-nonprojective normalization cannot simply be quoted.
Let W_{ab}=U_a⊗_k V_b map onto I_{ab} by composition.
Equation (12) gives kernel dimensions

    dim ker(W₀₁→I₀₁)=dim ker(W₁₀→I₁₀)=1,
    dim ker(W₀₀→I₀₀)=1_{s>0},
    dim ker(W₁₁→I₁₁)=1_{r>0}.                               (15)

Each off-diagonal kernel contains the nondegenerate tensor
formed from the corresponding minimal projective conflation.
But the total kernel has dimension four or three, not two.
When one r_i vanishes, one stable arrow annihilates an entire
cross module, and a generator inflation can kill that arrow
even though it remains nonzero stably. Thus an equation
i(u+z)=0 need not imply u+z factors through projectives.
That implication was load-bearing in the one-object extension-
action check and is not valid here without a replacement.

If quotient normal forms satisfying (14) and the required cross
generation are obtained, their quadratic relation has a compatible
nilpotent correction. On X=X₀⊕X₁ and P=P₀⊕P₁ let
z be off-diagonal and a,b diagonal. Then (14) is z²=ab.
Grade matrix blocks by parity of the two labels. An even
error in the l-th projective radical ideal can be written

    e=aEb+aFbz+zaGb+zaHbz,

with E,H even and F,G odd in the corresponding l-th
projective ideal component. The corrections

    Δz=−aHbz,       Δa=zaG,       Δb=Eb+Fbz−Hbab

retain these parities and send the error into the 2l-th
ideal power, by the exact identity proved in the
[split two-object lift](2026-09-16-010546-split-two-object-realization.md#2-lifting-the-quadratic-relation-through-the-nilpotent-ideal).
This is a conditional lifting tool for the relation, not a
proof of the missing normal forms or extension-label comparison.

## Canonical implications

Retain the graded cusp as a concrete exact-cover source for
the first nonorthogonal stable block. It already contains all
four elementary extensions and the two stable arrows, so this
is different from adding only projective variables to orthogonal
blocks. All pairs r,s≥0 with r+s>0 occur in realized
examples. The parameters and Hom dimensions by themselves are
therefore not a nonembedding test.

The next comparison must resolve (14), the four actual
realizations, and the possible failure of faithful cross action
in the boundary cases r=0 or s=0. Keep this as evidence
and active state rather than a new exhaustive realization claim.
The unrestricted campaign remains open. No computation or data
files were produced.
