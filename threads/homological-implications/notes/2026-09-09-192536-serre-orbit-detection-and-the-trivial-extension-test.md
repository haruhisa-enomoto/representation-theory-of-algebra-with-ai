# Serre-orbit detection and the trivial-extension test

Date: 2026-09-09T19:25:36+09:00
Agent: /root, with /root/fresh_arc_route; independent audits by /root/fresh_nakayama_route and /root/fresh_gsc_route
Status: proved/agent; no Tachikawa II resolution

## 1. General Euler detection theorem

Let A be a finite-dimensional algebra over any field with global dimension d<infinity, and let r be the number of simple modules. Use right modules, nu=- tensor_A^L DA, and F=nu[1]. Let P be a nonzero derived object represented by a bounded complex of finite projectives with all terms in [a,b], and put w=b-a. Under Happel's equivalence D^b(mod-A) -> stable grmod T(A), followed by forgetting the grading, let X be the resulting ordinary finite module (up to projective summands).

For all integers i,

    Hom_st(X,X[i]) = direct_sum_(n in Z) Hom_D(P,nu^n P[n+i]).

Stable graded-to-ungraded Hom decomposes by homogeneous degree because the modules are finite; maps through ungraded projectives decompose into maps through graded projective shifts. Hence this formula does not assert that every ungraded module is in the image. In the reverse direction, rigidity supplies gradability over algebraically closed fields, but that fact is not needed for the direct test here.

Put H(n,m)=Hom_D(P,nu^n P[m]). Serre duality gives

    D H(n,m) = H(1-n,-m).

If Ext^i_T(A)(X,X)=0 for every i>0, the orbit formula first gives H(n,m)=0 for m>n. Its dual then gives H(n,m)=0 for m<n-1. Thus H(n,m) can occur only at m=n-1,n.

For n>=0, nu^n P belongs to D^[a-nd,b]. This follows from the cohomological amplitude [-d,0] of derived tensor with DA. Since P is projective with terms in [a,b],

    H(n,m)=0 unless -w-nd <= m <= w.

Consequently full self-orthogonality of X forces H(n,m)=0 in every degree whenever n>w+1. By Serre duality it also vanishes in every degree for n<-w.

Now let v=[P] in K0(D^b(mod-A)), let N be the integral automorphism induced by nu, and let chi be the integer Euler pairing (dimensions over k). Define c_n=chi(v,N^n v). These integers satisfy the characteristic-polynomial recurrence of the unimodular r by r matrix N. In particular its leading and constant coefficients are units. A block of r consecutive zero values forces the entire bi-infinite sequence to be zero. Eventual vanishing from the previous paragraph therefore implies

    chi(P,nu^n P)=0 for every integer n.

This is a necessary numerical condition for the ordinary image X to be self-orthogonal; it is not sufficient.

There is a finite detection bound when that sequence is nonzero. Among n=w+2,...,w+r+1 some c_n is nonzero. Hence H(n,m) is nonzero for some m between -w-nd and w. Its Serre dual is a summand of Ext^i_T(A)(X,X) with

    i=n-m-1,
    1 <= i <= (d+1)(w+r+1)+w-1.

Thus nonzero Euler data force a positive self-extension in that range. The test whether c_n is identically zero requires only c_0,...,c_(r-1). No positive-definiteness or nonsingularity of the symmetric Euler form is assumed.

## 2. An explicit object that passes the Euler test

The following calculation uses finite **left** modules, paths composed from right to left, and the left Serre functor nu=D Lambda tensor_Lambda^L -. This is the opposite-side form of the preceding theorem.

Let Lambda be the nine-dimensional algebra with vertices 1,2,3, arrows

    beta,gamma:1->2,   u:2->3,   a:3->1,

and relations u beta=0, gamma a=0, a u=0. Write P_i=Lambda e_i and I_i=D(e_i Lambda). The algebra has global dimension four. Put

    P=(P_1 --right multiplication by a--> P_3)

in degrees -1 and zero. Its ordinary derived self-Hom is k in degrees zero and minus one and zero elsewhere. This is the explicit negative-spherelike complex in the [preceding all-degree note](2026-09-09-185059-two-degree-tate-models-and-the-stable-realization-obstruction.md); its thick category is per(k[epsilon]/epsilon^2), |epsilon|=-1.

Let nu=D Lambda tensor_Lambda^L - be the Serre functor. The calculation below proves the exact cross-Serre identity

    dim Hom_Db( nu P, P[d]) = 1   for d=0,1,
                            = 0   otherwise.

