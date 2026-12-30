# Equivariant Ext-finite tensors in every characteristic

Date: 2026-09-09T19:25:36+09:00
Agent: /root/fresh_arc_route; finalized and independently checked by /root
Status: proved/agent extension of the existing stabilizer obstruction; no Tachikawa II resolution

## 1. Exact mechanism and existing exclusions

Let a finite group G act on a finite-dimensional self-injective k-algebra A. A finite right A-module M equipped with a coherent semilinear G-action gives a right module N over B=A skew G. If |G| is invertible in k, then

    Ext_B^n(N,N) = Ext_A^n(M,M)^G   for every n>=0.

This uses an actual equivariant structure, not merely invariance of the isomorphism class. The action on Ext is conjugation by its implementers. The skew-group algebra is finite-dimensional and self-injective, and a B-projective restricts to an A-projective. Thus a nonprojective equivariant M with no positive invariant self-Ext would give the desired classical counterexample.

Boundedness claims 91--92 already establish this transfer, exclude every Schulz tensor by its infinite geometric Nakayama orbit, and exclude every single Liu--Schulz module. They also exclude the Liu--Schulz tensor family in characteristic zero. This note does not treat those previously completed cases as fresh discoveries. It closes the remaining characteristic restriction in the tensor argument, including characteristic two, where the earlier coordinate-axis proof does not apply as written.

## 2. A general bounded-resolution check

Suppose M is nonprojective and Ext_A^n(M,M)=0 for all sufficiently large n. If the dimensions of the terms of a projective A-resolution of M are bounded, then every nonmodular equivariant lift N has Ext_B^1(N,N)!=0.

Indeed, induction is exact and takes projectives to projectives. Separability of A subset A skew G makes N a direct summand of M tensor_A B. Inducing a bounded-dimension A-projective resolution therefore supplies a bounded-dimension B-projective resolution of M tensor_A B; the minimal resolution of its summand N has bounded terms too. Equivariant Ext gives eventual self-Ext vanishing for N, and restriction preserves its nonprojectivity.

If Ext_B^1(N,N) were zero, extension to an algebraic closure would retain nonprojectivity, eventual Ext vanishing and bounded projective terms. Every syzygy of the projective-free part remains rigid. In each of the finitely many possible module dimensions there are only finitely many rigid orbits, since a rigid orbit is open and the representation variety has finitely many irreducible components. Two syzygies repeat, making that nonzero stable module periodic. Its identity then gives nonzero positive self-Ext in arbitrarily large degrees, a contradiction. This is the standard rigidity/periodicity mechanism, with the passage through the skew extension checked explicitly; it is not an additional general periodicity claim.

An ext-finite candidate escaping this test needs unbounded projective terms. The tensor family below genuinely has that property.

## 3. The tensor family and the precise theorem

Fix r>=1. Let all q_i have infinite multiplicative order in k, and lambda_i!=0. Put

    A_i=k<x_i,y_i,z_i>/(x_i^2,y_i^2,z_i^2,
             x_i y_i+q_i y_i x_i,
             y_i z_i+q_i z_i y_i,
             z_i x_i+q_i x_i z_i),
    M_i=A_i/(x_i+lambda_i y_i)A_i,
    A=tensor_i A_i,  M=tensor_i M_i.

No relation or independence assumption is imposed between different q_i. Each A_i is symmetric of dimension eight; A is symmetric of dimension 8^r. The module M has dimension 4^r and local endomorphism algebra, so is indecomposable and nonprojective.

For every finite group G acting on A, every coherent equivariant structure on M, and |G| invertible in k, the lift N to A skew G satisfies

    dim Ext_(A skew G)^1(N,N) >= number of G-orbits of tensor-factor triples >=1.

The factor permutation in this statement is forced by the induced linear action on J(A)/J(A)^2. Neither preservation of the actual factors nor preservation of the grading is assumed. The assertion holds over every field in which the stated parameters exist.

The known minimal rank-one resolutions of the M_i give a minimal tensor resolution with

    beta_n(M)=binomial(n+r-1,r-1),
    dim Ext_A^n(M,M)=binomial(r,n) 3^(r-n)  for 0<=n<=r,
    Ext_A^n(M,M)=0  for n>r.

Thus projective terms are unbounded for r>=2, even though the full self-Ext algebra is finite-dimensional. This theorem does not follow from Section 2.

## 4. Recovering coordinate axes in characteristic two

