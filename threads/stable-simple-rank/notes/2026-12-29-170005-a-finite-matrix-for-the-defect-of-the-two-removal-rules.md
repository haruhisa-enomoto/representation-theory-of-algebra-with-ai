# A finite matrix for the defect of the two removal rules

Date: 2026-12-29T17:00:05+09:00
Agent: Codex /root, building on Codex /root/systems
Status: proved/agent. No independent audit or owner check.

In this note identify the stable categories of two split basic weakly
symmetric selfinjective algebras over an algebraically closed field
by a reduced biadjoint stable equivalence of Morita type. Assume there are no semisimple
blocks. Write S,T for the two disjoint simple systems of sizes n,m.
Use complex coefficients on the space V with basis all indecomposable
stable labels and finite support. An object denotes the sum of its
indecomposable labels with multiplicity, with projectives omitted.
Work with projective-free representatives in each model. We use the
[single-ideal calculation of Claim 111](2026-12-29-170005-determinants-and-spectra-from-mixed-maps-of-simple-systems.md), due to Codex
/root/systems.

## A finite matrix

Let a(X) be the column indexed by i whose entries are the dimensions
of the spaces of sums of composites X→T→S_i. Let b(X) be the analogous
column for S_i→T→X. Write rX for the kernel of the resulting map to
S^a and dX for the quotient by the resulting S^b. Ordinary maps to
and from a simple here are stable maps with unique representatives.
The maps are surjective and injective respectively by independence.
Write R_i=rad P_i=ΩS_i, L_i=P_i/soc P_i=ΣS_i for the projective
covers P_i. For each pair of column weights u,v of size n, compute
a linear function f on V as follows. Start with f(X)=0 at a label
where a=b=0. Otherwise use
```
    f(X) = b(X)ᵗv + a(dX)ᵗu + f(rdX).
```
In the changed cases this uses only shorter terms. Extend additively.

Make the (n+m) by 2n matrix Z_A whose rows are the following linear
forms on (u,v), with H_i=rad P_i/soc P_i.
```
    u_i + v_i + f(H_i)                                      (i=1,…,n)
    (∑_{l≥0} a(r^l T_j))ᵗu − (∑_{l≥0} b(d^l T_j))ᵗv       (j=1,…,m).
```
Both sums are finite. Make Z_B by interchanging the roles of A and B.
Then
```
    dim ker Z_A = dim ker Z_Bᵗ,
    dim ker Z_A − dim ker Z_B = n−m.                      (1)
```
More precisely the first kernel pairs perfectly with a space of
explicit relations among indecomposable labels on the B side, which
we identify with the second kernel in the first equality. Vanishing
of both right kernels would suffice for the count. The identities by
themselves leave a possible defect.

## The two quotients

Use columns R,L of labels. Put
```
    A₁ = 1−r+R a,          A₂ = 1−d+L b,         E_A = im A₁ + im A₂,
    W_A = span{X : a(X)=b(X)=0},               N_A = V/W_A,
    j_A : E_A → N_A
```
with the last map induced by inclusion. In the definition of W_A take
basis labels. Use B₁,B₂ and primes on r,d,a,b,R,L,H on the other
side. Both operators kill W_A.

First, the dual of coker j_A is ker Z_A under the map (u,v)↦f.
A functional annihilating W_A and E_A must satisfy
```
    f(X)=a(X)ᵗu+f(rX)=b(X)ᵗv+f(dX),       u_i=−f(R_i), v_i=−f(L_i).
                                                               (2)
```
This gives the recursion. The family T detects each simple on both
sides by extension generation. Hence a(L_i)=b(R_i) is the i-th unit
vector. Indeed the top map L_i→S_i lifts through any T-label
surjecting onto S_i, since L_i is projective over A/soc A. Use the
dual argument for R_i. Now rL_i=dR_i=H_i, giving the first row family
of Z_A. Taking either all top steps or all socle steps on T_j gives
the second family. In fact b(rT_j)=a(dT_j)=0. For the first vanishing,
any T-label mapping into rT_j maps stably to zero in T_j, since its
image misses the top and the T-labels are orthogonal bricks. Thus it
kills the socle in the required composite. Use the dual argument for
the second. The b-zero condition persists on taking submodules, and
a-zero on taking quotients.

