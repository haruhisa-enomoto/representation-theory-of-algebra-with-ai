# Two simultaneous multiplicity bounds after removing both lists of stage simples

Date: 2026-12-29T14:19:51+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use the notation of [the removal of the positive list](2026-12-29-141951-removing-every-positive-stage-simple.md) at a sufficiently
late finite stage S of the algebraically closed minimum model, and the
[filtration theorem](2026-12-29-124702-filtrations-at-every-stage-and-inverse-matrices-of-the-two-tilting-faces.md).
Put

    𝒰 = Filt(U_i),       𝒲 = Filt(T_s),
    ℰ₁ = ℰ∩𝒲^⊥,          ℰ₂ = ℰ₁∩{}^⊥𝒰.

Thus 𝒰 and 𝒲 are Serre in H₊ and H₋ respectively. Write I_i in
𝒲 for the object representing Ext¹_B(−,U_i), and I'_s in 𝒰
for the object corepresenting Ext¹_B(T_s,−). The multiplicity
columns in the two categories are v and u. We use that subobjects
of each I_i and quotients of each I'_s form finite distributive
lattices and are distinguished by their classes.

## The bounds

Every exact simple X of ℰ₂ occurs in an ordinary exact sequence

    0 → N → X → P → 0,          N∈𝒰, P∈𝒲.                          (1)

Both N and P are nonzero. For any such sequence, the 𝒰-top of N
and the 𝒲-socle of P are multiplicity-free. For every U_i in
this top and every T_s in this socle one has

    P ↪ I_i,          I'_s ↠ N,         Ext¹_B(T_s,U_i) ≠ 0.

In fact pushing (1) out along any quotient N→U_i gives the indicated
inclusion, and pulling back to any T_s⊂P gives the indicated
surjection. The resulting classes are nonzero for every pair.
Consequently the nonempty supports of this top and socle span a
complete bipartite subgraph of the graph of nonzero extension groups.
Writing H,H' for the matrices with columns v(I_i),u(I'_s), this gives

    e_i ≤ u(X) ≤ H'e_s,                e_s ≤ v(X) ≤ H e_i.

## Proof

First observe that for any K∈ℰ₁ we can divide out its largest
𝒰-quotient in H₊, obtaining an ordinary sequence

    0 → K' → K → N' → 0,                K'∈ℰ₂, N'∈𝒰.

Indeed the kernel belongs to ℰ by subobject closure in H₊.
It has no maps from 𝒲 since its inclusion is then ordinary.
It has no maps to 𝒰 by maximality since 𝒰 is Serre.

It follows that whenever an exact simple X of ℰ₂ surjects in ℰ₁
to a nonzero object Z, the kernel K belongs to 𝒰. Apply the last
sequence to K. The quotient X/K' is in ℰ₁ as an extension of Z
by N', and has no maps to 𝒰 by quotienting X. Exact simplicity
therefore gives K'=0.

Take an ℰ₁-simple quotient E_i(P) of X. Its kernel is in 𝒰 by
the observation. Pulling U_i back in X now gives (1). A nonzero
member of ℰ₂ has nonzero u and v by both Hom conditions.

For any quotient π:N→U_i in 𝒰, form the corresponding pushout

    0 → U_i → Z → P → 0.

The map P→I_i classifying this extension is nonzero since otherwise
X would map nontrivially to U_i. Let D⊊P be its kernel. The lift
of D to Z splits the extension on D. Dividing out this lift gives
the ℰ₁-simple E_i(P/D). Now X→E_i(P/D) is a deflation in ℰ₁.
Indeed its ordinary kernel is an extension of D by ker π and thus
belongs to ℰ, and has no maps from 𝒲 since it embeds into X.
By the preceding observation this kernel must belong to 𝒰.
Its v-vector equals v(D), so D=0. This proves the injection, and
the opposite calculation gives the surjection to N. Applying the
injection to any simple subobject T_s of P proves the assertion
about the extension group.

Finally the linear map

    Hom(N,U_i) → Hom(P,I_i)

takes every nonzero vector to a monomorphism. All those monomorphisms
have the same image, since the subobjects of I_i are distinguished
by class. A pencil of isomorphisms to a fixed nonzero object cannot
have full rank on the projective line over an algebraically closed
field. Thus hom(N,U_i)≤1, and the dual assertion follows as well.

## The submodule in (1) is unique

Let X be such an exact simple and let M be any ordinary submodule.
Then either

    C v(M) ≤ 0          or          A u(M) ≥ A u(X).               (2)

Moreover an ordinary submodule with u(M)=u(X), v(M)=0 is unique.
It is exactly N in (1). Consequently

    Hom_B(N,X)=End_B(N),        Hom_B(X,P)=End_B(P),              (3)

