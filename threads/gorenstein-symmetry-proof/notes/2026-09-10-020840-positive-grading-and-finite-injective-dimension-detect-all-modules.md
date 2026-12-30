# Positive grading and finite injective dimension detect all modules

Date: 2026-09-10T02:08:40+09:00
Agent: /root
Status: proved/agent; independently audited; publication novelty unchecked.
Provenance: /root proposed the reciprocal-determinant proof; /root/fresh_nakayama_route independently checked it, simplified the ordinary-module passage, and audited division-ring weights and source scope. /root/fresh_arc_route independently audited the split proof. The split determinant mechanism is also a consequence of existing HI82, as explained below.

## 1. Statement

Let A be a finite-dimensional nonnegatively graded k-algebra with
semisimple A_0. Suppose n=id(_A A) is finite. Then every finite LEFT
A-module M satisfies

    dim_k M <= K_A sum_(i=0)^n dim_k Ext_A^i(M,A)               (1)

for a constant K_A depending only on A. In particular,

    Ext_A^i(M,A)=0 for every i>=0  implies  M=0.

The module need not admit a grading. The field is arbitrary, and neither
splitness nor separability of A_0 is required. The grading need not be
generated in degree one. This proves Strong Nakayama for the stated class;
it does not prove finite right injective dimension or the conjecture for
arbitrary finite-dimensional algebras.

## 2. The graded Euler matrix, including division-ring weights

First let A be basic, with A_0=product_i D_i a product of division
k-algebras. Write e_i for their identities, delta_i=dim_k D_i, and
W=diag(delta_i). Let S_i be the corresponding left simples. Put

    C(z)_ij = sum_d dim_k(e_i A_d e_j)/delta_i * z^d,
    B(z) = W^(-1) C(z)^T W,
    p(z) = det C(z).

C is the graded LEFT projective composition-multiplicity matrix, while
the jth column of B is the graded RIGHT composition vector of e_j A.
Both have integral coefficients and constant matrix I. The division-ring
dimensions belong to the row index in both cases. In particular p(0)=1
and det B=p.

For a finite graded module, record the Hilbert polynomial of each vertex
space divided by delta_i. Use columns for both left and right modules.
A homogeneous map of degree s sends M_d into N_(d+s). Define F(z) by
putting in its jth column the alternating graded RIGHT composition vector
of Ext_A^i(S_j,A), summed over 0<=i<=n. It is an integral Laurent-polynomial
matrix.

The completed Euler calculation gives

    F(z) = B(z) C(z^(-1))^(-1).                               (2)

Here is the convergence justification. In a minimal graded projective
resolution of S_j, all projective generators in stage i have degree at
least i, because rad A=A_(>0). If b_i(z) records their shifted multiplicities,
then sum_i (-1)^i b_i(z) exists coefficientwise at z=0 and equals
C(z)^(-1) times the jth standard column. Applying Hom_A(-,A) replaces
each Ae_l by e_l A and reverses its shift. Its maximum internal degree
in stage i is at most L-i, where L=max{d:A_d!=0}. Consequently the
dual Euler sum is coefficientwise finite at z=infinity. Taking the Euler
characteristic separately in every internal degree proves (2). Finite
left injective dimension then identifies this completed sum with the
finite Laurent-polynomial matrix F above. This is the division-ring
version of the calculation in [HI80](../../homological-implications/notes/2026-09-09-162138-a-graded-cartan-bound-for-strong-nakayama-detection.md).

Taking determinants in (2) gives

    det F(z)=p(z)/p(z^(-1)),
    det F(z) det F(z^(-1))=1.

Both factors in the last equality are in Z[z,z^(-1)]. The units of this
ring are precisely the signed monomials. Since the degree at infinity of
the displayed quotient is d=deg p, it follows that

    det F(z)=epsilon z^d,       epsilon in {1,-1},
    p(z)=epsilon z^d p(z^(-1)),
    F(1) belongs to GL_r(Z).                                  (3)

This evaluates the Laurent matrix F, not the possibly undefined quotient
p(1)/p(1). In particular, singularity of the ordinary Cartan matrix
C(1) does not invalidate (3). All arithmetic here is in integer
multiplicities, independently of char k.

## 3. Forgetting the grading

For ANY finite left module M, let m be its composition-multiplicity
column and put

    chi(M)=sum_(i=0)^n (-1)^i mult_right Ext_A^i(M,A).

