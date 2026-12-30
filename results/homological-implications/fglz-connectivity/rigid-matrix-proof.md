# Two reflection families over k[y]/(y⁴)

Constructing author: `/root/homological_candidates`, 2026-09-28.
Evidence: proved/agent; not independently audited or owner-checked.
This is a disjoint constructing input for `/root/fresh_candidates`: it proves
the matrix-existence and neighboring-compatibility assertions supplied in
that author's interface. It does not inspect or reprove the other author's
algebra reduction, silting-component argument, or computational certificate.

## 1. Statement

Let k be any field and S=k[y]/(y⁴). For every integer i≥0 there is a matrix
F_i∈Mat_(b_i×a_i)(S) with the following properties:

    (b_(2n),a_(2n))     = (2n+1,n),
    (b_(2n+1),a_(2n+1)) = (4n+4,2n+1),       n≥0.

The reduction F_i(0) has full column rank, including the empty-column case
F_0∈Mat_(1×0)(S). The linear map

    d_F : Mat_b(k) ⊕ Mat_a(S) → Mat_(b×a)(S),
          (L,H) ↦ LF−FH

is surjective for every F_i and for every block sum F_i⊕F_(i+1).
The endomorphism ring ker d_(F_i), with the usual composition of pairs, is
isomorphic to k for even i and S for odd i. In particular all F_i are
indecomposable under the equivalence GL_b(k)×GL_a(S).

The first three choices are

    F_0 = the 1×0 empty matrix,
    F_1 = (1,y,y²,y³)^t,
    F_2 = (1,y,y²)^t.

An exact, basis-choice recurrence constructing every later F_i is given below.
No numerical extrapolation is used.

## 2. Linear representations and the defect formula

Let λ:S→k extract the coefficient of y³. The pairing (s,t)↦λ(st) is
nondegenerate. A matrix F∈Mat_(b×a)(S) is thus equivalent to a k-linear map

    T_F: W=S^a → V=k^b,
    (T_F(w))_i = λ(Σ_j F_ij w_j).

Write M_F=(V,W,T_F). Its morphisms to M_G are pairs (L,H), with L k-linear
and H S-linear, satisfying LT_F=T_GH. The matrix form of this equation is
LF=GH. In particular End(M_F)=ker d_F as an algebra.

The S-linear map F:W→S⊗_k V is the adjoint of T_F under the same Frobenius
pairing. This statement fixes the identifications used in the reflections.

Dimension counting gives the exact identity

    dim_k coker d_F = dim_k End(M_F) − (b−2a)².             (2.1)

Indeed the target has dimension 4ab and the domain has dimension b²+4a².
We call F rigid when d_F is onto; this terminology refers solely to (2.1).
The same formula holds for a representation (V,W,g:V→W) in the opposite
orientation, with tangent map (K,L)↦Kg−gL. Its parameter space has dimension
4ab as well.

## 3. First reflection: quotient at the S-vertex

Suppose F(0) has column rank a. Then F:S^a→S^b is a split injection of
S-modules, and

    0 → W --F→ S⊗V --q→ W' → 0                          (3.1)

has W' free of rank a'=b−a. To see this directly, choose an a×a minor
whose constant term is invertible; the resulting direct-summand inclusion
can be completed to an invertible matrix over the local ring S.