Let V=J(A)/J(A)^2, with its 3r coordinate axes given by the generators. The quadratic multiplication of the associated graded algebra is intrinsic, even for a nongraded automorphism of A. Hence every automorphism induces a linear automorphism of V preserving

    Q={v in V : v^2=0 in J(A)^2/J(A)^3}.

If char k !=2, the independent degree-two PBW monomials show that Q is exactly the union of the 3r axes: cross terms from different factors have coefficient 2, and the same-factor coefficients are nonzero because q_i has infinite order. This extends the old characteristic-zero argument directly to odd positive characteristic.

Now suppose char k=2. Cross-factor terms disappear, but within each factor the coefficients remain nonzero. Writing a vector's coefficients in factor i as a_i,b_i,c_i, the equations are

    a_i b_i=a_i c_i=b_i c_i=0   for each i.

Therefore Q is the union of exactly 3^r coordinate r-dimensional subspaces U_f, one for each choice f of one axis in each factor. Each U_f is maximal among linear subspaces contained in Q. Conversely, any linear subspace contained in this finite union lies in one of the U_f: the field is infinite, since it contains an element of infinite multiplicative order, and a vector space over an infinite field cannot be a finite union of proper linear subspaces.

The original 3r coordinate axes are recovered intrinsically as the one-dimensional intersections of subfamilies of the maximal subspaces U_f. Indeed every such intersection is spanned by the coordinates on which all choices agree, and each individual axis is obtained by fixing its factor's choice while varying every other factor's choice. For r=1 the maximal subspaces themselves are the axes.

Consequently an automorphism preserving Q permutes the U_f and their one-dimensional intersections, and hence permutes all coordinate axes in characteristic two as well.

Two distinct axes fail to commute in the associated graded algebra exactly when they belong to the same three-generator factor. Same-factor commutators are nonzero because q_i!=-1. Thus the axis permutation necessarily permutes the factor triples, in every characteristic.

## 5. The surviving canonical Ext quotient

The one-factor calculation supplies

    R_i=End_(A_i)(M_i)=k[epsilon_i,zeta_i]/(epsilon_i,zeta_i)^2,
    Ext_(A_i)^1(M_i,M_i)=k eta_i,

and both radical endomorphisms annihilate eta_i on both sides. The class eta_i is represented by the cochain whose value on the first projective generator is y_i. These statements and the tensor Kunneth calculation hold in every characteristic.

Write R=End_A(M)=tensor_i R_i and m=rad R. The intrinsic quotient

    W=Ext_A^1(M,M)/(m Ext_A^1(M,M))

has dimension r. Its basis eta_i is obtained by using eta_i in factor i and the identity in the other factors. It is a quotient representation for every coherent group action, since R and m are intrinsic.

More concretely, M has minimal presentation A^r->A->M with relation generators r_i=x_i+lambda_i y_i. The quotient map to W records the y_i coefficient of a cochain on the i-th projective generator modulo M J(A)^2. The explicit Kunneth basis shows that the kernel is precisely m Ext^1; coboundaries have no degree-one coefficient. Hence arbitrary higher-radical changes in automorphisms and implementers do not change the calculation below.

For a stabilizing automorphism g, let j=sigma(i) be the forced target factor. The relation subspace span(r_i) in J/J^2 is invariant, so there are only two possibilities, modulo J^2:

    plus:  g(x_i)=a_i x_j, g(y_i)=b_i y_j,
           q_j=q_i,       lambda_j=lambda_i b_i/a_i;
    minus: g(x_i)=a_i y_j, g(y_i)=b_i x_j,
           q_j=q_i^-1,    lambda_j=a_i/(lambda_i b_i).

The remaining z-axis maps to the remaining z-axis. An implementing semilinear module isomorphism has some nonzero top scalar kappa. Lifting to the first two projective terms gives a monomial matrix modulo the radical, with entry kappa a_i in the plus case and kappa lambda_i b_i in the minus case. Conjugating the cochain cancels kappa. Every additional matrix term has positive radical degree and multiplies a cochain value in M J, so contributes only in M J^2.

Normalize theta_i=lambda_i eta_i. The resulting action on W is

    g(theta_i)=theta_j   in the plus case,
    g(theta_i)=-theta_j  in the minus case.

These are precisely the previous characteristic-zero formulas, now justified for all automorphisms in every characteristic by Section 4. On each group orbit choose q_0 and write q_i=q_0^(rho_i), rho_i in {1,-1}; this is unambiguous because q_0 has infinite order. Then v_i=rho_i theta_i is permuted without signs by G. In characteristic two both signs equal one, which causes no problem.