where the identifications are by the inclusion and projection of
(1). No S-linearity condition is imposed here.

We first show that every admissible ℰ-subobject K of X belongs
to 𝒰 or has X/K∈𝒲. If u(X/K)≠0 divide X/K by its largest
𝒲-subobject in H₋. This leaves a nonzero ℰ₁-quotient of X by
the argument for ℰ₁-filtrations. Its kernel belongs to ℰ₁ since
it embeds in X. Thus this kernel belongs to 𝒰 by the observation
in the first proof. It contains K as an admissible ℰ-subobject,
so K belongs to 𝒰 by the Serre property in H₊. The case u(X/K)=0
is immediate.

For an arbitrary M let L be the J-torsion radical of X/M. Write
M' for its preimage in X, let K be the V-torsion radical of M',
and put G₀=M'/K∈G=V^⊥. Then K∈ℰ since K⊆X, and X/K∈ℰ since
it is an extension of (X/M)/L∈J^⊥ by G₀∈J^⊥ and is a quotient
of X∈V. Thus K is an admissible ℰ-subobject with

    [K] = [M]+[L]−[G₀].

By the [projective tests on the shifted interval](2026-12-29-134258-a-hereditary-subalgebra-detecting-the-common-heart.md)
we have

    C v(L) ≥ 0,   −C v(G₀) ≥ 0,     −A u(L) ≥ 0,   A u(G₀) ≥ 0,

with each vector nonzero for nonzero argument. Indeed L and G₀[1]
belong to 𝒟. If K∈𝒰 use v(K)=0 to get the first alternative
in (2), and otherwise use u(K)=u(X) to get the second.

Suppose now that u(M)=u(X) and v(M)=0. In either alternative
we must have L=G₀=0. Thus M=K, and M∈𝒰, X/M∈𝒲 by their
classes. This holds for every submodule of this dimension vector.

If M₁,M₂ were two distinct such submodules, set D=M₁∩M₂ and
R_j=M_j/D. The R_j have the same nonzero ordinary class, and
belong to ℰ since each is a quotient of M_j∈V and embeds into
the opposite X/M_l∈J^⊥. Choose a nonzero map b:R₁→R₂ by the
oriented equal-class test. In (M₁+M₂)/D=R₁⊕R₂ take the graphs
of t b over the affine line, and then their limit at infinity,
and take the inverse images in X. This yields a family of
submodules over the projective line of the same class as M₁.
Explicitly at infinity take ker b ⊕ im b. A vector-space
complement to ker b in R₁ identifies the graph bundle modulo
this fixed kernel with O(−1) tensored by that complement. The
subspaces are submodules at all points, so we have an exact
sequence of vector bundles with B-action

    0 → 𝓜 → X⊗O → 𝓟 → 0

whose left terms in the fibres belong to 𝒰 and whose right
terms belong to 𝒲. The total degree of 𝓜 is −rank b<0.

For such a bundle write deg as the column of degrees on the
ordinary primitive idempotent components. The
[two tilting faces](2026-12-16-133602-the-two-tilting-faces-detected-by-induction-at-a-stage.md)
give

    C v(deg 𝓜)=0,              A u(deg 𝓟)=0.

In fact each upper summand Y_s has all derived Hom to objects
of 𝒰 zero. Its length-one projective resolution therefore gives
an isomorphism of the two corresponding bundles on applying Hom
to 𝓜. Equating degrees tests the Euler class of Y_s, the row
of C v. The lower summands X_i give the rows of −A u on 𝓟
in the same way. Since deg 𝓜=−deg 𝓟, both degree vectors are
zero. This contradicts the graph degree and proves uniqueness.

The injective maps N→X consequently all have image N, and form
a nonempty open set in the Hom space. The quotient argument is
dual. This proves (3).

## An open orbit and indecomposability on at least one side

Let η denote the class of (1) in V₀=Ext¹_B(P,N). Then

    dim V₀ = dim End(N)+dim End(P)−1,

and at least one of N,P is indecomposable. The orbit of η under
Aut(N)×Aut(P) consists precisely of classes giving a nonzero
evaluation on every pair of a simple quotient U_i of N in 𝒰
and a simple subobject T_s of P in 𝒲. Up to scalars there is
one such evaluation per pair of indecomposable summands of N,P,
and these distinct evaluations are linearly independent.

Choose the quotients and subobjects once and denote the resulting
linear evaluations by l_is. Their values lie in one-dimensional
Ext¹_B(T_s,U_i), by the first part and the finite distributive
lattice of I_i, whose socle multiplicities are at most one.
Suppose η'∈V₀ has all l_is(η') nonzero. Then at each such T_s
the restricted class corresponds to a surjection I'_s→N. Otherwise
its image would be killed by some simple quotient in 𝒰.

