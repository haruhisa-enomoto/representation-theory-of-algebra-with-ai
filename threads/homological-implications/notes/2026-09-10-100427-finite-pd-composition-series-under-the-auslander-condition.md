# Composition series of finite-pd modules under the Auslander condition

Date: 2026-09-10T10:04:27+09:00
Agent: /root/fresh_nakayama_route
Status: proved/agent; full Sections 2--5, including the companion-matrix extension, independently audited by /root/fresh_gsc_route; the companion-matrix argument also independently checked by /root
Scope: every field; an actual ten-dimensional Auslander--Gorenstein
algebra, not a counterexample to the Auslander--Gorenstein conjecture.

## 1. The closing mechanism being tested

Under the full Auslander condition the exact category E=P^infinity(A)
of finite left modules of finite projective dimension has a finite
injective cogenerator T, as recorded in HI94. A plausible termination
argument would be to use finitely many exact-simple factors in E.
If there were only finitely many exact-simple types, their projective
dimensions would bound the projective dimension of every object of E:
every object has a finite composition series in this exact category,
and finite projective dimension does not increase beyond the maximum
under extensions. This would bound the canonical cosyzygies C_n and
force termination.

The Jordan--Hölder property would be one sufficient way to get this
finiteness. Indeed every exact-simple object embeds admissibly into a
finite sum of T. Under JHP its simple factor would occur among the
finitely many factors of T. The same argument could use the finite
projective generator A and admissible projective covers.

The example below refutes both the proposed finite-simple conclusion
and the stronger JHP step over every field, while
retaining the full Auslander condition. More strongly, the regular
projective module itself has two exact composition series of different
lengths. Rigidity of that object therefore does not repair the step.

## 2. The algebra and its actual Auslander resolution

Let R=k[x]/(x^2). Let B have vertices 1 and 2, arrows

    a:1->2,   b:2->1,

and relation ba=0. Multiplication means composition with the right-hand
path performed first. B has basis e1,e2,a,b,ab, and put

    A=B tensor_k R.

Thus dim_k A=10. Left A-modules are diagrams of left R-modules

    U --f--> V --g--> U,    gf=0.

Write P_i=Ae_i. The indecomposable projectives are

    P1=(R,R; a=1, b=0),
    P2=(R,R^2; a=(0,1)^t, b=(1,0)).                 (1)

Since R is symmetric, the two indecomposable injectives are

    J1=(R,R; a=0, b=1),     J2=P2.                 (2)

These also follow directly by dualizing e_i A. There is a minimal
injective resolution

    0 -> A=P1 direct_sum P2 -> P2^2 -> P2 -> J1 -> 0.
                                                               (3)

For its first embedding, embed P1 into the first P2 by identity at
vertex 1 and the second coordinate at vertex 2, and put P2 identically
into the second copy. The cokernel is

    F2=(0,R).

Embed F2 into the second coordinate at vertex 2 of P2. The cokernel is
J1. Both embeddings are essential: they identify the full A-socles
with those of their displayed injective envelopes. Explicitly the
socle of either P1 or P2 is the simple at vertex 2, represented by
xR in the last vertex-2 coordinate, and the same is true of F2.

The sequence

    0 -> P1 -> P2 -> P2 -> J1 -> 0                 (4)

is a minimal projective resolution: P2->J1 kills its vertex-2 second
coordinate, its kernel is F2, the projective cover P2->F2 has kernel
P1, and all the maps between projectives are radical. Hence pd J1=2.
The terms in (3) have projective dimensions 0,0,2, respectively.
Thus A satisfies the entire Auslander condition, and id(_A A)=2.
The anti-involution fixing e1,e2,x and exchanging a,b identifies A
with Aop, so the other self-injective dimension is also two.

## 3. Exactly which modules have finite projective dimension

For this algebra,

    M=(U,V;f,g) belongs to P^infinity(A)
       iff U and V are finite free R-modules.       (5)

Necessity follows by restricting a finite A-projective resolution to
each vertex. Both components of the projectives (1) are R-free. Over
the local self-injective algebra R, a finite module of finite projective
dimension is free.