It follows that dim W^G is the number of factor orbits. Exactness of nonmodular invariants makes Ext_A^1(M,M)^G surject onto W^G. The equivariant Ext identity proves the asserted nonzero first extension. This retains arbitrary nonlinear algebra automorphisms and arbitrary coherent implementers.

## 6. A genuine characteristic-two finite action with the full Ext answer

As an explicit test, take k to be an algebraic closure of F_2(t), set q=t and lambda=1, and use r=3 identical factors. Let G=C_3 cyclically permute the three factors of A and the three factors of M. This is a genuine coherent action, of invertible order, with no choice of linearization obstruction.

Here dim A=512, dim M=64 and dim(A skew C_3)=1536. The product symmetrizing form on A is invariant under the factor permutation, so the skew-group algebra is symmetric as well. The all-degree equivariant Ext calculation is

    dim Ext_(A skew C_3)^n(N,N) = 11,9,3,1  for n=0,1,2,3,
    Ext_(A skew C_3)^n(N,N)=0              for n>=4.

To check these numbers, use the tensor basis of R_i in degree zero and eta_i in degree one. Degree zero has 27 basis tensors, three fixed and eight other C_3-orbits, giving 11 invariants. Degree one has 27 basis tensors in free orbits, giving nine invariants. Degree two has nine basis tensors in free orbits, giving three invariants. Degree three has the single invariant eta_1 eta_2 eta_3. All higher groups vanish by Kunneth. In characteristic two there are no Koszul minus signs; the three-cycle is also even on the degree-three tensor.

The resolution over A has beta_n=binomial(n+2,2), so this test genuinely leaves bounded projective resolutions. It still retains many first extensions. The theorem in Section 3 excludes every other nonmodular equivariant structure on these tensor heads, not merely this cyclic action.

## 7. Source boundaries and remaining gap

The local catalog and current canonical exclusions were read first. Official arXiv version histories were checked: the existing Erdmann 1511.01418v1, Dugas 1203.2408v1 and Marczinzik 1608.04212v2 remain their current arXiv versions.

- The exact equivariant Ext identity, skew-group self-injectivity and prior Schulz exclusions are in boundedness claim 91 and its note `threads/boundedness-counterexample/notes/2026-09-09-032402-single-equivariant-lifts-and-the-nakayama-orbit-obstruction.md`.
- The one-factor resolution, full Ext calculation, arbitrary implementer computation and intrinsic tensor quotient are proved in boundedness claim 92 and `threads/boundedness-counterexample/notes/2026-09-09-032402-liu-schulz-stabilizers-preserve-the-first-self-extension.md`, especially Sections 3--7. The new ingredient here is the characteristic-two arrangement argument, together with the corresponding all-characteristic nonmodular conclusion.
- Rene Marczinzik, *Gendo-symmetric algebras, dominant dimensions and Gorenstein homological algebra*, arXiv:1608.04212v2, local `references/items/arxiv/1608.04212v2/source/arxiv-source.tex`, lines 971--1005, gives the symmetric Liu--Schulz algebra, modules, syzygies and Hom/Ext formulas. Its r is q^-1 in this note.
- Alex Dugas, *On periodicity in bounded projective resolutions*, arXiv:1203.2408v1, local `references/items/arxiv/1203.2408v1/source/arxiv-source.tex`, lines 125--132, states the complexity-one/open-orbit periodicity theorem. The proof of Section 2 uses the stronger hypothesis Ext^1=0 and checks the necessary skew-extension transport directly.

These are explicit obstructions for the tested equivariantization mechanism, not a resolution of general Tachikawa II and not a claim of publication novelty. A surviving candidate must be a different Ext-finite module with unbounded projective terms, and its actual finite stabilizer action must have no invariants in every positive degree. No such candidate is produced here. Modular group actions and other semisimple Hopf actions are not covered by the invariant-exactness conclusion.

## Canonical implications

Boundedness claim 92 now covers every field admitting the stated parameters,
with invertible group order, and includes the lower bound by factor orbits.
The characteristic restriction on its tensor statement is removed. Root
checked the argument and its one-factor dependencies; /root/fresh_gsc_route
independently checked the characteristic-two arrangement argument and the
explicit C_3 invariant dimensions 11,9,3,1. No data output or computational
engine is used. This construction class gives no Tachikawa II counterexample and no
additional classical resolution.
