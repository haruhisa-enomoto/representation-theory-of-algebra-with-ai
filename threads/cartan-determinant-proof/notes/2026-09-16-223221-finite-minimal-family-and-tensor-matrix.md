# The finite family of minimal modules and its tensor matrix

Date: 2026-09-16T22:32:21+09:00
Agent: /root
Status: proved/agent

## Statement

Keep the rank-two negative-determinant, global-dimension-four setup
over an algebraically closed field. Put M=rad P_d.

Consider all nonzero submodules H<=M with pd H<=2 which are
inclusion-minimal with that property. Unlike the smallest-dimension
choice in Claim 63, this allows different dimensions. There are
only finitely many isomorphism classes of such modules. Choose
representatives H_1,...,H_s, and put

    L_i=Hom_A(H_i,A),       I_i=Tr_(H_i)(A).

They are pairwise Hom-orthogonal bricks, and simultaneous evaluation
is an injective bimodule map

    direct_sum_i L_i tensor_k H_i -> A.                (1)

Its image I is the direct sum of the I_i, satisfies I^2=0, and has
projective dimension at most two on both sides.

Define a nonnegative integer matrix by

    T_ij=dim_k(H_i tensor_A L_j).                       (2)

Then

    gl.dim(A/I)<infinity iff T is nilpotent.            (3)

In this rank-two setting rank_Q T<=2, so (3) is equivalent to
each of the following finite tests:

    T^3=0;

    T_ii=0 for all i, and T_ij T_ji=0 for all i!=j.     (4)

Writing C=C(A) in the row-right-projective convention gives

    det C(A/I)=det C(A) det(1-T).                       (5)

Thus every finite-global-dimension quotient in (3) preserves the
Cartan determinant.

Finiteness here concerns isomorphism classes of minimal modules,
not their embeddings in M, and not the full projective family of
cyclic Loewy-two ideals from Claim 59. Nilpotence of T is not proved
by the negative-determinant hypotheses.

## 1. Minimal modules are mutually Hom-orthogonal

The proof of Claim 63 only used that H has no proper nonzero
submodule of projective dimension at most two. Thus it applies
to every inclusion-minimal H in the present statement.

Each H is nonprojective, has End(H)=k, is generated at a, and every
nonzero map from H into a projective is injective. Its proper nonzero
submodules have pd3 and its proper nonzero quotients have pd4.

If H and K are two such modules and f:H->K is nonzero, view K as
a submodule of P_d. The kernel of f has pd<=2, hence is zero.
Its image has pd<=2 and is a nonzero submodule of K, so minimality
makes it all of K. Therefore f is an isomorphism. In particular
nonisomorphic minimal modules have no nonzero maps between them.

## 2. Mixed sums and simultaneous evaluation

Let S be a finite direct sum of pairwise nonisomorphic minimal
modules. Every submodule N of an object in add(S) with pd N<=2
again belongs to add(S).

The induction from Claim 63 works with different summands. Project N
onto one summand H_i. The kernel has pd<=2 because the image is a
submodule of a projective, of pd<=3. If the kernel is zero,
minimality of H_i identifies N with either zero or H_i. Otherwise
induction supplies some H_j in the kernel. Its embedding in the
ambient sum is a tuple of scalars in the H_j coordinates and zero
in all other coordinates. It splits, and one continues in the
complement.

Apply this result to the kernel of (1) for any finite family.
Its source has pd<=2 and its image is a right ideal, of pd<=3;
hence the kernel has pd<=2 and lies in add(S).
But applying Hom(H_i,-) to evaluation sends a tuple of scalars
precisely to the corresponding linear combination in L_i. It has
no kernel. Consequently (1) is injective.

Each summand is nonzero, since H_i embeds in A. An arbitrarily
large family of pairwise nonisomorphic minimal modules would give
arbitrarily large direct sums of nonzero vector spaces inside A.
Thus the family of isomorphism classes is finite.

The image I is intrinsic to this family and independent of the
chosen representatives. For any i,j, a composition H_j->A->H_i
is zero: it vanishes by Hom-orthogonality if i!=j, and by
nonprojectivity and End(H_i)=k if i=j. Hence all products I_i I_j
are zero, including diagonal products. This proves I^2=0.
As before all maps H_i->A have radical image. Each L_i is a second
syzygy of pd<=2 on the left, proving both bounds for I.

## 3. The endomorphism ring and its added simples

Put S=direct_sum_i H_i and Gamma=End_A(A direct_sum S).
Let f denote the A-summand and e_i the H_i-summand. Then

    e Gamma e=k^s,       e=sum_i e_i,

and (1) makes multiplication

    Gamma e tensor_(k^s) e Gamma -> Gamma e Gamma

