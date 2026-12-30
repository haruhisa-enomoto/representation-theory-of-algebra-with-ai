# ENO-004: nonsplit cancellation of the third Ext class

Date: 2026-10-11T16:46:22+09:00
Agent: OpenAI coding agent
Status: proved/agent; constructing-agent proof, not independently audited or owner-checked

## Subsequent enough-injectives update

On 2026-10-11 at 18:23, the [finite-support obstruction](2026-10-11-182338-enough-injectives-finite-support-obstruction.md)
proved that the resolving category res{L_n} does **not** have enough
injectives. The earlier open assessment below is retained as the
construction-time boundary. The [subsequent surjective-arrow proof](2026-10-11-185853-perpendicular-injectives-surjective-arrow-obstruction.md)
also rules out enough injectives for the larger category {}^perp{L_n}.
Neither category is therefore an ENO-004 counterexample. These updates
do not independently audit the infinite-family construction.

## Outcome and boundary

This note constructs, over Q, one ordinary 3249-dimensional algebra C and
infinitely many finite left modules L_n, n>=0, such that

    Hom_C(L_m,L_n) = Q if m=n, and 0 otherwise,
    Ext_C^a(L_m,L_n) = 0 for every a>0 and all m,n.          (1)

Every L_n has infinite projective dimension. This is an infinite
all-degree self-orthogonal family over one fixed ordinary algebra, not
just a family with vanishing Ext-one or a dg-only realization.

It is **not yet an ENO-004 counterexample**. The regular-module calculation
is

    Hom_C(L_n,C) ~= (eC)^{d_n},       d_n=4(n+1),
    Ext_C^2(L_n,C) ~= D L_n,
    Ext_C^a(L_n,C) = 0 for a>0, a!=2,                     (2)

where e is the added vertex and D L_n is inflated from the right B-module
D M_n. In particular the sufficient criterion in claim 15 does not apply.
The explicit category E=res{L_n:n>=0} has the finite Ext-progenerator C
and has no finite Ext-injective cogenerator; each L_n is relatively
injective there. The remaining ENO-004 hypothesis is **enough relative
injectives**, which has not been established.

The construction uses a nonsplit square-zero extension and its ordinary
Morita-context realization. It does not contradict the split-extension
or periodic-input obstructions in the
[previous note](2026-10-11-155108-eno004-periodic-family-and-triangular-obstruction.md).

## 1. Input and a uniform Hochschild class

Work first over k=Q. Let B be the 56-dimensional four-vertex algebra of
[the sl2 construction](2026-10-08-230244-four-vertex-sl2-ext-family.md),
with its characteristic-zero family M_n=M(V_n). The conventions here
are finite left modules and column-action products. Put g=sl2(k), with
basis e,f,h and

    [e,f]=h, [h,e]=2e, [h,f]=-2f.

The homogeneous algebra R has degree-one generators t,e,f,h,
with t central and xy-yx=t[x,y]. The vertices of B are 0,1,2,3,
and e_j B e_i=R_{j-i}. Thus dim B=56 and gl.dim B=3. The inherited
resolution proves

    Ext_B^a(M_m,M_n) = k if m=n and a=0 or 3,
                      0 otherwise.                        (3)

The new regular duality calculation in the previous note also gives
Ext_B^3(M_n,B)=D M_n, with all other regular Ext groups, including
Hom_B(M_n,B), zero. Those constructing-agent results are dependencies,
not claims of an independent audit in this run.

We need a single eta in HH^3(B,B) whose characteristic action on *every*
M_n is nonzero. The following gives one without a genericity assumption.

### A top Koszul cochain

Let V=k t direct_sum g and let W_2 be the space of quadratic relations.
Write

    r_tx = t tensor x - x tensor t,
    r_xy = x tensor y - y tensor x - [x,y] tensor t.

For x,y in g put

    w_txy = t tensor r_xy - x tensor r_ty + y tensor r_tx.

As a member of W_2 tensor V it is

    r_tx tensor y - r_ty tensor x + r_xy tensor t
      - r_t,[x,y] tensor t.

The fourth generator of W_3=(V tensor W_2) intersect (W_2 tensor V) is

    w_g = r_ef tensor h + r_fh tensor e + r_he tensor f.

Its expression in V tensor W_2 is

    e tensor r_fh + f tensor r_he + h tensor r_ef
      - 2e tensor r_tf - 2f tensor r_te - h tensor r_th.

