# A fourth-root twist of the ARC construction

Date: 2026-10-07T20:52:11+09:00
Agent: /root
Status: proved/agent

## Statement and provenance

The construction replaces the characteristic-two trace cancellation
by a grading automorphism with eigenvalues among the fourth roots of unity.
The diagonal algebra becomes Frobenius rather than symmetric. The Nakayama
twist in stable duality is retained throughout; it is what produces the
weighted trace needed below.

The theorem is the following. Let k have characteristic different
from two and contain elements iota,q,H_1,H_2 such that

    iota²=−1,   −q has infinite multiplicative order,
    H_1,H_2≠0,   H_1/H_2 has infinite multiplicative order.

There is a finite-dimensional k-algebra Lambda and a finite nonprojective
left module Z with Ext_Lambda^a(Z,Z⊕Lambda)=0 for every a>0. The algebra
and module are specified by finite constructions below. One choice is
k=Q(i), q=2, H_1=2, H_2=3.

The ten-dimensional algebra C, its signed resolution, and both finite
dual resolutions are established in
[the signed-seed note](2026-10-07-202606-signed-seed-and-lifting-obstruction.md),
Sections 1–2. The organization by derived induction, two evaluated twists,
and a triangular cone comes from OpenAI's September 23, 2026 ARC and
Tachikawa II preprints at frozen checkout commit
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`. The changes here are the
fourth-root twist, its Nakayama calculation, weighted trace obstruction,
and the signed conversion in arbitrary characteristic different from two.

Stable duality for a self-injective algebra uses the Serre functor Omega nu,
where nu is its Nakayama functor. A primary reference is Alex Dugas,
*Resolutions of mesh algebras: periodicity and Calabi–Yau dimensions*,
[arXiv:1003.4960v2, Section 2](https://arxiv.org/html/1003.4960v2#S2).
The local version is
`references/items/arxiv/1003.4960v2/source/arxiv-source.tex`, line 145.
That source uses right modules; the left-module formula below follows by
passing to the opposite algebra. Its statement precedes the later
restriction to algebraically closed fields.

## 1. The twisted Frobenius algebra

Give C the grading used in the signed-seed note:

    deg(e,f)=0, deg(u,t)=1, deg(x,y,n)=2, deg(v,j)=3, deg(z)=4.

Let alpha(c)=iota^deg(c)c on homogeneous elements. This is an automorphism
of C, fixes e,f, and satisfies alpha^4=1. Put

    L=(DC)_alpha,
    T=C⋉L,
    (a,phi)(b,psi)=(ab,a psi + phi alpha(b)).

The notation on L means that its left action is the ordinary dual action
and its right action is twisted by alpha. It is an ordinary square-zero
extension, so the product is associative. T has dimension 20. The linear
form t(a,phi)=phi(1) is Frobenius, with Nakayama automorphism

    nu_T(a,phi)=(alpha^(−1)(a), phi∘alpha),
    t(xy)=t(y nu_T(x)).

Indeed the pairings between C and DC are nondegenerate on both sides,
and direct substitution gives the displayed identity for the two mixed
products. Products within C or within DC have trace zero. The formula
also preserves the multiplication and gives nu_T^4=1.

Put

    B=C⊗_k C,   E=T⊗_k T,   X=s⊗_k s,
    theta=alpha⊗alpha,   nu_E=nu_T⊗nu_T.

Then E is Frobenius of dimension 400, B has dimension 100, and X is a
one-dimensional left module. All tensor products of algebras here are
ordinary, ungraded tensor products. The grading is used only to define
automorphisms and compute traces. The character chi of X is fixed by
nu_E; hence the Nakayama functor sends X to an isomorphic module.

The C-modules underlying L have finite projective dimension at most 2
on each side. Twisting by an automorphism preserves projective dimension.
Consequently E has projective dimension at most 4 as either a left or a
right B-module. Also idim(_B B)≤4, since DB has right projective dimension
at most 4. These bounds follow by tensoring the two finite dual
resolutions from the signed-seed note.

## 2. Self-extensions and the scaling twists

Inflate s to T. Let R→s be its signed projective C-resolution. Since
alpha fixes s, twisting a C-resolution of s gives another such resolution.
Thus L⊗_C R has homology s in degree 2 only: it is a twist of the
calculation DC⊗_C^L s≃s[2]. The action of L on this whole complex is
zero. Tensoring the coefficient sequence 0→L→T→C→0 with R gives

    s[2] → J=T⊗_C R → s --tau→ s[3].

Induction–restriction adjunction gives

    Hom_D(T)(J,s[a]) = k for a=0, and 0 otherwise.

Exactly as in the signed-seed note, the connecting map induces
isomorphisms Ext_T^(a−3)(s,s)→Ext_T^a(s,s) for a≥2 and kills no
positive power of tau. Hence

    Ext_T^*(s,s)=k[tau], |tau|=3,
    Ext_E^*(X,X)=P=k<tau_1,tau_2>/(tau_2 tau_1+tau_1 tau_2).

Write H^a=stableHom_E(X,X[a]). Its nonnegative part is P, with
H^{3m}=P_m, the span of ordered monomials of total exponent m. The
other nonnegative degrees vanish. The identity of X is nonzero stably,
since Ext_E^3(X,X)≠0, so H^0=k. Frobenius stable duality and nu_E(X)≅X
give H^(−1)=k and H^(−2)=0. No formula for multiplication in further
negative degrees is needed in this proof.

For H≠0 define h_H(a,phi)=(a,H phi), sigma_H=h_H⊗h_H, and
U_H=E_(sigma_H). These automorphisms commute with nu_E and fix B
pointwise. Tensoring with U_H is restriction along sigma_H^(−1), and
U_H X=X. Twisting the displayed coefficient triangle and identifying
its middle complex using h_H⊗1 induces the identity on its quotient
R and multiplication by H on its subcomplex L⊗_C R. Naturality of
the connecting morphism therefore gives

    U_H(tau_j)=H^(−1)tau_j,
    U_H|H^{3m}=H^(−m) id.

This calculation uses the square-zero grading, and is unchanged by
the alpha twist on L.

## 3. A finite representative of derived induction

Use the signed bar complex

    K_n=E⊗_k B^(⊗n)⊗_k E,  n≥0,

whose differential multiplies successive adjacent factors with signs
(−1)^r, r=0,...,n. Multiplication gives K→E. The complex represents
E⊗_B^L E, has finite projective E^e-terms, and has homology only in
degrees 0,...,4.

On either E-side K is homotopy equivalent to a complex of projectives
supported in degrees 0,...,4. Indeed choose the finite projective
B-resolution of the corresponding side of E from Section 1, compare
it with the bar resolution, and induce. Homotopy equivalences are
preserved by induction. If c_5K=coker(K_6→K_5), a homotopy between
the identity on K and a map through that short complex gives

    1_(K_5)=d_6 h_5+h_4 d_5.

Modulo im d_6, its identity factors through K_4. Thus c_5K is
projective on either E-side. Higher cokernels have the same property.

Let I denote the image of K in the singularity category of E^e,
identified with its stable module category because E^e is Frobenius.
Then I=(c_5K)[5]. Here [1] is cosyzygy. To choose a specific finite
representative Y of I[−1], start with N_0=c_5K and repeat four times

    0 → N_r → Hom_k(E^e,N_r) → N_(r+1) → 0,
    n ↦ (a↦a n).

The middle module is finite injective and therefore projective over
E^e. Each embedding splits on each E-side, since N_r is projective
and hence injective on that side. Thus Y=N_4 is side-projective and
represents (c_5K)[4]=I[−1]. These are finite constructions over k.

Tensoring a side-projective bimodule with X induces a functor on
stable categories, preserving triangles and shifts: the defining
short exact sequences split on the right, and an E^e-projective
evaluates to an E-projective. The same description via high bar
cokernels identifies IX with the stable image of

    K⊗_E X ≃ E⊗_B^L X ≃ J⊗_k J.

The multiplication map m:I→E evaluates to the tensor of the two
augmentations J→s.

## 4. The part of the evaluated profile needed for ARC

Set W^a=stableHom_E(X,YX[a]). We need precisely

    W^(−1)=0,  W^0=k,  W^a=0 for a>0,

and the map mX induces an isomorphism W^0→H^(−1).

Retain the actual connecting map tau in Section 2. Tensor two cone
models for that triangle, and shift by −4. The resulting filtered
object L_0=IX[−4] has successive quotients

    X,   X[−2]⊕X[−2],   X[−4].

After fixing the signs of the two middle summands, its adjacent
attaching maps are (tau_1,tau_2) and (tau_2,tau_1)^t. Their
composition is zero because tau_1 tau_2+tau_2 tau_1=0. This is the
signed tensor-complex convention; it does not impose commutativity
on the odd generators.

Let L_1 be the bottom two levels and N^l=stableHom_E(X,L_1[l]). Put

    d_l:(H^(l−2))²→H^(l+1),       (u,v)↦tau_1 u+tau_2 v,
    d'_l:H^(l−4)→(H^(l−1))²,     w↦(tau_2 w,tau_1 w).

There are exact sequences

    0→coker d_(l−1)→N^l --q_l→ker d_l→0.

For the actual top attaching map r_l:H^(l−4)→N^(l+1), naturality
gives q_(l+1) r_l=d'_l. Thus the full attaching map is controlled,
including any component into the bottom level.

The positive part is the exact skew-polynomial Koszul sequence

    0→P_(m−1) --(tau_2,tau_1)^t→ P_m²
      --(tau_1,tau_2)→ P_(m+1)→0.

To verify exactness, ordered monomials show the row is onto. If
tau_1 u+tau_2 v=0, reduction modulo the left ideal generated by
tau_1 shows v=tau_1 w. Anticommutation then gives u=tau_2 w.
The column is injective since the skew polynomial ring is a domain.
This also treats m=0 with P_(−1)=0.

For l≥4 the row cokernel is zero, the top column is injective, and
the middle kernel is the preceding column image. The exact sequences
for the two levels consequently give
stableHom_E(X,L_0[l])=0 for l≥4. At l=4 the possible incoming
negative group is H^(−1), but its target N^4 is zero, as follows
directly from H^1=H^2=H^4=H^5=0. Thus that endpoint has no extra term.

For the two boundary degrees, the row k²→H^3=k² is an isomorphism,
and the groups just listed vanish. Therefore N^2=N^3=N^4=0.
The top triangle identifies

    stableHom_E(X,L_0[2])=H^(−2)=0,
    stableHom_E(X,L_0[3])=H^(−1)=k.

The latter identification is induced by the top projection, hence by
mX. Since YX=L_0[3], all required assertions follow.

## 5. Weighted traces exclude perfect factorizations

For each C-corner the trace of alpha^(−1) is zero:

| Corner | Eigenvalue sum |
| --- | --- |
| eCe | 1+iota^(−2)+iota^(−2)+iota^(−4)=0 |
| eCf | iota^(−1)+iota^(−3)=0 |
| fCe | iota^(−1)+iota^(−3)=0 |
| fCf | 1+iota^(−2)=0 |

Consequently gamma=theta^(−1) has trace zero on every B-corner.
Let chi_B be the character of X restricted to B, and regard
DB_gamma as a bimodule with twisted right action. Then

    eta_gamma:B→DB_gamma,  a↦chi_B(a)chi_B

is a bimodule map and does not factor through a perfect B^e-complex.

First, a perfect factorization would give an ordinary factorization
through add(DB⊗_k B), with the ordinary outer actions on this
intermediate bimodule. Here are the details of this reduction.
For any bimodule V, the functorial embedding

    V→J(V)=Hom_k(B,V),   v↦(b↦b v),
    (a phi c)(b)=phi(ba)c

is a monomorphism. Iterating its cokernel four times gives a finite
coresolution. On V=B⊗B, each term and the last cokernel are in
add(DB⊗B), since idim(_B B)≤4; the same holds for any projective
bimodule by taking summands. Apply this functorially to each term
of a perfect complex. The resulting bounded total complex P' has
all terms in add(DB⊗B) and is quasi-isomorphic to the original one.

For i>0,

    Ext_(B^e)^i(B,DB⊗B)=0,
    Ext_(B^e)^i(DB⊗B,DB_gamma)=0.

The first equality is coinduction adjunction and projectivity of the
right regular B-module. For the second, tensor a left-projective
resolution of DB with the right regular B-module; adjunction reduces
the calculation to Ext_B^i(DB,DB_gamma)=0, since the target is
injective on the left. Filtering the bounded complex P' by its
terms shows that both derived arrows B→P'→DB_gamma have actual
chain-map representatives. Their composite factors through P'_0,
which proves the claimed ordinary reduction.

Now consider B --a→DB⊗B --b→DB_gamma. With a basis (c_j) of B
and its dual, right linearity under DB⊗B≅Hom_k(B,B) gives

    a(1)=sum_j c_j*⊗d c_j

for some d∈B. Left linearity of b on DB⊗1 and duality of the
regular module give a b'∈B such that

    b(lambda⊗c)=lambda b' gamma(c).

Put p=f⊗f. Evaluation of the composite at p is

    (b a)(1)(p)=sum_j c_j*(b' gamma(d) gamma(c_j) p)
               =tr_k(L_(b' gamma(d)) R_p gamma).

Write b' gamma(d) as a sum of vertex scalars and a radical element.
Gamma preserves the nonnegative grading. For the radical part the
operator strictly raises degree and is nilpotent. For a vertex p_v
the trace is the trace of gamma on p_v B p, which is zero by the
corner calculation. Thus every such composite evaluates to zero
at p. The same holds through finite sums and summands.
But eta_gamma(1)(p)=1. This proves nonfactorization through every
perfect B^e-object.

## 6. Frobenius duality produces the evaluated lifts

Fix H≠0 and write U=U_H. Let R_E=E^e. Our convention for the
Nakayama automorphism is t(ab)=t(b nu_E(a)), so DE≅E_(nu_E).
The Nakayama automorphism of E^e is
nu_E⊗(nu_E^(−1))^op. The Nakayama functor on left E^e-modules
therefore sends U to

    N=nu_(E^e)(U) ≅ E_(nu_E sigma_H nu_E)
                  = E_(nu_E² sigma_H).

For completeness, twisting the left E^e-action by the inverse
Nakayama automorphism gives new actions
a·x·b=nu_E^(−1)(a)x sigma_H(nu_E(b)). Applying nu_E to x
identifies these with the displayed regular-left, twisted-right
bimodule. This fixes both inverse conventions.

Let S=Hom_k(X,X)=k as a character bimodule, pi:E→S, and
phi=pi m:I→S. Set zeta=f*⊗f* in E. Its left and right actions
are the character, including in N. Thus

    b_0:S→N,  1↦zeta

is a bimodule map. We claim b_0 phi is nonzero stably.

If it were zero, the corresponding derived map K→N would factor
through a perfect E^e-complex, by the equivalence between the
singularity and stable categories for a self-injective algebra.
Restriction to B^e keeps the intermediate object perfect: an E^e-free
module restricts to E⊗E, which has B^e-projective dimension at
most 8 by tensoring the two finite side resolutions. The bound passes
to sums and summands and then to bounded complexes.

Include the outer B-factors of Bar(B) in K. On restriction to B^e,
the right twist of N is theta^(−2), since sigma_H fixes B and
nu_E|B=theta^(−1). Its double-dual summand is therefore

    (DC_alpha⊗DC_alpha)_(theta^(−2)) = DB_(theta^(−1))=DB_gamma.

Projection onto this summand is a B-bimodule map. The composite
Bar(B)→Res K→Res N→DB_gamma is precisely eta_gamma after the bar
augmentation: its degree-zero value on a⊗c is chi_B(ac)chi_B,
and its higher components are zero. The supposed perfect
factorization would contradict Section 5. Hence b_0 phi≠0 stably.

Frobenius stable duality identifies the transpose of

    phi_*:stableHom_(E^e)(U[1],I)→stableHom_(E^e)(U[1],S)

with precomposition

    stableHom_(E^e)(S,N)→stableHom_(E^e)(I,N),  b↦b phi.

Indeed the Serre functor is nu_(E^e)[−1], so its value on U[1]
is N. The transpose is nonzero by b_0; thus choose beta:U[1]→I
with phi beta≠0. All spaces and choices are over k.

Stable tensor–Hom adjunction for the side-projective source U[1]
identifies phi beta with the evaluated composite

    X[1] --beta X→ IX --mX→ X.

This adjunction uses only self-injectivity: embed the source in a
finite E^e-projective-injective, tensor the right-split embedding
with X, and extend any factorization through an E-projective by
injectivity. Thus the ordinary tensor–Hom adjunction identifies the
two ideals of maps factoring through projectives.

After shifting by −1 and choosing the representative Y, beta gives
an ordinary bimodule map g_H:U_H→Y whose evaluated stable class in
W^0 is nonzero. This is the required lift, for every H≠0.

## 7. Two actions and a finite triangular module

Choose the two lifts for H_1,H_2 and rescale them so that their
evaluations both equal the same nonzero w∈W^0. Choose a finite free
E-bimodule Q and an epimorphism Q→Y; for instance use
Q=E^e⊗_k Y with its action map. Define F by

    0→F→U_(H_1)⊕U_(H_2)⊕Q --(g_(H_1),g_(H_2),pi_Q)→Y→0.

The sequence splits on each E-side, so F is finite and
side-projective. Evaluating on X gives the stable triangle
FX→X⊕X→YX→FX[1]. Put V^a=stableHom_E(X,FX[a]). Section 4 and
its long exact sequence show

    V^0=k v,   p^0(v)=(1,−1),
    p^a:V^a→(H^a)² is an isomorphism for every a>0.

At a=0 use W^(−1)=0 and the map k²→W^0, (c,d)↦(c+d)w.
At a=1 use its surjectivity; for a>1 both adjoining W-groups
vanish. Thus there is no unverified boundary-degree assertion here.

Form

    Lambda = [[E,0],[F,E]].

Choose an ordinary representative v_0:X→FX of v and the embedding
j:X→Ep, 1↦zeta, where p=f⊗f. Define the finite left module

    Z=(X,N_Z,inclusion),
    N_Z=(FX⊕Ep)/{(v_0(x),−j(x)):x∈X}.

The sign agrees with the homological cone differential below. Changing
it by an isomorphism of the second summand would give the same result.
The upper-component functor sends finite Lambda-projectives to
E-projectives, whereas X is nonprojective. Thus Z is nonprojective.

## 8. All positive extensions vanish

Take a complete projective resolution P of X over the self-injective
algebra E, with P_(−1)=Ep and d_0=j epsilon. Introduce the two
column functors

    D_0(M)=(M,FM,1),   D_1(M)=(0,M,0).

They are exact and preserve finite projectives. Module morphisms give

    Hom_Lambda(D_r(M),D_r(N))=Hom_E(M,N), r=0,1;
    Hom_Lambda(D_0(M),D_1(N))=0;
    Hom_Lambda(D_1(M),D_0(N))=Hom_E(M,FN).

Both column complexes D_0(P),D_1(P) are totally acyclic. Their Hom
complexes into the two projective columns of Lambda are sums of
Hom_E(P,E), Hom_E(P,F), and zero. These are exact, since E and F
are projective-injective on the left. Also FP is a complete
resolution of FX. Lift v_0 to a chain map V:D_1(P)→D_0(P), and
form its signed cone P_Z, with

    (P_Z)_j=D_0(P_j)⊕D_1(P_(j−1)),
    d_j=[[d,V_(j−1)],[0,−d]].

This is a totally acyclic complex of finite projective Lambda-modules.
Its degree-zero cokernel is exactly Z: first quotient the lower
component FP_0 by im(Fd_1), and then the remaining relations from
P_0 are (v_0(x),−j(x)). Total acyclicity already proves
Ext_Lambda^a(Z,Lambda)=0 for all a>0.

Use full Hom complexes, with degree-a terms the products over all
j of Hom(P_j,P_(j−a)), and differential

    partial f=d f−(−1)^a f d.

For totally acyclic complexes, the cohomology of this complex agrees
with maps of their stable cokernels, compatibly with composition.
One proves this by lifting maps successively to nonnegative terms
using projectivity, and to negative terms using exactness of Hom
into projectives; the same two recursions identify nullhomotopies
with projective factorizations. Every component is assigned once,
so the product Hom complex is the appropriate one. This argument
uses no characteristic-two identification of plus and minus signs.

In End_Lambda(P_Z), the block from D_0(P) to D_1(P)[1] is zero
already on the level of ordinary maps. The off-diagonal block in
the other direction is a subcomplex, giving

    0→Hom(D_1(P)[1],D_0(P))→End(P_Z)
      →End(D_0(P))⊕End(D_1(P)[1])→0.

The cohomology of the first term in degree a+1 is V^a; the two
diagonal cohomologies in degree a are H^a. The connecting map
Delta^a:(H^a)²→V^a is obtained from the two cross terms of
d f−(−1)^a f d. It is the sum of F(g)v and v[a]h with coefficients
in {1,−1}, depending on the shift identification. These coefficients
are nonzero and are the same for the two projections F→U_(H_i).
Therefore, up to invertible sign changes of its rows and columns,
the projection of Delta^(3m) for m>0 is

    [[H_1^(−m),1],[H_2^(−m),1]] ⊗ id_(P_m).

This follows directly from naturality of the projections and
p(v)=(1,−1): the first action projects to
(U_(H_1)(g),−U_(H_2)(g)), and the second to (h,−h).
Thus no untracked degree-dependent sign can change its rank.
The determinant H_1^(−m)−H_2^(−m) is nonzero for every m>0.
In all other positive degrees H^a and V^a are both zero. Hence
Delta^a is an isomorphism for every a>0. At a=0 it sends the two
scalar arguments to a nonzero signed sum times v, so it is onto.

The long exact sequence of these Hom complexes gives

    0→coker Delta^(a−1)→H^a End(P_Z)→ker Delta^a→0.

Both ends vanish for every a>0, including a=1 by the separate
surjectivity at zero. Complete-resolution comparison identifies
the middle group with Ext_Lambda^a(Z,Z). This proves the asserted
self-orthogonality in all positive degrees and completes the
construction.

## 9. Field scope and what is finite

The construction over Q(i) with q=2, H_1=2, H_2=3 uses only finite
modules, kernels, cokernels, duals, and a finite number of cosyzygies.
The unbounded resolutions are proof devices. The choices of g_H and
v_0 occur in finite-dimensional spaces over the stated field; their
existence with the required properties was proved above. Any such
choices give the asserted finite witness. The campaign contract
allows this symbolic finite construction; a small matrix presentation
of the final algebra is not claimed.

Restriction of scalars from Q(i) to Q preserves the ring and its
module category, finite-dimensionality, projectivity, and the Ext
groups. Thus it gives an example over Q. Extension of scalars then
gives examples over every field of characteristic zero, including C:
finite projective resolutions commute degreewise with field extension,
and projectivity descends along a faithfully flat field extension.

More generally, if a field k of characteristic different from two
has an element q of infinite multiplicative order, adjoin iota if
necessary (a field extension of degree at most two), and choose
H_1=q, H_2=q². The hypotheses are satisfied. Restriction from that
finite extension gives an example over k. In positive characteristic
this covers fields not algebraic over their prime field; it does not
cover finite fields or their algebraic extensions. No assertion
about those remaining fields is made.

## Finite verification and evidence boundary

The QPA program `experiments/auslander-reiten-counterexample/check_quartic_twist.py`
represents this T at q=2 over Q(i) as a 40-dimensional Q-algebra.
It checks all 64,000 basis associativity triples, the central element
i²=−1, 1,600 Frobenius identities, nondegeneracy of the trace pairing,
the Nakayama automorphism and its fourth power, and all four weighted
corner traces. Its local output is
`data/auslander-reiten-counterexample/quartic-twist-Q-i.json`.

Those finite checks support the explicit seed identities. They do
not compute the final enormous bar bimodule, the chosen branch maps,
or the final Ext groups. Sections 2–8 are the all-degree mathematical
argument. No Lean formalization or independent proof audit has been
performed; the owner's standing direction defers the latter.

## Canonical implications

This proves claim 3 of the ARC counterexample thread and completes its
authorized existential campaign. ARC and the Gorenstein-projective
specialization fail over every field of characteristic zero, and over
each field of odd characteristic containing an element of infinite
multiplicative order. The proof is a constructing-agent result, with
the stated independent-audit deferral. The characteristic-two external
claims retain their separate literature and Lean provenance.

The original untwisted induction obstruction in claim 2 remains valid:
the algebra used here is C⋉(DC)_alpha, and its Frobenius Nakayama
twist changes the coefficient bimodule in the trace argument. This is
not a lift over the symmetric algebra excluded by that claim.