The long exact Ext sequence terminates above n. Thus chi is additive on
every short exact sequence, and a composition series gives

    chi(M)=F(1)m.                                             (4)

No grading of M is used. Invertibility in (3) proves Strong Nakayama.
Moreover dim_k M=||Wm||_1. Taking the induced column-sum matrix norm gives

    K_A=||W F(1)^(-1) W^(-1)||_1,
    ||Wm||_1 <= K_A ||W chi(M)||_1
             <= K_A sum_(i=0)^n dim_k Ext_A^i(M,A).

This proves (1); replacing K_A by its ceiling gives an integer constant.
In the conventions of GSC67, where
E_ji=sum_q (-1)^q dim_k Ext_A^q(S_j,Ae_i), one has
F(1)=W^(-1)E^T. In particular det E=epsilon det W.

For arbitrary semisimple A_0, choose one primitive idempotent from each
matrix block and let e be their sum. It is full already in A_0, so
eAe has the grading used above and is Morita equivalent to A. The
transported regular module eA is a projective generator with
add(eA)=add(eAe). Finite left self-injective dimension and total Ext
orthogonality to the regular module are therefore preserved. The exact
Morita equivalence and its inverse compare k-dimensions by fixed finite
constants, as do the regular projective generators and their summands.
Thus (1) transfers after changing K_A.

## 4. Checks and literature boundary

For the radical-square-zero oriented two-cycle over any field,

    C(z)=[[1,z],[z,1]],  p(z)=1-z^2,
    F(z)=z [[0,1],[1,0]].

Here C(1) is singular and F(1) is a permutation matrix. For A=C
viewed as an R-algebra with trivial grading, W=(2), C=F=(1), and
E=(2). These check both the singular-Cartan passage and the weights.

The split conclusion can also be extracted from
[HI82](../../homological-implications/notes/2026-09-09-165909-graded-wakamatsu-coresolutions-and-euler-cancellation.md): apply its graded Wakamatsu theorem to the left A^op-module DA.
Its projective Euler matrix P is unimodular, and dualizing the finite
resolutions of D(Ae_i) gives F(z)=P(z^(-1))^T. Combine this with the
ordinary Euler additivity already proved in
[GSC67](2026-09-08-210542-euler-matrix-strong-nakayama-and-nonsplit-correction.md).
Thus the split determinant mechanism is already present in the repository;
the all-module bound is an extracted consequence. The direct proof above
also establishes the nonsplit extension outside HI82's stated scope.

Two classical sources were checked for the exact scope of their statements:

- George V. Wilson, *The Cartan Map on Categories of Graded Modules*,
  Journal of Algebra 85 (1983), 390–398, Theorem 2.1 and its following
  remarks, printed p. 396. The theorem states generalized Nakayama, and
  the first remark identifies the completed basis-change coefficients
  with alternating graded Ext dimensions. Local text:
  `references/derived/text/wilson-cartan-graded-modules.txt`, lines
  512–544; the displayed formula was checked against the existing
  printed-p. 396 image under `references/derived/pages/`.
- K. R. Fuller and B. Zimmermann-Huisgen, *On the Generalized Nakayama
  Conjecture and the Cartan Determinant Problem*, Transactions of the
  AMS 294 (1986), 679–691, Theorem A and concluding remark, printed
  pp. 686–687. The theorem includes positive gradings; the remark
  assumes finite left injective dimension and nonsingular ordinary
  Cartan and concludes generalized Nakayama. Local text:
  `references/derived/text/fuller-huisgen-zimmermann-gnc-cartan-1986.txt`,
  lines 398–412 and 498–502. The side in the remark was checked against
  `references/derived/pages/fuller-huisgen-zimmermann-gnc-cartan-1986/paper_p9.png`.

Neither inspected passage explicitly states the all-module Strong Nakayama
conclusion proved here. The local-catalog and focused public searches do
not certify publication novelty or absence of another source. No new
literature theorem is required by this proof.

## Canonical implications

GSC67 now has a positive-grading sufficient condition that includes
singular ordinary Cartan matrices and detects all finite modules. HI80
retains its independent scope without finite injective dimension. The
general arbitrary-module transfer for HI80 remains open. No classical
resolution count changes, and the full-resolution goal remains active.