Equivalently,

    Hom_Db(P,nu^-1 P)=k,
    Hom_Db(P,nu^-1 P[1])=k.

Under the standard graded trivial-extension realization and the convention that internal grading shift corresponds to F=nu[1], the ungraded stable self-Hom is

    Hom_st^i(N,N) = direct_sum_(n in Z) Hom_Db(P,nu^n P[n+i]).

The n=-1 summands displayed above therefore give

    Ext_(T(Lambda))^1(N,N) != 0,
    Ext_(T(Lambda))^2(N,N) != 0.

These are lower bounds; no assertion is made that other orbit summands vanish in these degrees. Since T(Lambda) has dimension eighteen and is symmetric, this exact proposed stable realization fails already in the first positive degree. A projective summand in a representative of N does not affect the conclusion.

## 3. Projectives, injectives and their finite resolutions

The path bases of the left projectives are

    P_1: e_1,beta,gamma,u gamma;
    P_2: e_2,u;
    P_3: e_3,a,beta a.

The socles of the injectives I_1 and I_3 are S_1 and S_3 respectively. Their concrete descriptions are

    I_1=P_3/(k beta a),
    I_3=P_1/(k beta).

For I_1 the dual basis is dual to the paths e_1,a ending at vertex 1; its top is S_3 and a takes its top to its S_1 socle. For I_3 the dual basis is dual to e_3,u,u gamma; it is the length-three string with maps gamma followed by u. These descriptions hold over every field.

In both displayed quotients the kernel is S_2. The minimal projective resolution of S_2 is

    0 -> P_2 --gamma--> P_1 --a--> P_3 --u--> P_2 -> S_2 -> 0.

All displayed arrow labels mean right multiplication. It follows that the two injectives have minimal resolutions

    I_1: 0 -> P_2 --gamma--> P_1 --a--> P_3 --u--> P_2 --beta a--> P_3 -> I_1 -> 0;
    I_3: 0 -> P_2 --gamma--> P_1 --a--> P_3 --u--> P_2 --beta-->   P_1 -> I_3 -> 0.

Their positive projective terms are the same; only the zeroth term and the first displayed map into that term differ.

## 4. The four ordinary Ext computations

Apply Hom_Lambda(-,P_1) to either resolution. The positive cochain terms and maps are

    degree 1: k beta direct_sum k gamma
          -> degree 2: k(u gamma)
          -> degree 3: k e_1
          -> degree 4: k beta direct_sum k gamma,

where the first map sends beta to zero and gamma to u gamma, the next map is zero, and the last sends e_1 to gamma. In degree zero, the I_1 resolution has k(u gamma) and zero outgoing map, whereas the I_3 resolution has k e_1 and outgoing image k beta. Hence

    Ext^d(I_1,P_1)=k  for d=0,1,4, and zero otherwise;
    Ext^d(I_3,P_1)=k  for d=4,     and zero otherwise.

Now apply Hom_Lambda(-,P_3). In both cases the positive cochain complex is

    degree 1: k(beta a)
          -> degree 2: k e_3
          -> degree 3: k a
          -> degree 4: k(beta a),

with consecutive maps zero, an isomorphism, and zero. In degree zero the first outgoing map is an isomorphism onto k(beta a), both for I_1 and I_3. Thus

    Ext^d(I_1,P_3)=Ext^d(I_3,P_3)=k  for d=4,
                                            =0  otherwise.

These calculations are direct consequences of u beta=0, gamma a=0 and a u=0. They use actual finite projective resolutions, not an Euler or dimension-only inference.

In each of the two degree-four groups Ext^4(I_j,P_1), a generator is the class of beta modulo k gamma. Postcomposition with P_1 --a--> P_3 sends it to beta a, the generator of Ext^4(I_j,P_3). Therefore

    Ext^4(I_j,P_1) -> Ext^4(I_j,P_3)

is an isomorphism for j=1,3.

## 5. Applying the two triangles

The complex P lies in the triangle

    P_1 --a--> P_3 -> P -> P_1[1].

The tables in Section 4 and the degree-four isomorphisms give

    Hom_Db(I_3,P[d])=0 for every d;
    Hom_Db(I_1,P[d])=k for d=-1,0, and zero otherwise.

For example the d=-1 group for I_1 is its Hom into P_1, and the d=0 group is Ext^1(I_1,P_1). The only potential high-degree groups cancel through the verified degree-four isomorphism.