These identities follow by expanding tensors and the three displayed
brackets. The vectors w_g,w_tef,w_tfh,w_the are independent: their
leading terms are the four exterior three-tensors in t,e,f,h.
They form a basis of W_3. PBW gives the quadratic Groebner/Koszul
resolution; alternatively filtering by the number of g-generators
reduces the diagonal Koszul complex to the ordinary polynomial one.
This proves exactness before taking the finite four-layer restriction.

The B-bimodule Koszul resolution stops in degree three, with top term

    Be_3 tensor W_3 tensor e_0B.

Define a cochain on that term by sending w_g to the length-three t-path
and the other three basis vectors to zero. Extend by the outer B-actions.
There is no fourth bimodule term, so it is a cocycle. Denote its class
by eta in HH^3(B,B).

### Evaluation on every M(V)

Tensor the diagonal resolution with M(V). Its right-action part in
homological degree three maps W_3 tensor V to W_2 tensor V. The kernel
which remains after cancelling the contractible t-identity summands is
parametrized by

    v |-> w_g tensor v
          - w_tef tensor rho(h)v
          - w_tfh tensor rho(e)v
          - w_the tensor rho(f)v.                         (4)

To check the asserted kernel, use the expressions in W_2 tensor V above.
The coefficients of r_ef,r_fh,r_he cancel. The remaining three
coefficients are the representation identities

    [rho(h),rho(f)]+2rho(f)=0,
    [rho(e),rho(h)]+2rho(e)=0,
    [rho(f),rho(e)]+rho(h)=0.

The coefficient of w_g in (4) is the identity. Eliminating the
contractible summands along the t-arrows therefore recovers exactly
the three-step module CE resolution used in (3), with (4) as its top
comparison map. This elimination also shows that no additional top
component has been omitted: projection onto w_g is an isomorphism on
the displayed kernel.

Our cochain evaluates on (4) as the identity V->V, since the t-path
acts as the identity. In top CE cohomology its class is the class of
id_V modulo g End_k(V). For V=V_n it is nonzero: trace vanishes on
commutators and Tr(id_{V_n})=n+1!=0. Hence

    eta_{M_n} != 0 in Ext_B^3(M_n,M_n), for every n.        (5)

In particular eta is not a Hochschild boundary. This all-n argument,
not the finite checks at the end, is the uniformity proof.

## 2. A finite ordinary algebra realizing the crossed extension

Regard

    I=DB tensor_k B ~= Hom_k(B,B)

as the bimodule with actions (a F b)(x)=F(xa)b. There is a bimodule
monomorphism

    i:B -> I,    i(b)(x)=x b.

It is injective by evaluation at x=1. Set J=coker i. Coinduction from
the right regular module gives

    Ext_{B^e}^{r}(B,I)=Ext_{B^op}^{r}(B,B)=0,  r>0.

Thus the connecting homomorphism HH^2(B,J)->HH^3(B,B) is an
isomorphism. Choose a normalized Hochschild two-cocycle alpha:B tensor B
-> J whose class maps to eta. All spaces and equations are finite and
rational. A definite choice can be made by ordered row reduction after
choosing the PBW bases and comparison to the normalized bar resolution.
Normalization may be taken relative to the separable vertex algebra k^4.

Let B_alpha be the ordinary square-zero extension with vector space
B direct_sum J and product

    (b,j)(c,l)=(bc, b l+j c+alpha(b,c)).                    (6)

The cocycle identity is precisely associativity. The extension need
not, and in this case cannot, split as an algebra extension.

Now set

    C = [[B_alpha, DB], [B, k]].                         (7)

The B_alpha actions on both off-diagonal spaces factor through B.
The product DB tensor B -> B_alpha is the quotient I->J followed by
J->B_alpha; the reverse pairing B tensor_{B_alpha} DB -> k is zero.
The Morita-context associativity identities hold because J annihilates
both off-diagonal spaces and has square zero. Equation (7), together
with (6), is a finite multiplication-table specification of an ordinary
algebra. No dg algebra is being offered in its place.

Since dim I=56^2 and dim J=56^2-56,

    dim B_alpha=56^2,
    dim C=56^2+2*56+1=3249.

Let e be the lower-right idempotent, and f=1-e. The quotient
C/CeC is B. Define L_n to be M_n inflated through this quotient. Then
L_n has dimension vector (n+1,n+1,n+1,n+1,0). The field, algebra and
extension cocycle are fixed before n varies.

## 3. The derived quotient and its minimal model

The ordinary realization allows an exact dg calculation. Killing e
homotopically gives the dg quotient C/^L CeC. Its f-corner has the
following two-term model Q:

    Q^{-1}=I,   Q^0=B_alpha,   d:I->J->B_alpha,
    Q^a=0 otherwise.                                     (8)

