# Filtered projective lifts and the obstruction to ordinary-module repair

Date: 2026-10-24T04:23:01+09:00
Agent: /root/geometric_orientation; recorded by /root
Status: proved/agent for the deductions below; not independently audited or
owner-checked. No universal finite repair theorem is claimed.

## 1. Setting and conclusion

Let A be a split basic finite-dimensional algebra over a field k, with
`gldim A=d<infinity`. Modules are finite-dimensional left modules. Let
`C=add M` be a finite full additive subcategory containing all A-projectives.
Write

    Gamma=End_A(M)^op,   J=rad Gamma,
    F^r A=e J^r e,      B=e gr_J(Gamma)e=gr_F A,

using the identification `e Gamma e=A`. Extend the descending filtration by
`F^r A=A` for r<=0. It is finite, multiplicative, and `F^1 A=rad A`.
In particular B is positively graded with semisimple degree-zero part.

The central result is independent of the categorical origin of F. It holds
for any finite multiplicative filtration with these properties:

**Every minimal graded B-projective resolution of an associated graded
module gr X lifts, one cover at a time, to strict filtered exact sequences
over A, starting with the given filtered A-module X. After d steps all of
their underlying A-kernels are projective. The graded resolution can still
continue indefinitely.**

Consequently, adjoining these kernels as ordinary A-modules cannot repair
the tail: all of them already belong to add M. This addresses resolutions
with new covers and new maps; it is not an insistence on retaining the
original A-resolution.

## 2. The strict lifting lemma

A filtered A-module `(X,G)` here has a decreasing, exhaustive, separated
finite filtration indexed by the integers, with

    F^a A . G^b X subset G^(a+b) X.

Thus G^b X=X for b sufficiently negative and G^b X=0 for b sufficiently
positive. The canonical filtration on `P_i=A e_i` is `F^r A e_i`; shifted
copies of this filtration are allowed. A filtered epimorphism is strict
when the image of every filtration stage equals the corresponding stage
of its target.

Lemma. Let `(X,G)` be such a module. Any graded projective cover

    pi_bar: direct_sum_j B e_(i_j)<s_j> -> gr_G X

lifts to a strict filtered epimorphism

    pi: P=direct_sum_j A e_(i_j)<s_j> -> X.

Here the generator of the j-th summand is placed in filtration degree s_j,
so its r-th stage is `F^(r-s_j) A e_(i_j)`. If K=ker pi is equipped with
the induced filtration `G_K^r=K intersect G_P^r`, then

    0 -> gr K -> gr P -> gr X -> 0

is exact, and `gr K` is the graded first syzygy of gr X for the chosen cover.

Proof. Write the image of each homogeneous generator of pi_bar as a class
of an element x_j in `e_(i_j) G^(s_j) X`. Sending e_(i_j) to x_j defines an
A-map from the corresponding projective. The compatibility of F and G
makes the resulting pi filtered, with associated graded map pi_bar.

Surjectivity on associated graded implies strict surjectivity. Indeed,
for x in G^r X, choose y_r in G_P^r whose image agrees with x modulo
G^(r+1) X; repeat on the error. The filtration terminates, so a finite sum
of these y's lies in G_P^r and maps to x. The kernel with its induced
filtration gives an exact associated graded sequence: if pi(y) lies one
stage deeper, lift it from that deeper stage by strictness and subtract
this lift to obtain an actual kernel element with the same initial class.
This proves the lemma.

The proof only uses the new graded cover. Its underlying A-map may have
redundant projective summands and need not be an A-projective cover.

## 3. Ordinary projective dimension decreases and then stops decreasing

Start with any filtered X and apply the lemma repeatedly. Put K_0=X and
obtain strict exact sequences

    0 -> K_(n+1) -> P_n -> K_n -> 0,                 (1)

where P_n is a finite sum of canonically filtered shifted A-projectives,
and the associated graded maps are minimal B-projective covers. Hence

    gr K_n = Omega_B^n(gr X).                       (2)

All equalities here allow the chosen graded representatives and shifts.
After forgetting filtrations, P_n remains A-projective. Dimension shifting
gives

    pd_A K_n <= max(pd_A X-n,0).                    (3)

For positive finite pd, its value decreases by one; once K_n is projective,
the next sequence splits as an ordinary A-sequence and K_(n+1) is again
projective. An ordinary splitting need not respect the filtration.

For a simple A-module S_i, use the filtration concentrated in degree zero.
Its associated graded is the simple B-module at i. Thus (1) lifts the
entire minimal B-resolution of that simple, and every K_n for n>=d is an
ordinary A-projective.

Corollary. If `pd_B S_i=infinity`, there is an infinite sequence (1) with
all K_n nonzero, and every K_n for n>=d already belongs to add M. Enlarging
M by any finite number of these underlying A-module kernels leaves C and
its graded projective corner B unchanged. Passing to the basic additive
generator removes any merely repeated copies.