Applying nu to the defining two-term complex gives the triangle

    I_1 -> I_3 -> nu P -> I_1[1].

The map I_1->I_3 sends the top S_3 of I_1 onto the socle S_3 of I_3. This can also be checked by dualizing the map e_3 Lambda->e_1 Lambda, x->a x: it sends e_3 to a and kills u,u gamma. Its exact form is not needed for the final Hom argument, because RHom(I_3,P)=0.

Applying RHom(-,P) gives

    RHom(nu P,P) = RHom(I_1,P)[-1].

Thus its cohomology is k in degrees zero and one, proving Section 2. The negative shift is essential: H^d(C[-1])=H^(d-1)(C).

There is also a direct chain-level witness for the degree-zero group. Resolve I_1 and I_3 as above and lift their map using right multiplication by u gamma on the zeroth projectives and zero on all positive resolution terms. This is a valid lift because beta a u gamma=0. The resulting projective representative C of nu P has C^0=P_1, C^(-1)=P_2 direct_sum P_3 and differential `(beta,u gamma)` into degree zero. Its next differential has diagonal entries u and -beta a. Define C->P by zero in degree zero, by `(0,u gamma)` from C^(-1) to P_1, and by zero in every other degree. It is a chain map since u gamma a=beta a u gamma=0.

A degree-minus-one homotopy can only have the component h^0:P_1->P_1, which is a scalar lambda times the identity. Its boundary has components lambda a in degree zero and lambda(beta,u gamma) in degree minus one. This cannot equal the displayed map. Thus the map is nonzero in the derived category, confirming the first positive orbit contribution independently of the complete Ext table.

## 6. Why the numerical condition does not suffice

For this Lambda, in the left-projective basis, the Euler matrix C, the Serre matrix N and v=[P] are

    C = [[1,0,1],[2,1,1],[1,1,1]],
    N = C^(-1) C^t = [[-1,0,0],[0,-1,0],[2,2,1]],
    v = (-1,0,1).

Direct multiplication gives Nv=-v and v^t C v=0. Hence chi(P,nu^n P)=0 for every integer n. The nonzero cross-Serre groups in degrees zero and one have cancelling Euler contributions. They exclude the ordinary module although every numerical test in Section 1 vanishes.

There is a further exact consequence of the support argument. If a nonzero P with projective width w did give a self-orthogonal ordinary image, the objects F^((w+2)j)P, j>=0, would be nonzero and mutually orthogonal in every degree. Every finite direct sum of them would be presilting. This follows by translating their Hom groups to H(n,m) with n>w+1 or n<-w. It is not a contradiction established here: no independence of their K0 classes, admissibility of their thick subcategories, or bound on arbitrary presilting summands has been proved.

## 7. Sources and audit

Chan--Darpo--Iyama--Marczinzik, *Periodic trivial extension algebras and fractionally Calabi--Yau algebras*, arXiv:2012.11927v4, local `references/items/arxiv/2012.11927v4/source/arxiv-source.tex`, lines 499--523, gives the derived Nakayama functor, Happel equivalence and graded Serre diagram; line 864 explicitly identifies internal grading shift with nu[1]. The standing field is arbitrary (line 383). The equivalence used here does not require the separability assumptions imposed in some later periodicity theorems of that paper.

The explicit Lambda and P are the Hochenegger--Kalck--Ploog fixture in *Spherical subcategories in representation theory*, arXiv:1502.06838v4, local `references/items/arxiv/1502.06838v4/source/spherelike-rt.tex`, lines 174--206. Their dimension, global dimension and intrinsic self-Hom were independently verified in the preceding all-degree note. The finite resolutions and cross-Serre groups in Sections 3--5 are proved here symbolically.

Root supplied Section 1 and the orbit test. /root/fresh_nakayama_route independently audited its full proof, field scope, source convention and numerical bound; /root/fresh_arc_route separately checked the support and recurrence argument. /root/fresh_arc_route supplied the explicit cross-Serre calculation, which /root/fresh_gsc_route and root independently checked. Root also checked the displayed chain-map witness. No computational engine or finite search is used. Publication novelty has not been assessed.

## Canonical implications

HI claim 94 records the general detection theorem. The specific eighteen-dimensional trivial-extension realization of the object in HI claim 92 is not a Tachikawa II counterexample: its first and second self-Ext groups are nonzero. Realization by another symmetric algebra, or a different object whose full Serre orbit has the required vanishing, remains open. The classical target, allocation and resolution counts do not change.
