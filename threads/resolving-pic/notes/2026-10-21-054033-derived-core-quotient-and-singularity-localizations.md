# Derived quotients of a finite complete cotorsion pair

Date: 2026-10-21T05:40:33+09:00
Agent: /root/ar_boundary; integrated by /root
Status: proved/agent; not independently audited or owner-checked.
Scope: Artin algebras, with finite modules throughout.

This construction uses completeness and hereditary Ext orthogonality. It
does not require an additional AR hypothesis and does not prove a counting
inequality. The full derived quotient statement is the new structural
consequence; its immediate Grothendieck-group consequences recover the
existing amalgamated presentation.

## Inputs and notation

Let (C,V) be a complete hereditary cotorsion pair in mod A, with
C intersect V = add T. Put

    D = D^b(mod A),   X = D^b(C),   Y = D^b(V),
    S = K^b(add T).

We regard X and Y as their fully faithful essential images in D. For X
this is the derived-inclusion input in
[the derived-inclusion note](2026-10-21-012105-simple-approximations-and-derived-boundaries.md);
the coresolving dual gives Y. The construction and provenance of that
input are retained; it is not re-audited here.

The category C has enough injectives add T, and V has enough projectives
add T. Thus bounded complexes in C admit bounded-below relative injective
resolutions with terms in add T. Also Ext_A^n(C,V)=0 for n>0.

The functor S -> D is fully faithful: T is self-orthogonal, so morphisms
between bounded T-complexes are their homotopy morphisms. Its image is
thick. Indeed S is the category of bounded finite projective complexes
over End_A(T), up to the choice of left/right convention, and is
idempotent complete. A direct summand in D of an S-object comes from a
split idempotent in S by full faithfulness.

All Verdier quotients below are the actual quotients, without silently
taking their idempotent completions. The arguments establish their
equivalences before any such completion.

## A factorization lemma

Every morphism X_0 -> Y_0 in D, where X_0 belongs to X and Y_0 belongs
to Y, factors through an object of S.

Choose a bounded complex of V-objects representing Y_0, supported in
degrees [a,b]. For any C_0 in C, hereditary orthogonality gives

    Hom_D(C_0,Y_0[n]) = H^n Hom_A(C_0,Y_0^bullet).

One can see this by induction on the number of terms of the bounded
complex: the corresponding assertion for one term is precisely the
vanishing of all positive Ext, together with the usual negative-degree
vanishing. Consequently this group is zero for n>b, uniformly in C_0.

Take a bounded-below relative injective resolution I^bullet of X_0 in
the exact category C. Its terms lie in add T. Above the support of the
original bounded complex, the resolution is exact with cycles in C.
For N sufficiently large, write C_N=ker(I^N -> I^(N+1)). Brutal
truncation therefore supplies a triangle in D^b(C)

    C_N[-N] -> X_0 -> I^{<N} -> C_N[1-N],                    (1)

where I^{<N} is bounded and belongs to S. This is just the finite
truncation of the relative injective resolution; alternatively it is
obtained by iterating the enough-injectives construction for a bounded
complex. Only this finite triangle is used in D^b(C).

Take N>b as well. Applying Hom_D(-,Y_0) to (1), the obstruction group is

    Hom_D(C_N[-N],Y_0) = Hom_D(C_N,Y_0[N]) = 0.

Hence Hom_D(I^{<N},Y_0) -> Hom_D(X_0,Y_0) is surjective. This is the
claimed factorization. Arbitrary shifts of X_0 and Y_0 are included in
the statement.

In particular,

    X intersect Y = S.                                    (2)

For the nontrivial inclusion, factor the identity of an object in the
intersection through S. It is then a direct summand of an S-object,
and S is thick.

## The quotient by the core has a semiorthogonal decomposition

Let q:D -> D/S be the quotient functor. The natural functors

    X/S -> D/S,       Y/S -> D/S                            (3)

are fully faithful. For example, a roof between X-objects whose
denominator has cone in S has its middle object in X, since X is
triangulated and contains S. Thus precisely the same roofs compute
morphisms in X/S and in D/S. The same applies to Y.

Write U and W for the two essential images in (3). Then

    Hom_{D/S}(U,W)=0.                                     (4)

