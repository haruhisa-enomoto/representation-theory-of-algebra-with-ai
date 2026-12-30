# Grothendieck groups from ordered quotients of projectives

Date: 2026-12-27T13:00:02+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## The filtration lemma

Let A be the category of finitely presented right modules over a
right coherent semiprimary ring R. Write J for its radical, P_i for
one indecomposable projective per type, and p for the number of types.
All subobjects under discussion are in A. In particular the module
radical XJ need not be a subobject in A. A local module means one
with simple top.

Assign nonnegative integer heights h_i to the projectives. Suppose
each P_i has a nonzero quotient Q_i in A whose kernel is invariant
under Aut(P_i) and such that

    Hom(P_j,Q_i J) = 0     whenever h_j ≥ h_i.                 (1)

The Hom here is taken in all modules. Then K₀(A) is free with basis
the Q_i. The following stronger statement will allow us to count
redundant summands in presentations.

Let B be an abelian group. To each short exact sequence with
subobject X of Y assign an isomorphism-invariant element c(X,Y) of B,
zero for split sequences, satisfying

    c(X,Y) + c(Y,Z) = c(Y/X,Z/X) + c(X,Z)      for X ⊆ Y ⊆ Z. (2)

For any prescribed b(Q_i) in B there is a unique isomorphism-invariant
function on objects with b(0)=0 satisfying

    b(Y) = b(X) + b(Y/X) + c(X,Y).                            (3)

Use c=0 with arbitrary B to obtain the basis assertion.

### Proof

The complexity of a nonzero module is the lexicographic pair of the
maximum height of a type j with Hom(P_j,X) nonzero, and the Loewy
length (least d with XJ^d=0). Both are bounded and do not increase
on subquotients. Submodules in XJ have strictly smaller Loewy length.
By (1), all proper subobjects of Q_i have strictly lower maximum
height than h_i. Here we use that any proper submodule of a local
module lies in its radical, since J is nilpotent.

Induct on complexity. Suppose X is local with top i. Compare X and
Q_i by a common local quotient W, using epimorphisms from P_i and
dividing P_i by the sum of their kernels. Both kernels lie in P_i J,
so W is nonzero. All constructions with finitely presented modules
are in A by coherence. Write U and V for the kernels from X and Q_i.
Their complexities are strictly below that of X. Set

    b(X) = b(Q_i) − b(V) − c(V,Q_i) + b(U) + c(U,X).          (4)

Here the prescribed value on Q_i is used even if its Loewy length
is larger than that of X.

For any further nonzero quotient W→W' in A the right side is unchanged.
In fact the two expressions b(U)+c(U,X) and b(V)+c(V,Q_i) increase
by the same b(ker(W→W'))+c(ker(W→W'),W), by (2) and induction
on the enlarged kernels. Any two quotient maps from P_i to X differ
by an automorphism of P_i, by lifting and localness. After transporting
by that automorphism the two comparisons can be refined by summing
all the kernels in P_i J. The chosen kernel for Q_i is invariant,
so its comparison is transported by an automorphism of Q_i. Thus
(4) is independent of the maps. It gives the prescribed value for
Q_i itself, by comparing with the identity. For any nonzero quotient
X→X' choose the comparison through a common quotient of X' and Q_i.
Formula (2) and induction on the kernel in X of that comparison give
(3) for X→X'.

For general X choose a finite filtration with local factors. Such
a filtration is given by successive images of partial sums of a
finite projective cover, discarding zero factors. Evaluate (3)
along the filtration, using the just constructed values on local
factors. More explicitly start at zero and at each step Y⊆Z add
b(Z/Y)+c(Y,Z). Subdividing a step by an intermediate object changes
nothing, using (2) and (3) for the factor, with the latter applied
successively inside its proper subobjects. Zero factors may be retained.
Swapping the order of two steps with split two-step subquotient and
complementary intermediate summands changes nothing by (2) and the
vanishing on split sequences.

For precision, two filtrations with terms X_a and Y_b have common
refinements up to these swaps. Take paths of order ideals in the
finite rectangular grid of pairs (a,b), starting with the empty
ideal and adding one cell at a time, and take the sums of X_a∩Y_b
over each ideal. Row and column orders refine the original filtrations.
An adjacent swap of incomparable cells gives complementary summands
modulo the preceding sum. Indeed for an added cell (a,b) all earlier
terms lie in X_{a−1}+Y_{b−1}, and the intersection of that sum with
the cell is already contributed by the two preceding neighbors.
This remains true with either incomparable cell added first.
Linear extensions are connected by such swaps by moving the desired
next cell into position. The new factors are subquotients of the
original local factors, hence are local or have smaller complexity.
This proves independence. Concatenating filtrations of a subobject
and its quotient and using (2) gives (3) in general. The construction
also proves uniqueness, completing the induction.

## Heights from an ambient length category

Let E be a full additive summand-closed extension-closed subcategory
of an abelian length category, with its inherited exact structure.
Assume E is contravariantly finite and has a finite exact projective
generator P. Use basic P=⊕P_i and R=End(P) with composition product.
Use the same notation for projectives of A via evaluation at P.

The ring R is semiprimary. Indecomposables have local endomorphism
rings by Fitting, and the categorical radical on add P is nilpotent.
Here is the length argument. For indecomposables of lengths at most n,
a composite of 2^r−1 radical arrows has image of length at most n−r
for 1≤r≤n. For the induction write a composite as two shorter blocks
of image length at most n−r separated by one radical arrow. If the
length remains n−r>0 then the map from the first image through the
arrow onto the second image is invertible. This splits the first
image into the source of the arrow and the second out of its target,
forcing that arrow invertible. This proves the bound, starting from
the one-arrow case.

For any ambient T, Hom(P,T) is finitely generated over R by composing
a right approximation with a projective deflation. In particular
kernels of maps between finite projectives are finitely generated,
so R is right coherent. Every Hom(P,T) is then finitely presented
by taking the ambient kernel of the chosen map from add P to T.

Define T_i(n) inside P_i in the ambient category as the sum of the
images of all maps P→P_i in the n-th radical power of add P. These
sums are finite sums of some of the images by the length condition.
Put

    h_i = max { n : T_i(n)=P_i },
    Q_i = Hom(P,P_i) / Hom(P,T_i(h_i+1)).

These are nonzero finitely presented quotients. The subobjects
T_i(n) are invariant under all automorphisms of P_i. A radical map
P_j→P_i carries T_j(h_j) into T_i(h_j+1) by composition. Hence for
h_j≥h_i every such map dies in Q_i. This proves (1) by projectivity.
In particular the filtration lemma applies even if R is not right
Artinian. No ambient projective objects are required.
