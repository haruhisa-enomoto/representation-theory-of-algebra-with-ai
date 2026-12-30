# All adjacent partial generators have two infinite sides

Date: 2026-10-09T21:19:00+09:00
Agent: /root/cotilting_construction; /root (lattice discriminator and certificates)
Status: proved/agent for the construction and Hom dimensions; verified-computationally for 256 specified integer-matrix obstructions

These constructing arguments have not been independently audited or
owner-checked. The Gorenstein-symmetry counterexample goal remains open.

The original three-simple algebra of dimension 1682 is the smallest member
with a nonzero projective source summand. The Cartan-lattice obstruction
below excludes it and every other choice of projective summands before
materializing any endomorphism multiplication table. The initial lattice
discriminator was found by /root; the family construction, dimension
formulas, and 256-case arithmetic are by /root/cotilting_construction.

## Specified ordinary algebra

Use the *unreduced* source in Sections 1--5 of
threads/auslander-reiten-counterexample/notes/
2026-10-09-160349-arc-below-ten-thousand.md. It supplies, over Q,

    dim E=200, p=ff, dim Ep=32,
    Lambda=[[E,0],[F,E]], dim F=10896, dim Lambda=11296,
    X=S_p,
    Z=(X,N,u), N=(FX direct_sum Ep)/im(v,-j),
    j:X->Ep the socle embedding, v:X->FX with branch projection (1,-1).

F is projective on both E-sides, the arrow bimodule V in
0->V->F->U_2 direct_sum U_4->0 is also side-projective and has no
E-bimodule projective summands. The source establishes the complete
self-Hom groups of Z: Q in degrees -1 and 0, zero in every other degree.
Z is Gorenstein-projective.

Let

    S=Lambda semidirect DLambda,
    M=S tensor_Lambda Z,
    L=Omega_S M (minimal),
    P=S e_(lower,p),
    R=End_S(P direct_sum M direct_sum L)^op.             (1)

These data specify an ordinary finite-dimensional rational algebra. S is
symmetric and M is nonprojective selforthogonal. The defining construction
uses the source's actual finite V,F and maps, not just its Euler matrix.

The upper cover summand is absent in (1). The lattice argument below
also covers choices that contain both cover summands.

## The raw Z has no projective summand

The upper component X is one-dimensional. The lower quotient is
N/uFX=Ep/X, with simple top p. Therefore top_Lambda Z has exactly one
upper-p and one lower-p simple, and no other simples.

The upper-p projective column has upper component Ep of dimension32,
so cannot be a summand of Z. A retraction Z->(0,Ep) onto the lower-p
projective would annihilate FX and thus factor through Ep/X, of dimension31;
it cannot be surjective onto Ep. These are the only possible projective
types by the top calculation. Hence Z has no projective summand.

Its stable endomorphism ring is Q, so Z is indecomposable and its
endomorphism residue field is Q. As in the existing source transfer,
End_S(M)->End_Lambda(Z) is surjective with square-zero kernel. Thus M is
indecomposable with residue field Q. L is likewise indecomposable and
projective-free. M and L are nonisomorphic: a period-one isomorphism
would contradict positive selforthogonality. The three summands in (1)
are consequently distinct indecomposables with residue Q, so R is basic
with three simple modules.

## Local dimensions of M and L

In vertex order ee,ef,fe,ff, the source supplies

    G_E=[[32,16,16,8],[16,16,8,8],[16,8,16,8],[8,8,8,8]],

    D_F=[[1024,832,832,672],
         [832,672,672,528],
         [832,672,672,528],
         [672,528,528,400]],

    dimvec FX=(48,32,32,20),
    dimvec N=(56,40,40,27).

For each i, the space Hom_Lambda(Z,D_0(Ee_i)) maps surjectively onto
Hom_E(X,Ee_i), with kernel Hom_E(Ep/X,F e_i). Surjectivity follows
because F e_i is E-injective: any prescribed map on FX extends to N.
The latter Hom dimension is

    dim pF e_i - multiplicity(Ep in F e_i).

Weak symmetry identifies that multiplicity with the p-socle multiplicity.
The p-row of G_E^(-1)D_F is (48,32,32,20). Therefore

    dimvec (nu_Lambda Z)_upper=(624,496,496,381).

The lower component is nu_E(Ep/X), with dimension vector (8,8,8,7),
since E's Nakayama permutation fixes all vertices. Since Res M=Z⊕nu Z,

    dim M=164+1997+31=2192,
    dim e_(upper,p)M=382,
    dim e_(lower,p)M=34.                               (2)

Induction preserves the top, so the minimal S-projective cover is

    P_0(M)=S e_(upper,p) direct_sum S e_(lower,p).