This is a precise obstruction to using ordinary A-projective dimension
as the termination measure for this repair. The measure reaches zero
without the graded problem ending. It is also an obstruction to the
assertion that adding the underlying module of a freshly appearing
filtered syzygy necessarily repairs it: in this tail there is no new
ordinary module to add.

Nor does ordinary dimension acquire a decreasing property in this tail.
Writing p_n for the vector of indecomposable A-projective multiplicities
in P_n and k_n for that vector in K_n, the ordinary splitting gives only

    p_n=k_n+k_(n+1),    dim K_(n+1)=dim P_n-dim K_n.

It does not compare k_(n+1) with k_n. If the graded resolution is infinite,
its positive integer kernel dimensions cannot strictly decrease at every
tail step; there must be infinitely many nondecreasing steps. No new
well-founded invariant follows from these ordinary splitting identities.

The result is not merely a possibility for abstract filtrations. The
existing Claim 73 supplies a finite categorical corner of this kind with
infinite global dimension, although its source A has global dimension
four. That input is used with its recorded constructing/computational
provenance, not rechecked here. The lifting theorem therefore applies to
at least one of its simple B-modules. No particular infinite-resolution
recurrence is required for this consequence.

## 4. What would actually end the projective tail

For an ordinary A-projective K with an arbitrary compatible filtration G,
the following are equivalent:

1. gr_G K is projective as a graded B-module;
2. `(K,G)` is filtered-isomorphic to a finite direct sum of the canonical
   shifted projectives `(A e_i,F)<s>`;
3. a strict filtered epimorphism P->K as in Section 2 has a filtered
   A-linear section.

For 1=>2, lift a graded projective cover. It is an isomorphism on associated
graded; finiteness of the filtrations makes the lifted map an isomorphism
and its inverse filtered. Statement 2 gives the filtered lifting property,
and hence 3, by lifting each generator in its assigned filtration stage.
A filtered section in 3 gives a graded splitting, proving 1.

Thus a useful finite test at a specified stage is the existence of an
A-linear section s of pi such that

    pi s=1_K,   s(G^r K) subset G_P^r P for every r.  (4)

For finite fixed filtrations this is a finite system of linear equations
on Hom_A(K,P). Ordinary projectivity supplies a solution only after the
filtration equations have been discarded. Neither (3) nor membership in
add M supplies (4).

This is a sufficient stopping test for a constructed tail, not a claim
that it is eventually achievable. It permits different covers, different
maps, and different A-projective multiplicities throughout.

## 5. Rees homology of a finite source resolution

The obstruction in an initial finite A-resolution can be stated without
choosing homology modules to adjoin. For the descending filtration use

    R=R_F(A)=sum_(r in Z) F^r A t^(-r)
      subset A[t,t^(-1)].

Then t is central, R is finite free over k[t], and

    R/(t)=B,    R/(t-1)=A,
    R[t^(-1)]=A[t,t^(-1)].

Compatible finite filtrations give Rees modules that are finite free
over k[t]. Canonically filtered shifted A-projectives give graded
projective R-modules. These assertions follow by choosing a k-basis
adapted to each finite filtration; an element whose last nonzero
filtration stage is r contributes the free k[t]-generator x t^(-r).

Take a finite augmented projective resolution of an A-simple. Choose
shifts of its projective terms so that all differentials are filtered;
such shifts always exist for a bounded complex. Write T for the resulting
augmented Rees complex, with the simple included as its final term. Its
localization at t is exact. Thus each H_i(T) is a finitely generated
t-primary torsion k[t]-module, annihilated by some power of t.

The short exact sequence of complexes

    0 -> T --t--> T -> T/tT -> 0

gives the exact obstruction sequence

    0 -> H_i(T)/tH_i(T) -> H_i(T/tT)
      -> {x in H_(i-1)(T): t x=0} -> 0.             (5)

It is an exact sequence of B-modules, with the internal degree shift
coming from multiplication by t understood. Formula (5) follows directly
from its long exact homology sequence. In particular, exactness of the
associated graded augmented complex is equivalent to all H_i(T)=0:
one implication follows from (5) and nilpotence of t on H_i(T), and the
other from (5) immediately.

Finite global dimension of A controls exactness after inverting t. It does
not assert vanishing of this t-primary torsion. Finite length of the
torsion for one chosen complex is not a termination measure for repeated
category enlargement, since enlargement changes F, R, and T.

There is also a definitional problem with the instruction to adjoin an
associated graded homology module as an A-module. H_i(T/tT) is naturally
a B-module. No action of A on that same vector space is supplied by (5).
The canonical A-module furnished by specializing its t-torsion Rees
ancestor at t=1 is zero: t-1 acts invertibly on every t-primary module.
Assigning the graded pieces only their semisimple A-action discards the
positive-degree B-action. A nonzero A-module lift would require extra
filtered deformation data. Sections 2–3 bypass this ambiguity by using
actual induced-filtered A-kernels, and still exhibit the projective-tail
obstruction.

