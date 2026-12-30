# Active bar operators and the retained augmentation defect

Date: 2026-10-13T23:16:23+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.

## Purpose

The [deep strict-socle obstruction](2026-10-13-231142-deep-strict-socles-exclude-the-thirty-one-dimensional-family.md)
excludes the previous 31-dimensional family. Here a changed coefficient
makes a degree-minus-two class shift an infinite quotient tail instead of
annihilating it. That change really removes the earlier reason that the
quotient has no bounded perfect objects. It still does not make the right
dual perfect: its localized image retains a nonperfect augmentation module.

This note proves two reusable detection statements and excludes the actual
29-dimensional active-tail family and two specified 28-dimensional variants,
over every field and for all displayed parameters. These are different
families from the older branched examples of the same dimensions.

Conventions: cohomological degrees, right dg modules, traversal-order path
multiplication, D=Hom_k(-,k). For E with vertices f=e_0,e=e_1, write

    C=eEe,  V=fEe,  W=eEf,  I=D(Ee).

Adjoin η with |η|=-1 and dη=e, put Q=E⟨η⟩ and Γ=fQf. The actual
localization L(X)=(X⊗_E^L Q)f preserves perfect objects and has the
underlying-complex triangle

    Xe⊗_C^L W → Xf → L(X).                             (1)

For X=I, the first map is DC⊗_C^L W→DV, induced by the multiplication
WV→C. No cohomological profile is substituted for this multiplication.

## 1. Two augmentation-module detectors

### A three-degree window removes higher module operations

Let Γ be augmented and nonpositive, with H^0(Γ)=k. Let X have cohomology
in three consecutive degrees [a,a+2]. Transfer Γ and X to their strictly
unital minimal A-infinity models over k. Every nonunit algebra input has
degree at most -1. A module operation m_n with n≥3 has degree 2-n and
n-1 algebra inputs, so its output has degree at most

    (a+2) -(n-1) +(2-n) = a+5-2n < a.

It is therefore zero. Consequently EVERY graded H(Γ)-module direct-sum
splitting of H(X) is an actual direct-sum splitting of X in D(Γ). This
does not assume that Γ itself is formal: its higher algebra operations
may be nonzero. The projection and inclusion for a graded module splitting
are strict maps of the transferred A-infinity modules; transfer back gives
the splitting in D(Γ).

In the normalized window [-1,1], a useful instance is

    H^0(X) H^(-1)(Γ)=0,
    dim H^0(X) > dim image(H^1(X)⊗H^(-1)(Γ)→H^0(X)).    (2)

Choose a complement to the displayed image in H^0(X). It is an augmentation
summand, since lower-degree algebra classes cannot enter degree zero and
cannot leave it inside this window except through the vanishing action in
(2). Thus X has a nonzero direct summand consisting of copies of k in
degree zero.

### An augmented A-infinity retract detects nonperfect k

Put D_-=k⊕kρ with |ρ|=-1, dρ=ρ²=0. If D_- is an augmented dg or
A-infinity retract of Γ, then k is not perfect over Γ. Indeed, applying
the reduced bar construction gives a retract on k⊗^L k. The reduced bar
complex of D_- has zero differential and one nonzero class for every word
in ρ, in degrees -2n. Its homology is infinite-dimensional. Hence so is
Tor^Γ(k,k), whereas a perfect right Γ-module tensored with k has finite
total cohomology.

These two detectors can be combined, but neither claims that a nonperfect
augmentation alone makes every bounded object nonperfect.

## 2. Actual active-tail crossed data

Over any field take

    S=k(0 --a_0,a_1--> 1 --b--> 0)/(ba_0,ba_1),

of dimension seven and global dimension two. Let q,σ and λ_ij be arbitrary
scalars. Give M the eight-element basis

    M_00: x_0,x_1,w,s;   M_01: u;
    M_10: t,t';         M_11: y.

Set h(x_i)=a_i b and h=0 otherwise. The nonzero arrow actions are

    a_0 t=w,        a_1 t=σs,
    a_0 t'=s,       a_1 t'=qs,
    a_0 y=u,
    t a_1=y,        w a_1=u,
    x_i a_j=λ_ij u.                                    (3)

All other arrow actions vanish. In particular bM=0 and Mb=0. The two
sides commute: the only nontrivial mixed comparison is
(a_0 t)a_1=a_0(t a_1)=u; the corresponding a_1 comparison is zero.
The relations ba_i act by zero. Both h(M)M and Mh(M) are zero, including
on the primitive lifts, so the Peiffer identities hold. This gives actual
crossed data E=(M→S), and the ordinary algebra

    A=[[S,S],[M,S]],       dim A=29.                    (4)