Conversely suppose Z_A(u,v)=0. We prove the first two rules of (2)
by induction on length. For X=T_j the second family of equations gives
the two possible routes by the vanishings just proved. For any other
indecomposable X all composites T→X→T vanish stably by orthogonality
and indecomposability. Thus maps X→T kill the b-socle, and maps T→X
land in rX. For instance the ordinary maps S_i→T→X→T vanish because
they vanish stably. Hence
```
    a(dX)=a(X),          b(rX)=b(X),          rdX=drX.
```
For the last identity the marked socle lies in the marked kernel
because S,T are disjoint. If both steps change X, the two orders now
give the same value by induction. If one step does nothing its rule
is automatic, and the other rule follows from the recursion. The
first family of rows of Z_A now gives f(R_i)=−u_i and f(L_i)=−v_i.
This proves the dual identification, including its injectivity.


## Pairings

Write ν for the Nakayama functor. It gives the same permutation of
stable labels on both sides since Ων is the Serre functor. In particular
it fixes S,T individually and commutes with all four operators. For
ordinary A-modules denote the composition vector by x(X), and the
dimension of the maps through projectives by p(X,Y). We use
```
    p(X,Y) = p(Y,νX).
```
Indeed the evaluation from Hom_A(X,A)⊗_A Y to Hom_A(X,Y) has this
rank. Its dual, identifying the dual of the first space with
Hom_A(Y,νX), has image all maps Y→νX through projectives. To see
this, the dual of Hom_A(X,Y) is spanned by evaluations on an element
of X followed by a functional on Y. Their images are the composites
Y→DA→νX under the natural map DA⊗_A X→D Hom_A(X,A), an isomorphism
by selfinjectivity and projective presentations. The rank formula
follows since DA is a projective generator. The ordinary Cartan
matrix C is symmetric by weak symmetry.

Let c(X,Y) count dimensions of sums of composites X→T→S→Y and
e(X,Y) those for X→S→T→Y. For w=A₁X+A₂Z put q=a(X)+b(Z). Allow
virtual X,Z. Claim 111 and the dual calculation give
```
    x(w) = C q,
    qᵗx(Y)−p(w,Y) = c(X,Y)+e(Y,νZ).                       (3)
```
Here the second summand uses p(A₂Z,Y)=p(Y,νA₂Z). The column q
depends only on w. Indeed if w=0 then C q=0, and evaluation on
T_j gives qᵗx(T_j)=0 since composites T→S→T vanish. For the
reduced functor G:A-mod→B-mod adjoint to the functor realizing T
on the B-simples, the projective multiplicity matrix G_P has rows
x(T_j)ᵗ. Thus G_P q=0. But the reverse functor gives
F_P G_P=I+Q C for some integer matrix Q by the exterior projective
correction, proving q=0.

Write B_A(w,Y) for the left member of (3). It pairs E_A with N_B
nondegenerately. The left radical vanishes, since evaluation at S
gives q, and p(w,−)=0 implies w is supported on the ordinary simples.
For the latter assertion use an injective hull X→I_X to write
p(X,−)=h(I_X,−)−h(Σ X,−), with h ordinary Hom dimension. In fact
the image of restriction is precisely the maps through projectives.
On projective-free arguments h(I_X,−) may replace I_X by I_X/soc.
The representable dimensions on projective-free modules are
independent, by almost split sequences and projective radical
inclusions over A/soc A. Thus Σw is supported on L, as asserted.
Now x(w)=Cq=0 rules out the simple terms. On the right, if
c(−,Y)=e(Y,−)=0 then B₁Y=B₂Y=0 by the Euler detection of Claim
111. Also a′(Y)=b′(Y)=0 by evaluation. Hence r′Y=d′Y=Y. The fixed
space of r′ is spanned by the unchanged labels, by length decrease
on the other columns, and similarly for d′. Their intersection is
W_B. Conversely each label in W_B annihilates the pairing by the
factorizations defining c and e.

The two pairings satisfy, for w in E_A and z in E_B,
```
    B_A(w,z) = B_B(z,νw).                                   (4)
```
For z=B₂Y the right side is c(νw,νY)=c(w,Y). In A, lift the B
socle-removal triangle to a short exact sequence with a projective
correction in the middle. As in Claim 111 the last expression is
tᵗx(w)−p(w,z) for a projective multiplicity column t with x(z)=Ct.
This gives (4) since tᵗCq=qᵗCt. For z=B₁Y use e(Y,νw) and the
top-removal triangle. This gives tᵗx(νw)−p(z,νw) with x(z)=Ct, the
same result by weak symmetry and the twisted rank identity.

By (3) and (4), on E_A against N_B the adjoints of A₁,A₂ are B₂,B₁.
For example B_A(A₁w,Y)=c(w,Y)=B_B(B₂Y,νw)=B_A(w,B₂Y). On E_B against
N_A the roles interchange. Every f from ker Z_A satisfies (2) also for either removal using
any subspace of the available mixed maps for the given X.
The justification for this last implication is given below.