For sufficiency there is an explicit length-two relative projective
resolution, valid for every representation gf=0:

    0 -> P1 tensor_R U
      -> (P2 tensor_R U) direct_sum (P1 tensor_R V)
      -> (P1 tensor_R U) direct_sum (P2 tensor_R V)
      -> M -> 0.                                    (6)

The last map is evaluation. On the two middle terms, the maps are

    d1(p tensor u, q tensor v)
       =(p a tensor u-q tensor gv,
         -p tensor fu+q b tensor v),
    d2(z tensor u)=(z b tensor u,z tensor fu).        (7)

Here the right R-actions on P_i are central. The relation ba=0 and
gf=0 give d1 d2=0 directly.

For completeness, exactness can be checked without any flatness
assumption on U or V. At vertex 1 the evaluation term is U direct_sum V,
with map (u,v)|->u+gv. At vertex 2 it is U direct_sum V direct_sum V,
with map (u,v,w)|->fu+v+fgw. The preceding term has components
U direct_sum V and U direct_sum U direct_sum V. There d1 is

    (u,v)       |->(-gv,v-fu),
    (u,u',v)    |->(u-gv,-fu,v-fu').                (8)

These maps surject onto the two evaluation kernels. Their kernels
are precisely (u,fu) and (0,u',fu'), respectively; these are the
images of d2, which is injective at both vertices. This verifies (6).
If U,V are R-free, all its terms are A-projective, proving (5).

In particular findim A=2: (6) gives the upper bound, while (4) gives
the lower bound. The example already satisfies the desired classical
conclusion; it tests an intermediate mechanism for proving it.

## 4. Infinitely many exact-simple objects

Use the inherited exact structure on E=P^infinity(A), and call a
nonzero object exact-simple if it has no nonzero proper submodule
whose inclusion is admissible in E. Besides

    F1=(R,0),      F2=(0,R),

consider, for lambda in k^*,

    M_lambda=(R,R; f=x, g=lambda x).                (9)

All these modules belong to E by (5). They are exact-simple. In fact,
in an admissible subobject N of an object whose two vertex components
are R, both N_i and its quotient at each vertex must be R-free by (5).
The resulting short exact sequence of R-modules splits, so each N_i
is either 0 or R. The possible proper nonzero choices (R,0) and
(0,R) are not subrepresentations of M_lambda, since both x and
lambda x are nonzero. This also proves that F1 and F2 are exact-simple.

If M_lambda and M_mu are isomorphic, their vertex maps are multiplication
by units u,v of R. Commutation with f=x gives u mod x=v mod x;
commutation with g gives lambda(u mod x)=mu(v mod x). The common
residue is nonzero, so lambda=mu.

The same explicit resolution (6) for M_lambda is minimal: in (7) its
matrix entries a,b,x and lambda x all belong to rad A, and its
leftmost nonzero projective is P1. Hence pd M_lambda=2.

The same construction gives infinitely many exact-simple types even
over a finite field. Let p(t) be any monic irreducible polynomial with
p(0)!=0, let r=deg p, and let H be its companion matrix. Put

    M_H=(R^r,R^r; f=x I_r, g=x H).                 (9a)

For an admissible subobject with vertex modules U,V, both inclusions
into R^r split over R by (5). In particular U intersect xR^r=xU,
and likewise for V. The subrepresentation conditions therefore give,
after reduction modulo x,

    Ubar subset Vbar,      H Vbar subset Ubar.

Since H is invertible, dimension forces Ubar=Vbar to be an H-invariant
subspace. Irreducibility of p makes that subspace zero or all of k^r.
The split vertex inclusions then imply that the subobject is zero or
the whole module. Thus M_H is exact-simple.

An isomorphism M_H->M_H' reduces at the two vertices to invertible
matrices Ubar,Vbar with Ubar=Vbar and Ubar H=H' Vbar. Thus H and H'
are similar. Companions of distinct irreducible polynomials give
nonisomorphic modules (and different degrees already give different
dimensions). There are infinitely many such polynomials over every
field: for any finite list p1,...,pm the nonconstant polynomial
t p1...pm+1 has nonzero constant term, and one of its irreducible
factors is different from all listed polynomials and from t.