The negative cohomology K has dimension six. Its left socle is supported
only at 0: a_0 maps the row at 1 injectively into the row at 0. Its right
socle is sincere, through s,t' at vertex 0 and u,y at vertex 1. A perfect
left dual would therefore be E[-1], impossible since dim H^0(DE)=5 and
dim H^0(E[-1])=6. Thus id(A_A)=∞. The finite-base conversion identifies
finite id(_A A) with right perfection of DE.

The dg Euler matrix is [[-1,1],[-1,0]], so the row/column-space obstruction
does not dispose of this family.

Replace x_i by x_i-λ_i1 w. This is a legitimate change of the lift, leaving
h and the other rules unchanged, and makes

    x_i a_1=0,       x_i a_0=λ_i u,       λ_i=λ_i0.     (5)

We use these normalized primitives below. If q≠0, the further change
t→t-(σ/q)t', w→w-(σ/q)s makes σ=0. Neither operation forgets an action.

## 3. The active quotient and a nonperfect augmentation

Here C=k⊕ky in degrees 0,-1. As actual corner modules,

    V_C = C_(a_0) ⊕ k_(a_1),
    _C W = k_b ⊕ k_t[1] ⊕ k_(t')[1].                  (6)

The products WV are zero except t a_1=y. The other corner C_0=fEf has
H^0=k and H^(-1)=kw⊕ks. The normalized bar triangle

    V⊗_C^L W → C_0 → Γ

therefore gives

    H^0(Γ)=k,
    H^(-1)(Γ)=k r_0⊕k r_1,
    H^(-2m)(Γ)=k α^m⊕k α^(m-1)β       (m≥1),
    H^(-2m-1)(Γ)=k α^m r_1             (m≥1),            (7)

where closed representatives are

    r_i=x_i-a_iηb,
    α=a_1ηt-σa_0ηt',
    β=a_1ηt'-q a_0ηt'.                                 (8)

For clarity, the free a_0-summand in (6) contributes b,t,t' to the tensor.
The residual a_1-summand contributes its bar words with terminal b,t,t'.
The degree-minus-one tensor classes a_0⊗t,a_0⊗t' map isomorphically to
w,s. Their two complementary combinations give α,β. The degree-zero
tensor classes have zero cohomological evaluation and give r_0,r_1.
Every lower class is the specified residual bar word. This proves the
vector-space assertion (7) without assuming formality.

The actual products in (3) show

    αr_0=0,        αr_1=-a_1ηyηb,
    α^m=a_1η(yη)^(m-1)t                  (m≥2),
    α^mβ=a_1η(yη)^m t'                   (m≥1).          (9)

Thus left multiplication by α shifts the entire deep tail. Its only
cohomological kernel is k r_0. This is not the strict-socle situation of
the previous 31-dimensional model.

Nevertheless k is not perfect over Γ. The augmented dg map Γ→D_- sends
x_1 to ρ and every other negative primitive, positive radical element and
η-word to zero. It is induced by the evident map E→D_- killing e_1,
and by η↦0. Its section sends ρ to r_1. Indeed r_1 is closed and
r_1²=0 STRICTLY by (5), b x_1=0 and ba_1=0. The composite is the identity.
Section 1 applies.

## 4. The actual localized dual

DC is a shifted free right C-module, isomorphic to C[-1]. In (1) for I,
the evaluation DC⊗_C W→DV has rank one in degree zero: the generator
represented by y*⊗t maps to a_1*. The t' component maps to zero, and the
b component in degree one also maps to zero. Hence X=L(I) has

    H^(-1)(X)=k T,
    H^0(X)=k A⊕k B,
    H^1(X)=k U.                                        (10)

Choose representatives

    U=u*,   A=a_0*,   B=y*ηb,   T=y*ηt'.

Changing harmless global signs of B,T if a dual convention requires it,
the induced right actions are

    U r_0=λ_0 A-B,       U r_1=λ_1 A,
    U α=-σT,            U β=-qT,
    H^0(X) H^(-1)(Γ)=0.                                (11)

All actions not forced by these and the unit vanish by degree. For the
last equation the only possibly nonzero chain term is e*ηb; it is a
boundary obtained by differentiating y*ηyηb, since yb=0. The products
ending in b give B r_i=0 already on chains. Thus (11) retains the
coinduction/evaluation action, not only the dimensions (10).

There are four exhaustive cases.

1. **λ_1=0.** The image into H^0(X) in (11) is one-dimensional.
   The window detector makes k a direct summand of X. Hence X is not
   perfect.

2. **λ_1≠0, q=σ=0.** The class T receives no nonunit action. By the
   same window argument k[1] is a direct summand of X. Again X is not
   perfect.

3. **λ_1≠0, q≠0.** Normalize σ=0 as above. Put

       P=Cone(α:Γ[2]→Γ).

   Equations (7)--(9) give cohomology k,k²,k,k in degrees 0,-1,-2,-4,
   respectively, and zero elsewhere. The map Γ→X[1] sending 1 to U
   annihilates α STRICTLY, since u* a_1=0. It therefore extends to a map
   P→X[1], zero on the shifted source cell. By (11), it induces
   isomorphisms in degrees 0,-1,-2: λ_1 and q are nonzero. Its homotopy
   fiber has just k in degree -4, and is k[4] in D(Γ). Thus there is an
   actual triangle

       k[4] → P → X[1] → k[5].

   P is perfect and k is not. Therefore X is not perfect. Notice that P
   is a NONZERO bounded perfect object: this case genuinely escapes the
   preceding deep-socle theorem, but retains an extra augmentation defect.

4. **λ_1≠0, q=0, σ≠0.** Let F be the homotopy fiber of Γ→X[1],
   again sending 1 to U. Its cohomology vanishes above degree -2 and
   H^(-2)(F)=kβ. The representative β=a_1ηt' maps strictly to zero in
   X[1] and annihilates the augmentation ideal on the RIGHT: all right
   radical actions on t' vanish. Thus 1↦(β,0) gives a strict map
   k[2]→F. The canonical top-cohomology map F→k[2] is its retraction.
   If X were perfect, F and its summand k[2] would be perfect, a
   contradiction.

In every case I is nonperfect, since localization preserves perfection.
Thus (4) has BOTH regular dimensions infinite for every q,σ,λ and field.

## 5. Keeping only one primitive pairing does not remove the defect

Keep the six-dimensional K and all its actions in (3), but retain just
one primitive x with

    h(x)=a_h b,       h∈{0,1},
    b x=0,           x a_i=λ_i u.                       (12)

Now dim M=7 and the ordinary context has dimension 28. B=H^0(E) retains
the other socle path, so dim B=6. The right socle of K is sincere and its
left socle omits 1. The opposite sincere-socle condition would identify
DB with K on the left; this is impossible because DB has sincere left
socle whereas K does not. Thus the right regular dimension is infinite.

The localized dual still has the window (10), since (6) and WV are
unchanged. The quotient now has H^0(Γ)=k and H^(-1)(Γ)=k r, where
r=x-a_hηb after the legitimate normalization x→x-λ_1w. The degree-zero
action annihilates H^(-1)(Γ), as in Section 4. Since H^1(X) is
one-dimensional and H^0(X) is two-dimensional, condition (2) gives a k
summand in X for both choices of h.

It remains to justify nonperfectness of k, including the nonformal h=0
case. For h=1 the normalized r has r²=0 and gives the strict dg retract
of Section 3. For h=0 put λ=λ_0 after normalization and

    R_n=a_0η(yη)^(n-1)b       (n≥2).

Then

    r²=-λ uηb,
    dR_n=uη(yη)^(n-2)b,
    rR_n=λ uη(yη)^(n-1)b,
    R_n r=R_i R_j=0.                                   (13)

Define an augmented strictly unital A-infinity section of Γ→D_- by
f_1(ρ)=r and, on reduced inputs,

    f_n(ρ,...,ρ)=λ(-λ)^(n-2) R_n       (n≥2).            (14)

The degrees are 1-2n, as required. In the suspended bar convention the
bar letters ρ[1] have even degree -2, so the twisting-cochain equations
are d f_n+Σ_(i+j=n)f_i f_j=0. Formula (13) verifies them: the n=2
term cancels r², and every later nonzero product is f_1 f_(n-1),
cancelled by the factor -λ in (14). Every higher component projects to
zero in D_-, while f_1 projects to ρ. Thus this is a genuine augmented
A-infinity retract. Its bar maps are defined on each finite word, with
no convergence or infinite-summation assumption.

Therefore k, X, and I are nonperfect. Both regular dimensions of (12)
are infinite for all parameters and both choices of h.

## 6. A left-projective negative coefficient also retains the defect

This variant makes b act nontrivially on the negative coefficient, unlike
(3). Put B=S/(a_1b), c=a_0b, and

    K=(B e_0)⊗_k(L_0⊕L_1),

where the right simples have zero radical action. Thus dim K=6. Write
its basis as

    K_00: z_0,w_0;   K_01: z_1,u;
    K_10: v;        K_11: y,

with nonzero left actions

    b z_0=v,   a_0 v=w_0,   b z_1=y,   a_0 y=u,         (15)

and all right radical actions zero. Adjoin x∈M_00 with h(x)=a_1b,
bx=0, and x a_i=λ_i u. The mixed actions commute because b u=0, and
the Peiffer identities are zero. Again dim M=7 and dim A=28.

The right negative socle is sincere, but the left negative socle is
supported only at 0. Since dim H^0(E)=dim K=6, use the socle mismatch
DB≄K rather than dimensions to exclude the left dual. Thus id(A_A)=∞.
The dg Euler matrix is zero.

At e_1 one has

    V_C=C_(a_0)⊕k_(a_1)⊕k_(z_1)[1],
    _C W=k_b⊕k_v[1].

The evaluation in (1) now has rank one in degree ONE: y*⊗b maps to z_1*.
Its other component, y*⊗v, maps to zero. Consequently X=L(I) again has
cohomology dimensions (1,2,1) in [-1,1], represented by y*ηv,
a_0*,a_1*,u*. The quotient has

    H^0(Γ)=k,       H^(-1)(Γ)=k r⊕k z_0,
    r=x-a_1ηb.

Indeed the tensor degree-zero map has image kc⊂H^0(fEf), and its
negative map has image kw_0⊂H^(-1)(fEf); the two remaining classes are
r and z_0. On the localized dual,

    u* r=λ_0 a_0*+λ_1 a_1*,       u* z_0=0,
    H^0(X) H^(-1)(Γ)=0.                                (16)

The last equation again uses the boundary e*ηb. Thus a complement in
H^0(X) gives a k summand by Section 1.

There is still an augmented A-infinity retract D_- of Γ. Send x to ρ
under the projection and use f_1(ρ)=r. With R_n as in (13), now

    r²=-λ_1 uηb,     rR_n=λ_0 uη(yη)^(n-1)b,
    dR_n=uη(yη)^(n-2)b,
    R_n r=R_iR_j=0.

Therefore the section is

    f_n(ρ,...,ρ)=λ_1(-λ_0)^(n-2)R_n       (n≥2).

The same twisting-cochain calculation proves all identities. Hence k and
X are nonperfect, excluding finite id(_A A) as well. Nonzero left b-action
and the resulting nonformal Massey product do not repair this family.

## 7. Computation provenance and limits

The structural proofs above do not depend on resolution prefixes. Exact
exploratory scripts are in

    .research-scratch/gorenstein-symmetry-counterexample/
      2026-10-13-active-bar-tail/

and use QPA for every quotient, injective and projective-resolution
operation. Runtime metadata reported qpa-rust 0.2.1. The recorded batches
were 32 GF(2) inputs at bound 6 for (3) with σ=0; 16 GF(2) and 54 GF(3)
inputs at bound 6 for (12) with σ=0; and four GF(2) inputs at bound 6
for (15). All returned [None,None,1,2] for the four right injectives.
None means no finite dimension detected within the bound, not infinity.
The all-field, all-parameter conclusions come from Sections 2--6.

An earlier 28-dimensional active-tail trial with a separate simple at
(0,0), rather than the coupled t',s pair, already fails the Euler-space
test. Its complete GF(2) bound-5 batch and an interrupted bound-8 batch
are exploratory only. A selected one-pairing example was also inspected
through projective degree 12; growth there was diagnostic, not its proof.
No data/ files or durable computational census were produced.

## Canonical implications

An active operator can produce bounded perfect quotient objects without
making the localized dual perfect. The retained augmentation module is a
separate obstruction, and higher algebra operations cannot hide a direct
summand inside the three-degree module window. The explicit augmented
A-infinity sections above preserve the actual higher homotopies.

The three displayed ordinary families are excluded, not candidate
counterexamples. A materially different coefficient should change the
localized dual itself. In particular, choosing a non-Gorenstein local
corner makes its dual nonperfect and can give the localized injective an
unbounded image, outside this bounded-window argument. This is a next
construction direction, not a finiteness theorem. The GSC goal remains
unresolved.