an isomorphism. This ideal is projective on both sides, and its
quotient is A/I. The proof in Claim 62 applies with k^s instead
of k, yielding

    gl.dim Gamma<infinity iff gl.dim(A/I)<infinity.     (6)

For every i,j, dimension shifting through a dual projective
presentation of H_j gives

    Tor_n^A(H_i,L_j)=0       for n>0,

because pd H_i<=2 and L_j is a second syzygy.

Let S_i denote the added simple Gamma-module at e_i, and put
N_i=H_i tensor_A f Gamma. Induction gives pd_Gamma N_i<=2 and

    Ext_Gamma^n(N_i,S_j)=0       for all n>=0.

The zero opposite pairings give exact sequences

    0 -> direct_sum_j S_j^(T_ij)
      -> N_i -> rad(e_i Gamma) -> 0.

Therefore the matrices of self-Ext between the added simples are

    (dim Ext_Gamma^(2n)(S_i,S_j))_(i,j)=T^n,
    Ext_Gamma^(2n+1)(S_i,S_j)=0.                       (7)

If T is not nilpotent, (7) rules out finite global dimension.

If T is nilpotent, its directed support graph has no cycles, since
its entries are nonnegative. Starting at sinks in that finite graph,
the displayed exact sequences show inductively that every S_i has
finite projective dimension. Indeed, the kernel for N_i is a sum
of already resolved S_j, while N_i has pd<=2.

Now induce finite projective A-resolutions along f Gamma. As in
Claim 62, all higher homology is supported on the added simples
and hence perfect. Ordinary induced modules are therefore perfect.
The kernel and cokernel of

    Xf tensor_A f Gamma -> X

are also supported on the added simples. Applying this to every
simple Gamma-module proves finite global dimension of Gamma.
This proves (3).

## 4. Why only loops and two-way pairs matter in rank two

Let V be the s-by-2 matrix whose rows are the right dimension
vectors of the H_i, and W the 2-by-s matrix whose columns are
the left dimension vectors of the L_j. The Tor vanishing above gives

    T=V C^(-1) W.                                      (8)

Thus rank_Q T<=2. Also C(A/I)=C-WV, and the determinant lemma
gives (5).

A nilpotent matrix of rank at most two has nilpotence index at
most three. Conversely T^3=0 implies nilpotence.

For the second criterion in (4), its conditions are exactly

    tr T=0,       tr(T^2)=0,

because T has nonnegative entries. There are at most two nonzero
eigenvalues, counted with multiplicity. Their sum and the sum of
their squares being zero forces both to vanish. Equivalently,
det(1-zT) has degree at most two and both its nonconstant
coefficients vanish. Hence T is nilpotent. This argument takes
place over Q with the integer dimension matrix and does not impose
a characteristic condition on k.

## 5. Projective-dimension-one rows vanish

If pd H_i<=1, its entire row of T is zero. To see this, dualize
a projective presentation of H_j:

    0 -> L_j -> P_0^* -> P_1^* -> Tr(H_j) -> 0.

Since Tor_2^A(H_i,Tr(H_j))=0, tensoring embeds
H_i tensor_A L_j in H_i tensor_A P_0^*=Hom_A(P_0,H_i).
The map factors through the tensor-evaluation map into
Hom_A(H_j,H_i). That map is zero: its values factor through
projectives, and the preceding Hom-orthogonality and brick argument
apply. Thus T_ij=0 for all j.

Consequently any cycle obstructing (3) consists entirely of
minimal modules of projective dimension two.

## Boundary of the result

The finitely many classes have been characterized, not enumerated
for an unspecified algebra. The theorem does not supply an effective
presentation-independent list of them.

Nor does it prove either condition in (4). The residual singularity
of this canonical quotient is detected exactly by a positive diagonal
entry or a reciprocal pair of positive entries. Including all minimal
modules can introduce such a reciprocal pair even when each individual
diagonal tensor vanishes; one must not infer nilpotence from the
individual trace quotients alone.

The single-brick dimension-six bound in Claim 62 is not automatically
a bound for this multi-brick quotient when T is nonzero. No claim of
induction within global dimension four is made here.

## Canonical implications

- Strengthen Claim 63 from one minimum-dimension choice to the finite
  family of all inclusion-minimal pd<=2 submodules of rad P_d.
- The simultaneous trace is canonical and square-zero, and its exact
  finite-global-dimension test is the rank-at-most-two matrix (2).
- The remaining tensor obstruction consists of self-pairings and
  reciprocal pairs among pd2 minimal modules. Neither is excluded yet.
- The Cartan determinant conjecture remains open.