For M_H, (6)--(7) is still a minimal projective resolution, since every
entry is an arrow or a multiple of x and its nonzero last term is
P1^r. Hence pd M_H=2 for every H. Over finite fields the irreducible
degrees are unbounded, so these exact-simple modules have unbounded
k-dimension 4r, while their projective dimensions remain exactly two.

## 5. The regular projective has composition lengths four and five

The projective cover of M_lambda is P0=P1 direct_sum P2=A.
Its kernel initially has the form

    (R,R^2; a=(-lambda x,1)^t, b=(-x,0)).

At vertex 2 the change of basis (u,v)|->(u+lambda x v,v) identifies
this kernel, for every lambda, with the fixed module

    K=(R,R^2; a=(0,1)^t, b=(-x,0)).                 (10)

Indeed x^2=0 makes the b-map unchanged by this substitution.
Consequently there is an admissible exact sequence

    0 -> K -> A -> M_lambda -> 0.                  (11)

The projective cover of K has again domain A. At vertex 1 it is
(r,s)|->r-xs, and at vertex 2 it is (t,u,v)|->(u,t-xv), in the
projective coordinates (1). Its kernel has components r=xs and
u=0,t=xv, with the a-map identifying the two free parameters and
the b-map zero. Thus this kernel is P1, giving

    0 -> P1 -> A -> K -> 0.                        (12)

The maps induce isomorphisms on tops; both displayed surjections
are minimal projective covers. In particular K has finite projective
dimension one. This also independently recovers pd M_lambda=2.

There are admissible sequences

    0 -> F2 -> P1 -> F1 -> 0,
    0 -> P1 -> P2 -> F2 -> 0,
    0 -> P1 -> K  -> F2 -> 0,                      (13)

where the last two embeddings are identity at vertex 1 and the
second coordinate at vertex 2. All terms belong to E by (5).
Thus P1 has an exact composition series of length two, and P2 and
K have such series of length three, using only F1 and F2.

The direct decomposition A=P1 direct_sum P2 therefore gives a
composition series of length five. Splicing the length-three series
of K with (11) gives a composition series of A of length four,
whose final factor is the exact-simple M_lambda. Therefore E fails
even the unique-length property, and hence fails JHP, over every
field including F_2 (take lambda=1).

The object admitting these different series is the regular projective
module, so its positive self-Ext and regular Ext groups vanish.
No hypothesis of rigidity on that object excludes the discrepancy.
No rigidity assertion is made for the factors M_lambda themselves.

## 6. Consequence for the actual AGC attack

The full Auslander condition gives a finite injective cogenerator for
E but does not force finitely many exact-simple types or unique
composition lengths, even on the regular projective. Thus these
properties cannot be inserted as automatic bounds on the canonical
rigid finite-pd cosyzygies. Additional information about those actual
cosyzygies would still be necessary to force termination.

The independent use of HI113 also does not by itself supply termination:
after quotienting Kb(proj A) by the finite injective part, successive
canonical tails differ by a shift. When the complement is indecomposable,
the new presilting classification is consistent with exactly such a
shift family. No second independent presilting generator is thereby
produced. This observation is a scope guard, not an equivalent-strength
reformulation claimed as progress.

The existing catalog was checked before source reading. Enomoto,
*The Jordan-Hölder property and Grothendieck monoids of exact categories*,
arXiv:1908.05446v3, local source `arxiv-source.tex`, lines 536--546,
supplies the exact-category terminology; its general K0 criteria are
not needed for the explicit proof above. No claim that this example
is publication-new is made. No source was fetched and no algebra-engine computation or data file
was produced. No classical resolution follows.


## Canonical implications

[HI94](../CLAIMS.md) retains the finite injective cogenerator and the
canonical rigid tails under the Auslander condition. This example
shows that the same hypothesis does not imply finitely many simple
objects or unique composition lengths in the finite-pd exact category.
The conclusion holds over every field, including F_2. The explicit
findim value is two, so this is a countertest to the proposed
termination argument, not to the Auslander--Gorenstein conjecture.
The full classical campaign remains active.

The root checked the resolution at both vertices, the Auslander
condition, the admissible subobjects, and the companion-matrix
extension. The independent full-text audit, including that extension,
is preserved at
`.research-scratch/homological-implications/2026-09-10-auslander-finite-pd/gsc/finite-pd-jhp-independent-audit.md`.