The actions of B_alpha on I factor through B, and I*I=0. The
Leibniz identity follows since J acts trivially on I. Hence

    H^0(Q)=B,    H^{-1}(Q)=B,

where the second copy is identified by i.

For an explicit quotient check, adjoin h of degree -1 with dh=e and
he=eh=h. The f-corner in degree -r is DB h^r B. Since the reverse
pairing is zero, products of two such negative corner elements vanish.
For r>=2 the even and next odd powers form contractible pairs:
d(h^{2s+1})=h^{2s}, d(h^{2s})=0. Removing them leaves (8).
This is the standard Drinfeld model of the idempotent derived quotient,
not the usually false assertion that the ordinary quotient C->B is
homological.

Restriction identifies D(Q) with the right perpendicular of Ce in
D(C). In particular the inflated modules L_n correspond to the
Q-modules M_n, and all their derived Hom groups agree. The image of the
regular Q-module is represented, as a C-module complex, by

    Ce tensor_k eCf -> Cf                                (9)

in degrees -1,0. Its e-component is contractible. Thus the same
identification also applies to Hom into Q, using (9), not by pretending
that C maps strictly to the f-corner Q.

The needed source is Braun--Chuang--Lazarev, *Derived localisation of
algebras and modules*, arXiv:1505.01146v3,
`source/localisation.tex`, lines 1497--1577: the idempotent derived
quotient, its recollement, and its Drinfeld model. The source uses
homological degrees; (8) uses cohomological degrees. We work over a
field, so the left-properness requirement in the displayed model is
satisfied. The explicit contraction above specializes that model to C.

A minimal A-infinity model for Q has underlying graded algebra

    H=B tensor k[epsilon]/(epsilon^2),  |epsilon|=-1,

with epsilon commuting with B. Besides m_2 its only possibly nonzero
operation is

    m_3(b_1,b_2,b_3)=eta(b_1,b_2,b_3) epsilon.             (10)

Here eta denotes a normalized bar representative of the class already
specified. The transferred m_3 is the connecting cocycle of alpha in
0->B->I->J->0, so it has precisely that class. Degree considerations
force m_r=0 for r>=4 and force m_3 to vanish if any input contains
epsilon. These assertions are also visible by lifting alpha to I and
taking its Hochschild coboundary.

Existence and invariance of the minimal model and the bar description
are the standard constructions in Keller, *Introduction to A-infinity
algebras and modules*, arXiv:math/9910179v2, local
`source/ainf.tex`, minimal-model theorem at lines 730--754 and bar
construction beginning at line 1043. A module concentrated in degree
zero transfers to the strict B-action with epsilon acting by zero:
all higher module operations are zero for degree reasons.

## 4. The all-degree cancellation

We spell out the calculation that distinguishes this construction from
a split extension.

For B-modules U,V regarded as H-modules annihilated by epsilon, first
ignore m_3. The graded tensor-product resolution gives

    Ext_H^*(U,V)=Ext_B^*(U,V) tensor k[u],   |u|=2.         (11)

The variable has total degree two because epsilon has degree -1.
For U=V this is the tensor-product Yoneda algebra; u is even and
commutes with Ext_B^*(U,U).

Filter the bar Hom complexes by the number of epsilon inputs. The
m_2 differential preserves this number, whereas the m_3 contribution
lowers it by one on cochains. For the regular coefficient module one
subtracts the epsilon-degree of the output, so that its m_2 action also
preserves the filtration. The first Postnikov differential on (11)
satisfies

    delta(u)=eta_U,
    delta(x)=0 for x in Ext_B^*(U,U).                     (12)

One can see the coefficient and the direction without a convention
about the page number: the bar representative for u takes b epsilon
to the action of b on U. Inserting m_3 into its argument gives exactly
the three-cochain (b_1,b_2,b_3) -> eta(b_1,b_2,b_3)|_U.
Cochains supported on B inputs acquire no such term. The multiplicative
spectral sequence has a derivation differential, hence

    delta(u^r)=r u^{r-1} eta_U.                          (13)

Changing the sign convention for m_3 changes one nonzero common scalar,
not the nonvanishing or the cancellation.

There is no convergence assumption hidden here. For modules in degree
zero and algebra inputs in degrees zero and -1, a cochain of fixed
total degree has bounded bar length and bounded epsilon count. The
filtration is finite in each total degree. The same remains true for the regular coefficient module,
whose degrees are -1 and zero.

Apply this to U=V=M_n. By (3), its algebra in (11) is

    k[u] tensor (k direct_sum k v),   |v|=3, v^2=0.