Write X' for the extension middle of η'. By equal classes there
is a nonzero map X'→X. Indeed both objects belong to ℰ. By (3)
it preserves the given N-submodules. Thus it gives a pair

    a:N→N,      b:P→P,            a_* η' = b^* η.

If a is not onto, take a nonzero simple quotient of N killing a.
After applying this quotient the equality forces b=0 by the
injection P→I_i associated to η. Restricting then to one T_s
forces a=0 by surjectivity for η'. Since Hom(P,N)=0 this
would make the map zero. Hence a is invertible, and so is b
since otherwise restricting to a simple subobject of its kernel
would kill η' there. This proves the open orbit assertion. The
converse follows from invertibility and the first part of the note.

The stabilizer of η consists of the pairs induced by automorphisms
of X, since commuting endpoint maps lift uniquely to the extension
by Hom(P,N)=0. This group is k× since the same argument with η'=η
shows every nonzero endomorphism is invertible. The field is
algebraically closed. This proves the dimension formula.

Normalize l_is(η)=1. The matrix (l_is(η')) has rank one throughout
the orbit, since the top and socle in question are multiplicity-free
and the changes of basis scale its rows and columns. Thus the rank
is at most one for every η' by density. If both N and P had two
or more indecomposable summands, project η to two summand pairs with
distinct endpoints on both sides and add. A two-by-two submatrix
would be the identity, a contradiction.

Finally the scalars on the simple top factors of any one
indecomposable summand of N are identical for every automorphism.
Indeed there are no repeated isomorphism types of summands by the
simple top bound. On the top of one summand its diagonal component
is a scalar plus a nilpotent, and this nilpotent acts by zero on
the multiplicity-free semisimple top. The other summands have
disjoint top supports. Apply the same argument to the socles for P.
By density all normalized evaluations in a fixed summand pair are
therefore equal, and projection to one summand pair proves the
linearly independent assertion.

## Arrows between the new exact simples

For any two such exact simples X,Y use the canonical sequences (1)
with subscripts. Every nonzero f:X→Y factors as

    X ↠ X' → Y' ↪ Y,

where X',Y' are also exact simple in ℰ₂. The first map is an
ordinary epimorphism with kernel in 𝒰, the last an ordinary
monomorphism with cokernel in 𝒲. Both respect the canonical
sequences. The middle map is monic in H₊ and epic in H₋.
In particular

    A u(X) ≥ A u(Y),              C v(Y) ≥ C v(X).

More precisely if h=hom(X,Y)>0, then

    h−1 ≤ (A u(X)−A u(Y))_j      for each j with (A u(Y))_j>0,
    h−1 ≤ (C v(Y)−C v(X))_s      for each s with (C v(X))_s>0.       (4)

The subspace of maps respecting the canonical sequences has
dimension at most one. On a nonzero such map N_X→N_Y is epic
and P_X→P_Y monic. These are exactly the nonzero maps for which
the middle arrow above can be taken invertible. In particular
every nonzero arrow respects the canonical sequences if either
of the two vector inequalities is an equality.

For the proof take the H₋-image Y' of f. This is an admissible
ℰ-subobject of Y by quotient closure in H₋. Thus Y'∈ℰ₁ and
has no maps to 𝒰 since X has none and X→Y' is epic in H₋.
The alternative for admissible subobjects proved above gives
Y/Y'∈𝒲 since Y' is nonzero in ℰ₂. Moreover Y' is exact simple
in ℰ₂. A nontrivial decomposition in ℰ₂ would give an admissible
ℰ-subobject of Y with both nonzero v and quotient with nonzero u,
contradicting the same alternative. Now N_(Y')=N_Y by the uniqueness
just proved. Dually one obtains X' by dividing X by the H₊-kernel
of f. The canonical induced map X'→Y' is epic in H₋ and monic
in H₊, since the extreme sequences are exact in both hearts.

Every nonzero f therefore induces surjections on the L_j projective
tests in H₋, since the last cokernel belongs to 𝒲. It gives
injections on the R_s projective tests in H₊ by the opposite
argument. This gives the vector inequalities. On each indicated
test all nonzero members of the linear space of maps have full
rank. The codimension of the rank-deficient determinantal variety
is the difference of the dimensions plus one, giving (4) by the
projective dimension inequality.

If f respects (1), write a:N_X→N_Y and b:P_X→P_Y. Then
a_*η_X=b^*η_Y, and the argument for the open orbit shows a epic
and b monic. Indeed a simple quotient killing a first gives b=0
by the corresponding inclusion into I_i, then a=0 by restriction
to a T_s, contradicting Hom(P_X,N_Y)=0. Any kernel of b likewise
contradicts surjectivity on restricting to a T_s. Composing a
with any one simple quotient of N_Y now embeds the indicated
subspace into a space of dimension at most one. By the ordinary
snake lemma the kernel and cokernel of f then belong to 𝒰 and
𝒲 respectively, so its middle arrow is invertible. The converse
is immediate by uniqueness of the canonical sequences. Finally
if either vector inequality is an equality, the middle arrow must
be invertible. Indeed its cone belongs to 𝒟, on whose nonzero
objects both projective test lists are nonzero by the shifted
interval result. The extreme arrows only contribute differences
of the same sign. This proves the assertions.

## Detecting the remaining arrows at two maximal extensions

Write F_j=E_j(I_j) and write F'_s for the opposite maximal
extension with sequence 0→I'_s→F'_s→T_s→0. Whenever I_j and
I'_s are nonzero these are exact simples of ℰ₂. In fact F_j
already belongs to ℰ₁ and has no maps to 𝒰 by the nonsplit
extension and Hom(𝒲,𝒰)=0. Its u-vector e_j gives simplicity.
Apply the dual argument to F'_s.

For exact simples X,Y choose T_s in the 𝒲-socle of P_X and U_j
in the 𝒰-top of N_Y. The test at this single pair suffices to give

    Hom(X,Y) ↪ Hom(F'_s,F_j),
    hom(F'_s,F_j) ≤ min((A H')_js, (C H)_sj).

The first map is composition with the canonical arrows from F'_s
to X and from Y to F_j. Indeed pull (1) back to T_s and use the
surjection I'_s→N_X for the first arrow. Its cokernel belongs to
𝒲. For the other arrow use the quotient N_Y→U_j and the map
P_Y→I_j. Its kernel belongs to 𝒰. This proves injectivity by the
two defining Hom vanishings. The dimension bound is (4).

For f:X→Y its failure to respect (1) is measured by the composite
b:N_X→X→Y→P_Y. It is zero exactly when f respects (1).
For the image of f between the two maximal extensions this composite
is just b precomposed with I'_s→N_X and postcomposed with P_Y→I_j,
so vanishing is reflected. For each such b we have

    b_*η_X=0 in Ext¹_B(P_X,P_Y),
    b^*η_Y=0 in Ext¹_B(N_X,N_Y)

by the two factorizations through the extension middles.
In particular the maps between F'_s and F_j respecting (1)
form a one-dimensional subspace when Ext¹_B(T_s,U_j)≠0 and
are zero otherwise. In the nonzero case use the factorization
through the elementary extension of T_s by U_j. In the other case
a map respecting (1) would give a nonzero quotient I'_s→U_j,
which is impossible.

## Any filtration over the stage

Every admissible ℰ-subobject K⊂X either lies in N or contains N.
Indeed refine K and X/K to filtrations by the U_i,T_s. In the
resulting filtration of X all U-factors must occur first, by
the alternative K'∈𝒰 or X/K'∈𝒲 at every intermediate term K'.
The term at the change from one list to the other is N by uniqueness.
In particular, if X admits S then N is an S-submodule and P an
S-quotient, by applying this to any S-composition series. Every
S-linear map between such objects respects the canonical sequences.
Thus Hom between two S-admitting exact simples of ℰ₂ has dimension
at most one when the source belongs to t or the target belongs to f,
by the automatic S-linearity tests.

Even without an action of S on X we have

    Hom(X,T_s)=Hom(P,T_s)       if X∈t,
    Hom(U_i,X)=Hom(U_i,N)       if X∈f.

In fact a nonzero such map to T_s is an ordinary epimorphism with
kernel in ℰ by the quotient lemma of the filtration theorem.
Its kernel must contain N by the filtration just described. Apply
the opposite argument for the other equality.

## Every smaller pair occurs

For every nonzero quotient N' of N in 𝒰 and nonzero subobject P'
of P in 𝒲, pull (1) back to P' and push it out to N'. The resulting
middle X' is again exact simple in ℰ₂.

Indeed all its evaluations at simple quotients of N' and simple
subobjects of P' remain nonzero. This excludes maps from the T_s
and to the U_i by applying the connecting maps. If it had a
nontrivial decomposition in ℰ₂, the preimage in X of the first
term inside the pullback would be an admissible ℰ-subobject
with positive total v-multiplicity and quotient with positive
total u-multiplicity. This contradicts the alternative for
admissible subobjects of X.

In particular at least one of the 𝒰-top of N and the 𝒲-socle of P
is **simple**. Apply the indecomposability result to this choice
of semisimple N',P'. Thus the complete bipartite subgraph above
is always a star or a single edge.
