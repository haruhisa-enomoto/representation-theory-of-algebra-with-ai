# Bounded factorization closure over a finite field

Date: 2026-10-24T02:56:35+09:00
Agent: /root/field_reductions (constructing proof); /root (integration and computational handoff)
Status: proved/agent; not independently audited or owner-checked.

This note develops a finite closure construction relevant to Cartan-proof
Claim 73. It does not prove strictness of the shifted cover sequences or a
field-wide Cartan determinant theorem. The existing computational example
and its proof are not independently rechecked here.

## The finite closure theorem

Let A be a finite-dimensional algebra over F_q, and let T be a finite set of
nonzero indecomposable A-modules. Put

    D = max {dim_(F_q) X : X in T}.

There is a smallest set T* of indecomposable isomorphism classes containing
T and closed under the following operation:

    for a map f:X->Y with X,Y in T*, adjoin every indecomposable
    summand of ker f, im f, and coker f.

This set is finite, and every object of T* has dimension at most D. Its full
additive closure C=add(T*) has the following properties.

1. For every morphism between indecomposable objects of C, its actual kernel,
   image, and cokernel belong to C.
2. Every morphism between indecomposable objects that is neither a
   monomorphism nor an epimorphism lies in rad_C^2.
3. Every intrinsic irreducible morphism in C is an actual monomorphism or
   epimorphism in mod A.
4. Every vertex of the radical quiver of End_A(direct-sum T*) is loop-free.
   This assertion concerns its radical-bimodule layer even when some
   indecomposables have nonsplit endomorphism division rings.

No bound on module dimensions is being deduced from finite global dimension.
The number D is taken from the finite input. In fact finite global dimension
is not needed for this theorem.

### Proof of termination

The kernel and image of f:X->Y have dimension at most dim X, and its cokernel
has dimension at most dim Y. Every indecomposable summand of these modules
therefore has dimension at most D. The same bound holds at every stage.

There are only finitely many isomorphism classes of A-modules of dimension
at most D over F_q. For example, if a=dim_(F_q) A, choosing a basis of an
r-dimensional module represents its action by a-tuple of r-by-r matrices.
Thus the total number of possible isomorphism classes in dimensions 1 through
D is at most

    sum_(r=1)^D q^(a r^2).

The algebra relations and changes of basis only decrease this upper bound.
At a stage with a nonempty defect, adjoining one missing isomorphism class
strictly decreases the number of still-absent classes in this finite set.
This is a terminating closure process. Equivalently one can intersect all
closed subsets of the finite universe that contain T; this gives the same
smallest closure. No enumeration is needed for the existence proof.

### Proof of the radical assertions

Suppose f:X->Y is neither monic nor epic, where X and Y are indecomposable.
Write I=im f=direct-sum_j I_j. Each I_j belongs to C and has dimension
strictly smaller than both X and Y. Factor f through I. Each component map

    X -> I_j -> Y

is radical because its source and target are nonisomorphic indecomposables.
Hence f is a sum of products of two radical maps, so f belongs to rad_C^2.
An irreducible map cannot lie there, proving assertions 2 and 3.

For an endomorphism f of an indecomposable X, every radical f is a
noninvertible linear endomorphism. If f is nonzero, its image has dimension
strictly smaller than X, so the same image factorization shows

    rad_C(X,X) = rad_C^2(X,X).

The zero map causes no exception. This proves assertion 4. Closure under
images alone suffices for assertions 2--4; adjoining kernels and cokernels
gives assertion 1 at no cost to the dimension invariant.

## Applying the theorem to the finite simple-resolution data

For an A of finite global dimension, take T to consist of all indecomposable
projectives, all simples, and all indecomposable simple-syzygy summands.
There are finitely many because the finitely many simple resolutions
terminate. The theorem supplies a finite enlargement C with all the
properties above. It repairs every missing image factorization of an
endomorphism of one of these objects, including any such factorization
arising later in the same bounded closure. It therefore removes the
particular kind of radical-quiver self-loop seen in Claim 73.

There is also a version with a chosen total-dimension cap. Fix any finite
family of exact diagrams, such as the actual projective-cover sequences of
the original simple syzygies. Choose D large enough for the total dimensions
of every displayed source, target, and kernel, not just their indecomposable
summands. Closing under kernels, images, and cokernels of maps whose two
endpoints have total dimension at most D still terminates in the same finite
universe. Thus the inability to write down the original ordinary cover
sequences is not the issue: those sequences can all be kept inside a fixed
finite diagram from the start.

Neither version asserts that the intrinsic filtrations on those sequences
are strict. It also does not assert that every newly adjoined module must
have its projective-cover sequence adjoined recursively. Such a requirement
would be additional to Claim 73's criterion, which only asks about the fixed
finite family of original simple syzygies.

## The exact filtration condition still missing

Use the intrinsic filtration from Claim 73,

    F^r X = direct-sum_i rad_C^r(P_i,X),

identifying Hom_A(A,X) with X. Consider one of the fixed cover sequences

    0 -> K=direct-sum_a Y_a -> P=direct-sum_b P_(j_b) -> X -> 0.

After choosing the proposed integer shifts on the summands, write G^r K
and G^r P for the resulting direct-sum filtrations. Strictness requires the
following equalities for every r:

    pi(G^r P) = F^r X,
    inclusion(G^r K) = K intersect G^r P.

The finite closure theorem proves only that the relevant ordinary modules
and the images of individual indecomposable morphisms are objects of C.
It does not prove either equality of these subspaces. In particular:

- A map P_i->X can have a long radical factorization in C without the
  selected lift to P having the shifted factorization length required by
  the first equality.
- The filtration induced on K from P need not be the direct sum of uniform
  shifts of the intrinsic filtrations on its summands Y_a. This is the
  separate content of the second equality.

These are requirements, not assertions that failure occurs for every
bounded closure. The present construction supplies no theorem deciding them.

Passing from indecomposable endpoints to matrices of maps does not preserve
the dimension invariant: C is additive and therefore already contains
arbitrarily large direct sums. A map between such sums can have a large
indecomposable image or cokernel, despite all its matrix entries running
between small indecomposables. The next example makes this obstruction
explicit at global dimension one.

## Direct-sum closure has no uniform dimension bound even for a hereditary algebra

Let A be the path algebra of the two-arrow quiver 1 => 2 over any field.
Use its representation convention with two linear maps from the vector
space at vertex 1 to that at vertex 2. Let

    P_0 = (0,k),
    P_1 = (k,k^2),

where the arrows of P_1 send 1 to the two standard basis vectors. These are
the two indecomposable projectives. For n>=1 define X_n by

    (X_n)_1 = k^n,       (X_n)_2 = k^(n+1),
    a(e_i)=f_i,          b(e_i)=f_(i+1),      1<=i<=n.

There is an exact projective-cover sequence

    0 -> P_0^(n-1) -> P_1^n -> X_n -> 0.

At vertex 1 the last map is the identity. At vertex 2 it sends the two
basis vectors in the i-th projective copy to f_i and f_(i+1). Its kernel is
zero at vertex 1 and has basis beta_i-alpha_(i+1), 1<=i<n, at vertex 2.
This is P_0^(n-1). The map induces an isomorphism on tops, so it is the
projective cover.

Each X_n is absolutely indecomposable. Indeed, if (U,V) is an endomorphism,
the equations Va=aU and Vb=bU yield, for 1<=i<n,

    b U e_i = a U e_(i+1).

Comparing the first and last coordinates and then the middle coordinates
gives

    U_(1,i+1)=0,     U_(n,i)=0,
    U_(j-1,i)=U_(j,i+1)          (2<=j<=n).

The recurrence and boundary equations force every off-diagonal entry of U
to vanish and all diagonal entries to agree. Then Va=aU and Vb=bU force V
to be the same scalar, since the two arrow images span k^(n+1). Thus
End_A(X_n)=k, and this calculation is unchanged by any field extension.

Consequently the cokernels of maps between finite sums of just P_0 and P_1
already include indecomposables X_n of dimensions 2n+1 for every n. This
holds over every finite field and for an algebra of global dimension one.
It refutes the possible dimension-invariant extension from individual
indecomposable maps to arbitrary direct-sum maps. It is not a counterexample
to Claim 73's criterion or to the Cartan determinant conjecture.

## Scope of the return

The finite-field closure construction provides a proved termination
invariant and eliminates every intrinsic radical self-loop. It is a finite
way to adjoin actual missing factorizations, without demanding all of mod A.
The direct-sum example proves that its dimension argument cannot support
unrestricted kernel/image/cokernel closure on the additive category.

For the proposed Cartan proof, the remaining task is precisely the pair of
strict-filtration equalities above for the original finite family of cover
sequences. Neither ordinary closure nor absence of radical-quiver loops
establishes them. No computation is used in the closure theorem or the Kronecker example.

## Computational handoff for the selective-image example

A separate constructing-agent diagnostic adjoined exactly the three missing
image modules from the preceding finite-syzygy note. Over GF(2), it has
14 indecomposables, total module dimension 89, and endomorphism dimension 242.
No corner polynomial has been computed. The following guarded attempts are
resource outcomes only, not evidence against the repair:

- Bound-quiver reconstruction requested a 2,691,835,488-byte allocation under
  a 1.5 GiB virtual-memory cap and aborted after approximately 117 seconds.
- GAP/QPA EndOverAlgebra reconstruction timed out at 180 seconds before any
  radical series was obtained.
- A direct-basis attempt constructed the Rust endomorphism object in 0.070
  seconds, then timed out at 180 seconds during matrix-basis acquisition.
  Its log does not distinguish which of the two basis getters was unfinished.
  No bases were exported and GAP did not start in that attempt.

The existing engine supports the direct route: qpa-rust's endomorphism and
radical matrix bases, and QPA summand projectors, can be exported to GAP's
AlgebraWithOne, Subspace, ProductSpace and Peirce projections. The API was
located; successful basis acquisition remains unestablished for this example.
No library change or custom replacement of algebra/module operations was made.
The diagnostic scripts and exact resource records remain disposable under
`.research-scratch/cartan-determinant-proof/2026-10-24-flexible-field/graded-realization/`,
in the selective-image files and the direct-radical/ and direct-basis/
subdirectories. They are not mathematical dependencies of this note.

## Canonical implications

A finite-field factorization closure exists with a proved dimension invariant;
the lack of such a finite ordinary diagram is no longer the issue for this
particular closure rule. The remaining proof burden is strict transport of
the fixed simple-resolution cover sequences. Arbitrary direct-sum closure
cannot inherit the same dimension bound. The specific fourteen-object repair
remains undecided, and no field-wide CDC case is proved. This is progress
within the unrestricted, freely variable-field proof goal, not completion.
No new data/ output is used by this checkpoint.