Define g:V→W' by g(v)=q(1⊗v). Then

    End(V,W,T_F) ≅ End(V,W',g).                          (3.2)

Proof. An endomorphism (L,H) of F makes S⊗L preserve F(W), hence induces
an S-linear K on W' satisfying Kg=gL. Conversely, if (K,L) satisfies this
identity, then Kq=q(S⊗L), because the elements 1⊗v generate S⊗V as an
S-module. Thus S⊗L preserves ker q=F(W) and induces a unique H. These two
constructions are inverse and respect composition. □

The Euler expression is unchanged:

    (b−2a')² = (b−2a)².

Consequently (2.1) and (3.2) show that this reflection preserves rigidity.
They also preserve indecomposability, as detected by the endomorphism ring.

If the original endomorphism ring is local and a'>0, then g is injective as
a k-linear map. Otherwise a k-vector-space complement to ker g decomposes
(V,W',g) as

    (ker g,0,0) ⊕ (V/ker g,W',g_bar),

with both summands nonzero. This contradicts its local endomorphism ring.

## 4. Second reflection: quotient at the k-vertex

For injective g:V→W', put V'=W'/g(V), as a k-vector space, and let
T':W'→V' be its quotient map. Then

    b'=dim_k V'=4a'−b=3b−4a,
    End(V,W',g) ≅ End(V',W',T').                         (4.1)

Indeed, an S-linear endomorphism K of W' preserves g(V) precisely when it
induces an endomorphism of the quotient V'. The restrictions and quotients
identify the endomorphism pairs on the two sides, respecting multiplication.

Again the Euler expression is unchanged:

    (b'−2a')² = (b−2a')².

Thus the second reflection preserves rigidity and the endomorphism ring.
Express T' by a matrix F' through the Frobenius pairing of Section 2.

If b'>a' and F' is rigid, then F'(0) has full column rank. In fact surjectivity
of d_(F') implies surjectivity after reduction modulo y of

    (L,H_0) ↦ L F'(0)−F'(0)H_0.

For a b'×a' matrix of rank r<min(b',a'), choose bases putting it in the form
diag(I_r,0). Every matrix in this tangent image has zero lower-right
(b'−r)×(a'−r) block, a contradiction. Since b'>a', full column rank follows.

Together the two reflections send the pair of ranks to

    (b,a) ↦ (3b−4a,b−a).                                (4.2)

They are also compatible with finite direct sums: kernels, quotients and the
maps q(1⊗−) can all be taken as direct sums. For a sum of summands to which
the injectivity argument applies, g is therefore injective on that sum.

## 5. Infinite iteration and initial endomorphism rings

The representation F_0 is (k,0,0), with endomorphism ring k. The map T_(F_1)
is a k-linear isomorphism S→k⁴, so after identifying V with S it is
(S_k,S,id). Its endomorphism ring is S. Formula (2.1) makes both seeds rigid.

Let c=b−2a. Formula (4.2) preserves c and sends a to a+c. Starting with
F_0, where c=1,a=0, or F_1, where c=2,a=1, every iteration has a'=a+c>0
and b'=2a'+c>a'. Thus every step is defined by Sections 3–4 and yields a
primitive matrix again. Define F_(i+2) to be this reflection of F_i.

It follows inductively that

    (b_(2n),a_(2n))=(2n+1,n),   End(F_(2n))≅k,
    (b_(2n+1),a_(2n+1))=(4n+4,2n+1), End(F_(2n+1))≅S.

Both endomorphism rings are local over every field; thus all matrices are
indecomposable. Their distinct rank vectors make this an infinite family.

Reflecting F_0 first gives W'=S and g:k→S the inclusion of constants.
The second reflection is q:S→S/k·1. In the quotient basis y,y²,y³, its
Frobenius-adjoint matrix is (y²,y,1)^t, which is equivalent by a constant
row permutation to the stated F_2.

## 6. All neighboring block sums are rigid

There are two seed pairs to check.

For F_0⊕F_1, the respective endomorphism dimensions are 1 and 4.
Furthermore Hom(F_0,F_1) has dimension 4, while Hom(F_1,F_0)=0:
in the model (S_k,S,id), the first morphism is an arbitrary map k→S and
the second is forced to vanish. Thus the sum has endomorphism dimension 9.
Its total ranks are (b,a)=(5,1), for which (b−2a)²=9. It is rigid by (2.1).

For F_1⊕F_2, use F_1=(S_k,S,id) and F_2=(S/k·1,S,q).
A morphism F_1→F_2 is determined freely by multiplication by h∈S on W;
its k-linear component is qh. Hence this Hom space has dimension 4.
A morphism F_2→F_1 would require multiplication by h to vanish on k·1,
which forces h=0 and then the k-linear component to be zero. The reverse
Hom space is zero. End(F_2) consists of the h∈S preserving k·1, hence is
k, in agreement with Section 5. The sum again has endomorphism dimension 9,
and total ranks (7,2) give (b−2a)²=9. It is rigid.

Applying the two reflections to these block sums is permitted by their
summands' primitive matrices and the injectivity proved in Section 3.
It preserves endomorphism rings and Euler expressions, hence rigidity.
Their iterates are precisely

    F_(2n)⊕F_(2n+1),       F_(2n+1)⊕F_(2n+2).

This proves the neighboring assertion for every n≥0. The reductions modulo y
of these sums have full column rank as block sums of full-column-rank matrices.

## 7. An explicit basis-choice matrix recurrence

The proof is constructive. Given F with full column rank modulo y:

1. Choose U∈GL_b(S) with UF=(I_a,0)^t, and let Q be the last b−a rows of U.
   Thus Q:S^b→S^(b−a) is a quotient with kernel im F.
2. Regard the columns of Q as vectors in k^(4(b−a)) using the coefficients
   of 1,y,y²,y³. They are k-linearly independent by Section 3.
3. Choose a k-linear quotient P:k^(4(b−a))→k^(3b−4a) with kernel their span.
4. For a'=b−a and b'=3b−4a, set

       F'_(i,j) = Σ_(r=0)^3 P_(i,(j,3−r)) y^r,

   where column (j,s) of P corresponds to y^s in its j-th S-coordinate.

Then T_(F')=P, so this is exactly the double reflection. All choices merely
give isomorphic representations at the relevant stages. The auxiliary
S-row operation U is used to construct a quotient; it is not asserted to be
an allowed GL_b(k) row equivalence of the original matrix problem.

## Scope and provenance

This note proves a uniform symbolic matrix theorem over every field.
It uses only finite-dimensional linear algebra, free modules over S, the
Frobenius pairing, and explicit kernels and quotients. It invokes no
classification of species, no extrapolation of finite mutation data, and no
GLS reflection theorem. The source suggested by root, GLS arXiv:1410.1403v5,
provides a parallel context, but is not a load-bearing input here.

No algebra/module computation was performed by this note's author. The
constructing algebra reduction and required fixed-instance QPA certificate
belong to the separate author `/root/fresh_candidates`. No canonical file,
manuscript, Git index, or data output was changed here.