By (5), after normalizing v the differential is delta(u)=v. In
characteristic zero every v u^r is the boundary of u^{r+1}/(r+1),
and no positive power of u is a cycle. The next page is k in degree
zero only. Thus no further differential or extension can change the
answer. For m!=n the page (11) is already zero in every degree.
Full faithfulness of the quotient realization proves (1) over the
ordinary algebra C.

In particular this is not cancellation over an algebra changing with
n. Neither alpha nor C depends on n, and (13) treats every positive
degree.

## 5. The regular-module defect

This calculation is included to prevent an incorrect inference of
ENO-004 from (1).

### Derived quotient coefficients

For the graded algebra H before inserting m_3, coinduction along
B->H, or the two-term exterior-factor calculation, gives

    Ext_H^a(M_n,H)=Ext_B^{a+1}(M_n,B).

The right side is D M_n in degree a=2 and zero otherwise. The regular
coefficient bar spectral sequence is therefore supported in one total
degree. It follows that

    Hom_{D(Q)}(M_n,Q[a])=D M_n if a=2, and 0 otherwise.   (14)

The degree-two group has its natural right B-action. No splitting of
Q as a dg algebra is used.

### The added projective

Put P_e=Ce and I_e=D(eC), and regard DB as an inflated C-module. There
are exact sequences

    0 -> DB -> P_e -> S_e -> 0,
    0 -> S_e -> I_e -> DB -> 0.                          (15)

In the first, P_e=(DB,k), with the upper-right action; in the second,
I_e=(DB,k), with the lower-left evaluation action. They have the same
dimension vector but are not being identified as modules.

For every inflated B-module U, Hom_C(U,I_e)=D(eU)=0 and I_e is
injective. The two-extension obtained by splicing (15) is the degree-two
bar class u on the coefficient DB. Its leading endomorphism of DB is
the identity: writing i(1)=sum b_j* tensor b_j, its value on phi in DB
is sum phi(b_j)b_j*=phi. This is also a direct identification of the
connecting morphism in (15), including its nonzero normalization.

Since DB is B-injective, the coefficient version of (11) is

    Ext_B^*(U,DB) tensor k[u]=Hom_B(U,DB) tensor k[u].

It is supported in even total degrees, so all differentials vanish.
The connecting two-extension in (15) induces multiplication by u,
an isomorphism between consecutive even groups. The long exact
sequences of (15) consequently give

    Hom_C(U,P_e)=Hom_B(U,DB),
    Ext_C^a(U,P_e)=0 for a>0.                            (16)

### Return to the ordinary regular module

Apply Hom_C(L_n,-) to the localization triangle (9), with first term
P_e tensor_k B. Equations (14) and (16) identify all positive Ext
into Cf with (14). In degree zero, both Hom into Q and its negative
shift vanish, giving

    Hom_C(L_n,Cf)=Hom_B(M_n,DB) tensor B.

Together with the e-column in (16), these maps form the right module
Hom_B(M_n,DB) tensor eC. Since its first factor has dimension d_n,
this proves the degree-zero assertion of (2). The positive degree-two
group has zero e-component, factors through B, and is exactly D M_n
by (14). This proves all of (2).

Thus D C tensor_C^L L_n cannot simply be replaced by L_n[2]: it also
has nonzero degree-zero homology dual to (eC)^{d_n}. Discarding this
extra term would invalidate a direct substitution into the existing
trivial-extension ARC construction. No such substitution is asserted.

## 6. Infinite projective dimensions

Let c=(35,15,5,1), the dimensions of Be_i. Both the left module DB and
the right module B have these vertex dimensions. From
0->B->I->J->0 and (6), the corner dimensions of B_alpha are c_i c_j.
Consequently the Cartan matrix of C is

    (35,15,5,1,1)^t (35,15,5,1,1),                       (17)

of rank one. The split semisimple quotient has five simples; the
nilpotent extension and off-diagonal spaces are in the radical.

The dimension vector of L_n is (n+1,n+1,n+1,n+1,0), which is not in
the rational column span of (17). Every finite-projective-dimension
module has its dimension vector in the integral column span of the
Cartan matrix, by its finite projective resolution. Hence pd_C L_n
is infinite for every n. End_C(L_n)=k also proves indecomposability,
and their dimensions distinguish them.

### Consequences independent of ENO-004

For each N>=1, T_N=L_0 direct_sum ... direct_sum L_{N-1} is a finite
basic self-orthogonal module with N indecomposable summands, over the
same five-simple algebra C. Its dimension is 2N(N+1). In particular
T_6 has dimension 84 and six summands. Thus this construction refutes
not only the rank-five bound but every finite algebra-dependent bound
on the number of summands of self-orthogonal modules over this fixed C.
This strengthens the already recorded refutation of unrestricted
Boundedness; it is not a claim that Boundedness was still open.