The two diagonal p-corners of S each have dimension16 and the two
off-diagonal p-corners each have dimension400. Thus P_0 has dimension416
at either selected vertex. From 0->L->P_0->M->0,

    dim e_(upper,p)L=34,
    dim e_(lower,p)L=382.                              (3)

Each selected S-projective has total dimension2192, hence dim L=2192.

## Exact endomorphism dimensions

First, FX is projective-free. The source's side-projective bimodule
summand criterion, applied on the opposite side, shows VX has no E-projective
summand. The source's complete Hom support and V X=I'X[-2] give
stableHom_E(X,VX)=0. Every map from X into a projective-free E-module
which factors through a projective is zero: its image in an indecomposable
projective is a socle simple, and a map from that projective to a
projective-free module kills its essential socle. Therefore Hom_E(X,VX)=0.

If an indecomposable E-projective Q split off FX, its map to the quotient
X⊕X would vanish unless Q=Ep. In the former case it would be a projective
summand of VX, impossible. In the latter case its socle X would map to
zero in X⊕X and hence embed in VX, also impossible. This proves the claim.

Let z_p be a nonzero socle element in pEp. It kills FX, by the same
projective-summand criterion. In N its action on the Ep summand has image
the nonzero class v(X). Thus z_p:N_p->N_p has rank exactly1.

Any endomorphism of Z acts on its upper X by a scalar. Subtracting that
scalar multiple of the identity leaves precisely a map Ep/X->N.
Since Hom_E(Ep/X,N) is the kernel of z_p on N_p, of dimension26,

    dim End_Lambda Z=1+26=27.                          (4)

Here is a direct evaluation argument for the induction contribution.
For a complete projective resolution of Z, use the negative tail
0->Z->P_(-1)->P_(-2)->.... Dualizing gives a projective presentation
P_(-2)^*->P_(-1)^*->Z^*->0. After tensoring with Z, the natural
evaluation map has exact kernel and cokernel sequence

    0 -> stableHom_Lambda(Omega^(-1)Z,Z)
      -> Z^* tensor_Lambda Z -> End_Lambda Z
      -> stableEnd_Lambda Z -> 0.                     (5)

For the kernel, a map P_(-1)->Z vanishing on Z factors through
Omega^(-1)Z; quotienting by maps from P_(-2) is quotienting by
projective factorizations. The cokernel has the same interpretation
because every map Z into a projective extends across Z->P_(-1), using
Gorenstein-projectivity. Both stable terms in (5) have dimension1 by
the inherited all-degree source calculation. Hence

    dim(Z^* tensor Z)=27,
    dim Hom_Lambda(Z,nu Z)=27,
    dim End_S M=54.                                   (6)

The middle equality is finite tensor-Hom duality. The last is ordinary
induction-restriction adjunction.

More generally the induced complete resolution shows

    stableHom_S(M,M[n])
      = stableHom_Lambda(Z,Z[n])
        direct_sum D stableHom_Lambda(Z,Z[-n-1]).       (7)

One can check the second summand termwise from
Hom_Lambda(P_j,nu Z)=D Hom_Lambda(Z,P_j); the homology at P_j in
Hom(Z,P) is stableHom(Z,Omega^(j+1)Z). Thus stableEnd_S M has dimension2.
Its reduction to stableEnd_Lambda Z=Q is surjective and has square-zero
kernel: representatives whose reductions factor through projectives may
first have their induced projective factorization subtracted. The
remaining representatives lie in the square-zero kernel of the ordinary
endomorphism reduction. Consequently

    stableEnd_S M=Q[epsilon]/(epsilon^2).              (8)

Finally apply Hom(-,M), Hom(M,-), and Hom(-,L) to
0->L->P_0->M->0. Symmetry gives dim Hom(P_0,M)=dim Hom(M,P_0)=416.
The only positive Ext contribution is
Ext^1(M,L)=stableEnd M, of dimension2. Therefore

    dim End L=54,
    dim Hom(L,M)=416-54=362,
    dim Hom(M,L)=416-54+2=364.                         (9)

## Cartan matrix and total dimension

With rows targets and columns sources, in order P,M,L, the Hom matrix is

    [[16,34,382],
     [34,54,362],
     [382,364,54]].                                   (10)

The sum of entries is 1682. Taking the opposite algebra transposes the
corresponding Cartan convention and does not change this dimension.
The determinant is -574664. The lattice calculation below establishes
that both regular injective dimensions are infinite.

## Smallest data for materialization

The 1682-dimensional endomorphism algebra needs the actual Hom bases and
their composition maps, not just (10). The lowest-cost source ingredients
currently identified are:

1. The E200 algebra and the 130-dimensional left module VX, followed by
   its extension FX by X⊕X and v:X->FX. These determine N of dimension163
   and the 27-dimensional End_Lambda Z.
2. The selected columns Fp and their right pEp action, together with
   FX->Fp induced by the socle map X->Ep. This provides the projective
   factorization spaces and pairings at the two cover vertices.