## 6. Filtration width is not bounded by the source dimension or d

The Claim 74 example, with its existing provenance, also explains why the
length of an intrinsic filtration cannot simply replace ordinary projective
dimension as a uniform bound. In that fixed 15-dimensional algebra of
global dimension two, the source note constructs nonzero chains

    U -> R_l -> R_(l-1) -> ... -> R_1=M -> P_c.

For the finite dimension cap containing these modules, each arrow is
radical and the composite is nonzero. Since Hom(U,M) is one-dimensional,
the fixed nonzero map U->M->P_c has arbitrarily large categorical radical
depth as the cap grows. Thus the induced filtration on the fixed space A
can have arbitrarily large width, although A and d do not change.

This uses the chain already constructed in Claim 74, without an
independent audit of that proof. It does not assert that any particular
repair algorithm must visit these caps. Its precise consequence is that
an unrestricted bound on filtration width cannot depend only on A or d.

## 7. Keeping distinct filtered witnesses in a non-full category

One can avoid the ordinary-module collapse by retaining `(K,G)` as a
filtered object. Take a finite list of such objects, including all
canonically filtered P_i, and use filtration-preserving A-linear maps.
For this paragraph normalize every object by `G^0 K=K`. The construction
in Section 3, starting with a degree-zero simple, already has this
property, since all generator degrees and shifts stay nonnegative.
Their endomorphism algebra E is finite-dimensional. Every A-map between
the canonical P_i preserves filtration, so the corner at these objects
still satisfies `eEe=A` (with the opposite convention chosen as above).
Filtered objects with isomorphic underlying A-modules need not be
isomorphic in this category.

There is, however, a precise distinction between two filtrations of E.

First use the filtration by degree of a filtered map:

    W^r Hom((K,G),(L,H))
      ={f: f(G^p K) subset H^(p+r)L for all p}, r>=0.

On the original projective corner it is exactly F:

    e W^r E e = F^r A.                              (6)

To verify this on P_i->P_j, evaluate a map on e_i in degree zero. The
condition forces its representing element into F^r A; multiplication
then gives all other required stages. Consequently

    e gr_W(E)e = gr_F A = B.

Adding finitely or infinitely many filtered witnesses while retaining
this degree filtration does not change the corner at all. Strict
filtered resolutions give genuine B-resolutions, but a finite prefix of
an infinite resolution cannot turn B into a finite-global-dimension
algebra by changing the surrounding category.

Alternatively, recompute the intrinsic radical of E and use gr_rad E.
This may change the corner, but the strictness of the sequences for their
given filtrations G then gives no automatic exactness for the new
categorical radical filtration. A sufficient finite comparison condition
at the selected objects is

    rad_E^r(P_i,K) = Hom_A(P_i,G^r K)               (7)

after placing the relevant objects in the chosen shifts, together with
the same comparison at the projective terms. More generally one can use
the corresponding shifted projective-evaluation formula. The displayed
formula uses the normalization G^0 K=K, which makes every A-map P_i->K
filtered. With these comparisons, the given strict filtered sequences
do become exact on restriction of gr_rad E. Without them, two different
filtrations have been substituted for one another.

Thus retaining filtered witnesses is a genuine extra degree of freedom,
but it does not yet yield a repair theorem. The inherited degree
filtration leaves B fixed; a new radical filtration needs new compatibility
data. No bound on filtration types, multiplicities, or a decreasing
invariant for this second construction has been proved here.

## 8. Provenance and scope

The proofs in Sections 2–5 and 7 are constructed here from elementary
filtered-module arguments; they do not depend on a new literature claim.
The existing inputs used only to identify realized scope are:

- Claim 73 and
  `threads/cartan-determinant-proof/notes/2026-10-24-023159-finite-syzygy-closure-does-not-preserve-graded-corners.md`:
  finite source global dimension four and infinite-global-dimension
  categorical graded corner;
- Claim 74 and
  `threads/cartan-determinant-proof/notes/2026-10-24-032233-original-cover-strictness-fails-at-every-dimension-cap.md`,
  Sections 3 and 5: the fixed global-dimension-two algebra and the arbitrarily
  long nonzero regular chains used in Section 6.

No new external theorem or computation is used.

## Canonical implications

Ordinary projective dimension reaches zero before a graded resolution must
end. Adding underlying projective tail kernels does not change the finite
category, and specializing Rees homology at t=1 supplies no nonzero repair
module. A successful repair must control the filtration itself or change
the corner. The [dimension-cap refinement](2026-10-24-042301-full-dimension-caps-raise-global-dimension-from-two-to-three.md)
shows that bounded membership of all early kernels and their ordinary maps
does not force splitting at that first projective step.