The category W=add{L_n:n>=0} is a semisimple wide subcategory of mod C:
all maps are scalar matrices separately on each isomorphism type, so
kernels and cokernels remain in W, and all extensions split. Moreover
its inclusion preserves Ext in every positive degree, all of which are
zero on both sides. This is stronger than an infinite Ext-one-orthogonal
semibrick. The L_n are completely orthogonal exceptional objects in
D^b(mod C), but none is perfect. Their classes in K_0(mod C) are
[L_n]=(n+1)[L_0]; there is no contradiction with the Euler-pairing rank
argument for perfect modules, which does not apply here.

The finite-dimensional data are rational. Degreewise finite projective
resolutions commute with field extension, so the same assertions hold
after extension to any characteristic-zero field. No positive-
characteristic assertion follows: the coefficients r in (13) matter.

This is not an ARC counterexample: Ext_C^2(L_n,C)!=0, and the same
failure holds for every nonzero T_N. Nor does it settle finite-pd
Boundedness, since all these modules have infinite pd. No Wakamatsu
coresolution, symmetric-algebra counterexample, or new finitistic-
dimension or Gorenstein-symmetry refutation is asserted.

## 7. An explicit exact-category candidate

Let

    E=res{L_n:n>=0} inside mod C.

This is the smallest full additive summand-closed category containing
C and the L_n, closed under extensions and kernels of epimorphisms.
It is therefore extension- and summand-closed. Projective covers of its
objects have kernels in E, and C is internally Ext-projective. Thus C
is a finite Ext-progenerator of E.

For every n the all-positive perpendicular ^perp L_n is resolving and
contains C and every L_m, by (1). It contains E. In particular L_n is
an Ext-injective object of E. If E had a finite Ext-injective cogenerator
I, each L_n would have an exact sequence

    0 -> L_n -> I^{r_n} -> X_n -> 0,   X_n in E.

It would split because Ext_C^1(X_n,L_n)=0. Thus all the pairwise
nonisomorphic indecomposable L_n would belong to add I, contradicting
Krull--Schmidt. Hence E has no finite Ext-injective cogenerator.

This establishes the ambient algebra, closure, finite progenerator,
and failure of finite injective cogeneration for a concrete candidate.
It does **not** establish that every object of E embeds in some relative
injective with cokernel in E. In particular C is not relatively injective:
Ext_C^1(Omega L_n,C)=Ext_C^2(L_n,C)!=0. The automatic-enough-injectives
argument for a family containing the regular module cannot be applied.
No assertion that E has enough injectives is made.

## 8. Evidence and literature scope

The exact QPA diagnostic constructs B^op in right-row convention and
its enveloping algebra. It computes

    (dim HH^0, dim HH^1, dim HH^2, dim HH^3)=(1,3,15,17)

and finds that the characteristic map
HH^3(B,B)->Ext_B^3(M_n,M_n) is nonzero for n=0,1,2. It computes that
map by composing Hochschild representatives with B->End_k(M_n), not
merely by checking the dimensions of its source and target.
The [computation manifest](../../../results/enomoto-questions/eno004-hochschild-characteristic.md)
states its bounded scope. It does not construct the 3249-dimensional
algebra or verify (1) over that algebra; Sections 1--6 are the
all-degree mathematical argument.

A forward-citation query for Enomoto's *Classifying exact categories via
Wakamatsu tilting*, arXiv:1610.07589v3, completed through both Semantic
Scholar and OpenAlex in this run (28 and 25 provider records, 27 merged
records). These are discovery leads, not an exhaustive literature-wide
openness certificate. The resolving-completion follow-up does not by
its stated construction supply the missing finite-module injectives
here. No publication-novelty claim is made.

## Canonical implications

Record (1), (2), the fixed ordinary algebra and the all-n Hochschild
cancellation argument as new construction input. This advances beyond
the earlier family retaining third self-Ext: the pairwise positive Ext
groups are now all zero, with no periodicity claim and infinite pd.

ENO-004 remains unresolved. The explicit resolving category E has a
finite Ext-progenerator and no finite Ext-injective cogenerator, but
enough injectives has not been proved. The family does not satisfy
positive regular-module orthogonality. The next construction must
remove or work around the regular degree-two defect while retaining
one fixed algebra and the infinite family. In a trivial-extension
attempt, the nonzero degree-zero regular Hom term in (2) must also be
accounted for, rather than silently discarded.