3. The evaluation bimodule V_0^* tensor_Lambda V_0 for
   V_0=Lambda(e_upper,p+e_lower,p)⊕Z; its dual is the square-zero
   kernel in End_S(S tensor_Lambda V_0). After that ring and its cover
   map are constructed, the additional syzygy can be formed within its
   module category using the evaluation/copresentation identification.

The stored source certificate periodic-quotient-arc.json contains actual
right E-module arrow matrices for the four simple tensor modules of V.
Passing to the required left module needs the specified source duality
or an opposite-side computation, not an assumption from matching dimensions.

No multiplication table for (1) was materialized. It is unnecessary for
the two-infinite-side exclusion below: the exact Hom dimensions already
provide the required obstruction.


## Integer-lattice obstruction and all projective subsets

For a split basic finite-dimensional algebra with Cartan matrix C, suppose
all indecomposable injectives have finite projective dimension on a chosen
side. Taking alternating sums in the Grothendieck group of their finite
projective resolutions shows that every injective composition vector lies
in the integer lattice generated by the projective composition vectors.
According to the Cartan convention, this requires the columns of C^t to
belong to the column lattice of C. On the other side the necessary
condition is the reverse inclusion. In particular, for nonsingular C the
two necessary conditions are respectively integrality of

    C^(-1) C^t,         (C^t)^(-1) C.

Failure of each condition proves that some injective on that side has
infinite projective dimension. Duality converts these conclusions to both
regular injective dimensions being infinite. No determinant-conjecture
assumption, bounded resolution heuristic, or algebraically closed field
hypothesis is used.

For (10), the entry at row 0, column 1 of C^(-1)C^t is
-2080/71833; the same entry of (C^t)^(-1)C is 2063/71833.
Both conditions fail. This discriminator was first computed by /root.

The same calculation applies to every sum P_I of a subset I of the eight
indecomposable S-projectives. Use the order upper ee,ef,fe,ff, followed by
lower ee,ef,fe,ff. The S-Cartan matrix and module vectors are

    C_S = [[2G_E,D_F],[D_F,2G_E]],
    m = dimvec M = (624,496,496,382,64,48,48,34),
    l = dimvec L = (64,48,48,34,624,496,496,382).

Thus, with rows targets and columns sources, the exact Hom matrix for
G_I=P_I direct_sum M direct_sum L is

    C_I = [[C_S[I,I], m[I], l[I]],
           [m[I]^t,       54, 362],
           [l[I]^t,      364,  54]].

All summands are pairwise nonisomorphic indecomposables with rational
residue field. Consequently these are Cartan matrices up to the harmless
opposite convention, and every listed dimension is an ordinary vector-space
dimension, not a stable Hom dimension.

The durable certificate stores one integer separating functional for each
side and each of the 256 matrices. For a nonsingular C, the functional
annihilates all projective columns modulo a positive integer but does not
annihilate a specified injective column. For the full-subset singular case,
an integer functional vanishes on every projective column and takes the
value 16 on a specified injective column. Verification needs only integer
dot products, without rational inversion or Hermite normal forms.

From repository root, generate and verify with

```bash
uv run python experiments/gorenstein-symmetry-counterexample/verify_adjacent_partial_cartans.py --generate data/gorenstein-symmetry-counterexample/adjacent-partial-cartans.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_adjacent_partial_cartans.py --verify data/gorenstein-symmetry-counterexample/adjacent-partial-cartans.json
```

The generator uses SymPy for integer/rational matrix calculations. The
verifier uses Python integer arithmetic. Neither computes algebra or module
operations. The exact Hom dimensions are inputs from the argument above;
the certificate does not independently verify that argument.

The finite computation yields:

- Every mask 0 through 254 has nonsingular C_I and fails both integrality
  conditions.
- Mask 255 (all eight projectives) has singular C_I and fails both integer
  column-lattice conditions.
- No subset passes even one of the two necessary conditions.

Therefore End_S(P_I direct_sum M direct_sum Omega_S M) and its opposite
have both regular injective dimensions infinite for all 256 subsets I.
Repeated projective summands add no new cases, because basic reduction is
Morita equivalent. This includes P_I=0, whose endomorphism algebra has
dimension 834, and either single cover projective, whose endomorphism
algebra has dimension 1682.

The construction and exact Cartan input are proved/agent; the integer-matrix
scope is verified-computationally for these 256 matrices over Z. The
conclusion remains unaudited and not owner-checked, in accordance with the
current owner direction.


## Canonical implications

Close every projective-subset modification of this adjacent pair. The
family with M and Omega^d M for d>=2 is not covered: its cross-Hom
dimensions agree, so its Cartan matrices are symmetric and this
lattice obstruction disappears. No claim of finite regular injective
dimension is made for those nonadjacent families.