Indeed, a roof from an X-object to a Y-object has its middle object in
X. The right-hand map of that roof factors through S by the preceding
lemma, and so becomes zero in the quotient. This argument includes all
shifts and does not infer quotient orthogonality merely from ordinary
degree-zero factorization.

Every finite module M has a special precover sequence

    0 -> V_M -> C_M -> M -> 0,
    C_M in C, V_M in V.

It gives a triangle

    q C_M -> q M -> q V_M[1] -> q C_M[1].                  (5)

Thus every stalk module lies in U*W. This extension product is a
triangulated subcategory: U and W are shift closed, and (4) gives
W*U contained in U*W, since the relevant extensions split. Associativity
of extension products then makes U*W extension closed. It follows that
U*W contains the images of all bounded complexes. Therefore

    D/S = U*W,       Hom(U,W)=0,
    U equivalent to X/S, W equivalent to Y/S.              (6)

This is a stable semiorthogonal decomposition, in the convention that
the decomposition triangle has its U term first and its W term last.
The inclusion of U has a right adjoint, and that of W has a left
adjoint. The two projections send a stalk module as follows:

    q M |-> q C_M,             q M |-> q V_M[1].            (7)

These formulas are independent, up to the canonical isomorphisms of
the decomposition, of the chosen special precover. In particular the
approximation construction becomes a triangulated projection only
after passing to this quotient; no right adjoint X -> D is asserted.

There is no hidden summand issue in using the subcategories in (6).
Each is closed under direct summands that exist in D/S. For instance,
if Z is a summand of a U-object, then Hom(Z,W)=0. In a decomposition
triangle U_Z -> Z -> W_Z, the second map is zero. It follows that
W_Z[-1] is a summand of U_Z; orthogonality forces W_Z=0. Thus Z is in U.
The dual argument treats W.

This also shows that X and Y are thick in D, if that fact has not been
used separately. The inverse image of U under q is exactly X. To see
the equality, lift an isomorphism qZ -> qX_0 to a roof. Its two legs
have cones in S: for the second leg this follows because it becomes
an isomorphism and the kernel of q is S, which is thick. Since X
contains S and X_0, the two triangles put Z in X. Hence X is the
inverse image of the thick subcategory U; similarly for Y.

## Quotient equivalences and singularity localizations

The semiorthogonal decomposition gives natural equivalences

    D/X equivalent to Y/S,
    D/Y equivalent to X/S.                                (8)

For example the projection onto W kills U and identifies the Verdier
quotient (D/S)/U with W. Quotient transitivity gives the first
equivalence in (8). These are equivalences of the uncompleted Verdier
quotients.

Put P_A=K^b(proj A), which lies in X. The inclusion induces a fully
faithful functor

    X/P_A -> D/P_A.

The same roof argument as in (3) proves full faithfulness. Quotient
transitivity and (8) identify its Verdier quotient as

    (D/P_A)/(X/P_A) equivalent to Y/S.                     (9)

In intrinsic terms this is a localization sequence

    D_sg(C) -> D_sg(A) -> D_sg(V),                         (10)

where D_sg(C)=D^b(C)/K^b(proj A), whereas
D_sg(V)=D^b(V)/K^b(add T) uses the relative projectives of V.
The first arrow is fully faithful; the second is the Verdier quotient
by its image. On a stalk module its value is V_M[1] in D_sg(V).
No fully faithful section of the second arrow is asserted.

Dually, putting I_A=K^b(inj A), one obtains

    D_cosg(V) -> D_cosg(A) -> D_cosg(C),                   (11)

where the relative injectives of C are add T, and those of V are the
ambient injectives. The first arrow is fully faithful, and the final
category is the Verdier quotient.

There is a more visibly split version of (10) after killing the core
as well. Put R=thick(P_A,S), which is contained in X. Then

    D/R has the semiorthogonal decomposition
    (X/R, Y/S).                                          (12)

To justify the second embedding in (12), first work in D/S. When one
quotients a semiorthogonal decomposition U*W by a subcategory of U,
the W component remains fully faithful: roofs through that subcategory
do not change maps to W because all its shifted Hom groups to W vanish.
The U component is quotiented by that subcategory. Apply this to the
image of R. Equivalently, (12) decomposes

    D_sg(A) / thick(image T)

into D_sg(C)/thick(image T) and D_sg(V).