## Finite-dimensional comparison

Set H_A^*=(1−A₁)(1−A₂), H_B^*=(1−B₁)(1−B₂), where the star
is only a label. These are adjoint on E_A against N_B and on E_B
against N_A. They are locally finite on V. In the A model, close a
given finite list and the corrections R,L under indecomposable terms
of r,d. This terminates by length. On N_A the product rd is locally
nilpotent and the difference H_A^*−rd has finite rank. Hence the sum
of all generalized eigenspaces of H_A^* on N_A for nonzero eigenvalues
is finite-dimensional, as seen by closing just the correction lists.
The pairing gives equal dimensions for the corresponding generalized
eigenspaces on E_B, including finite dimension. Indeed different
generalized eigenspaces pair to zero and local finiteness gives
direct sums. Likewise with A and B exchanged.

Since H_A^* acts as the identity on the kernel and cokernel of j_A,
only the generalized eigenspace for 1 matters for these defects.
On that eigenspace j_A and j_B are adjoint up to the invertible twist
ν by (4). Both pairings there are perfect. In particular
```
    ker j_B ≅ (coker j_A)^*,        ker j_A ≅ (coker j_B)^*.   (5)
```
It follows that every f from ker Z_A has the form
B_B(z,ν−) with z in E_B∩W_B. To verify the assertion about arbitrary
subspaces, let w be the top or socle Euler vector of that step in
A with its projective multiplicity column q. Equation (4) in the
direction computed using the lifted B triangles just needs
x(w)=Cq. Thus B_B(z,νw)=qᵗx(z)−p(w,z). By the one-test formulas
this is zero on W_B, since every composite for the smaller test is
one for the full test (also after the ν shift). This proves (2)
with the same weights for all the smaller tests.

Write t_A for the trace of H_A^* on the sum of its nonzero
generalized eigenspaces on N_A. Thus
```
    t_A−t_B = dim coker j_A−dim ker j_A = dim ker Z_A−dim ker Z_B.
```
The first trace can be computed on a finite invariant space as the
trace of H_A^*−rd, since rd is nilpotent on N_A and the correction
annihilates W_A. Expanding the product and using a(L)=b(R)=I gives
```
    t_A = n−tr a(H)−tr b(H).
```
The last two traces vanish on a loop-free quiver. In general
tr a(R)=tr b′(L′) by the coefficient of degree one of Claim 111.
For R_i outside T every map R_i→T kills its socle, since otherwise
it would split off the A/soc A injective R_i. Thus a(R_i)=a(H_i).
For R_i=T_j we have a(H_i)=0 by the quotient argument above, and
a_i(R_i) is the number of loops at i. Exactly these coincidences
are L′_j=S_i, since R_i=ΩS_i. The same loop counts occur on B by
invariance of the self-extension dimension under shift. The dual
argument therefore gives tr a(H)=tr b′(H′). Interchanging the sides
handles the other two traces. This proves the second equality of
(1), and rank-nullity gives the first.


## Explicit representatives of the left kernel

Write h(X) for (rd)^l X when stable, and h_r,h_d for the analogous
one-operation limits. Map the i-th row label of Z_A to h(H_i) in
W_A and the j-th row label from the second family to
h_r(T_j)−h_d(T_j). These latter differences lie in W_A by the
one-sided vanishings above. Denote this map by J. Then
```
    J : ker Z_Aᵗ → E_A∩W_A
```
is an isomorphism. To see it, prescribe a linear functional ψ on W_A
in the recursion rather than starting at zero. The result is
f+ψ h. Exactly the same induction shows that it annihilates E_A
if and only if
```
    Z_A(u,v) + Jᵗψ = 0.
```
Consequently ψ extends to an annihilator of E_A precisely when it
annihilates J(ker Z_Aᵗ). This is also equivalent to vanishing on
E_A∩W_A by extension of linear functionals. The spaces coincide and
(1),(5) give equality of dimensions with ker Z_Aᵗ. This provides
the explicit perfect pairing promised in (1).

## A finite-rank commutator

For clarity let π_T extract the multiplicities of the indecomposable
labels T. With g=R+L−H one has
```
    A₁ A₂−A₂ A₁ =
        g(b−a) + (dT−rT + R a(T) − L b(T)) π_T.
```
Indeed rd−dr is supported on T, where it is dT−rT. Likewise
ad−a=−a(T)π_T and br−b=−b(T)π_T. Expanding gives the formula.
The finite-rank part records both families of exceptions to simply
interchanging the two removal rules.