The natural inclusion Y -> D does not in general descend to a functor
Y/S -> D_sg(A). It does so exactly when T has finite ambient projective
dimension: this is the condition that its values on S vanish. Under
that additional condition S is contained in P_A, R=P_A, and (12)
is already a semiorthogonal decomposition of D_sg(A). This is a
condition for that natural section, not a claim that all possible
sections are excluded otherwise.

## Finite ordinary generators

Claim 32 supplies finite ordinary resolution generators for C, and its
dual supplies finite ordinary coresolution generators for V. If E and
F are such objects, their summands classically generate X and Y,
respectively: first resolve or coresolve the objects, then build bounded
complexes from their terms. Thus the two components of (6) have finite
classical generators, the images of E and F.

The uniform lengths of these ordinary resolutions are not needed in
the construction above. In particular they do not make the inclusion
X -> D admissible, or identify either quotient with a finite module
category. The ordinary bounded-complex relation presentation of claim
32 remains the appropriate presentation of K_0(C).

## The numerical boundary

Write

    K_C=K_0(C), K_V=K_0(V), p=s(A), i=|T|,
    t_C:Z^i -> K_C, t_V:Z^i -> K_V,
    t_A:Z^i -> G_0(A)=Z^p.

The individual homomorphisms t_C and t_V need not be injective.
Only their joint signed map (t_C,-t_V) is injective, by the established
Hom-pairing result. No individual injectivity is used above.

The decomposition (6) gives

    coker(t_A) equivalent as a group to
    coker(t_C) direct-sum coker(t_V).                      (13)

Here and below the groups are the ordinary Grothendieck groups of the
uncompleted quotients. Equation (13) is already a consequence of the
existing exact amalgamated presentation

    Z^i -> K_C direct-sum K_V -> Z^p -> 0.

For example, let r=(p+i)/2 and let a,b,c be the respective rational
ranks of t_C,t_V,t_A. Taking ranks in (13) gives

    p-c = (r-a)+(r-b), equivalently a+b=i+c.                (14)

This is not a new inequality toward p=i. The core map to the ambient
group has kernel ker(t_C)+ker(t_V), so (14) also follows directly from
the amalgamated presentation and joint injectivity.

Likewise (10) yields the exact sequence

    K_C / <[proj A]>
       -> coker(C_A)
       -> K_V / <[T]> -> 0,                               (15)

where C_A is the ordinary projective Cartan map. The last arrow sends
the class of M to -[V_M] modulo the core. Already before quotienting by
the projectives, (8) gives

    coker(K_C -> G_0(A)) isomorphic to K_V / <[T]>.

Thus (15) is also induced by the known amalgamated presentation. The
new categorical localization does not supply independence of the
projective classes in K_C, injectivity of the first arrow in (15), or
an inequality comparing the rank of its source with the rank of the
kernel of the projective Cartan map.

The two extreme pairs illustrate the distinction. For
(C,V)=(proj A,mod A), (6) is (0,D_sg(A)). For
(C,V)=(mod A,inj A), it is (D_cosg(A),0). Over the radical-square-zero
self-injective two-cycle algebra, both p and i are two and the Cartan
matrix has all entries one. The relevant nonzero quotient has
Grothendieck group of rank one. These are the existing elementary
boundary examples; they show that a nonzero singular quotient or a
singular boundary Cartan matrix is compatible with counting.

Statements (6), (8), and (10)--(12) make the approximation
data into exact derived quotient statements, but do not control the
remaining numerical relation directions. No homological finiteness,
Hom-finiteness, AR structure, or idempotent-completion invariance for
these Verdier quotients is being assumed.

## Provenance and files

The factorization and quotient construction are by /root/ar_boundary.
The derived embeddings, finite ordinary generators, exact-rank formula,
and amalgamated K_0 presentation are previously established inputs from
the canonical notes cited above and claims 22 and 32. This is constructive
proof development, not an independent audit of those inputs. No
literature novelty claim is made. No computation or data output was
used.

## Canonical implications

A finite complete hereditary pair gives a stable semiorthogonal
decomposition after quotienting the bounded derived category by the core,
and singularity/cosingularity localization sequences before idempotent
completion. Its immediate K_0 consequences recover the established
amalgamated presentation, without adding a count inequality. A natural
section of the singularity localization requires finite ambient projective
dimension of T.
