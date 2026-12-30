# Orbit-cutting unitizers with finite augmentation and two infinite regular sides

Date: 2026-10-15T01:09:36+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: a family of actual Frobenius unitizers with mixed projective and
nonprojective ideals, nonstable Nakayama support, and right augmentation
projective dimension two. Both regular injective dimensions are infinite.
No counterexample is constructed.

The [Nakayama-support obstruction](2026-10-15-005457-nakayama-support-and-weakly-symmetric-unitizers.md)
and [Frobenius trace criterion](2026-10-15-003150-symmetric-unitizer-exclusion-and-the-frobenius-trace-test.md)
are used at their recorded evidence levels. The construction below passes
the support restriction and supplies one of the two finite dimensions in
the trace test. The other module has infinite projective dimension.
All conclusions have structural proofs; exploratory QPA prefixes are not
evidence for an infinite dimension.

## 1. Source, flag, and actual unitizer

Let B be a finite-dimensional local Frobenius k-algebra and let
0≠N⊊B be a right ideal. Put b=dim B and m=dim N. The right socle of B
is simple, so N is essential in B. Both N and C_B=B/N are nonzero
projective-free B-modules.

Let C be the radical-square-zero oriented three-cycle, with vertices
0,1,2 and arrows i→i+1, indices modulo three. Write T_i=e_iC and set

    S=B⊗_k C,       P_i=B⊗_k T_i,
    M_0=N⊗_k T_0,  Q=P_1^2,       M=M_0⊕Q,
    J=P_0⊕P_1^2,   E=P_0⊕P_2^2.

The displayed inclusion M⊂J is an injective envelope: M_0 contains the
simple socle of P_0, and Q is projective-injective. In particular

    P=E⊕J≅S^2,          R=End_S(P)≅M_2(S)

is Frobenius. Multiplication in every endomorphism algebra is ordinary
composition. Via M⊂P,

    X=Hom_S(P,M)⊂R

is an actual right ideal. Because P is a generator, the endomorphisms of
P annihilating X are exactly those annihilating M. Therefore the ordinary
flag algebra is precisely the unitizer

    A_full=End_([[S,0],[M,k]])((E,0)⊕(J,k,i))
          =k·1_R+Ann_left,R(X).                       (1)

Deleting one repeated old P_2 summand gives a Morita equivalent algebra A
with old source summands P_0,P_2 and the same new flag summand (J,k,i).
This preserves the augmentation module, its projective dimension, and
the finiteness of each regular injective dimension. Below a_0,a_2,f
denote the corresponding three idempotents of A, and ε its augmentation.

The dimensions are

    dim R=24b,       dim X=8b+4m,
    dim A_full=16b-4m+1,       dim A=9b-3m+1.         (2)

For example, the source-to-target Hom-dimension matrix of the three flag
summands defining A is

    [ b       b       b       ]
    [ 0       b       2b      ]
    [ b-m     b-m     1+b-m   ].                     (3)

The sum of its entries gives (2). The right projective dimension vectors
of the ordinary-composition algebra are the rows of the TRANSPOSE of (3).

The Nakayama functor sends P_i to P_(i-1), up to the Frobenius twist on
the regular B-factor. Removing Q from P leaves only types 0 and 2.
This support cuts the three-cycle Nakayama orbit. The ideal X has both a
nonzero projective part and a nonzero projective-free part. Thus the
construction meets both necessary restrictions from the support note.

## 2. An actual minimal right augmentation resolution

Use the reduced old source E'=P_0⊕P_2 and put

    C_0=J/M=C_B⊗T_0,       T=E'⊕C_0,
    H(Y)=Hom_S(T,Y).

The action on H(Y) is the actual right A-action by precomposition on
the quotient of E'⊕J by M. In particular H(P_i)=a_iA for i=0,2.
Set V=H(P_1).

The source maps P_0→P_2→P_1 supplied by the consecutive cycle arrows
have zero composite. They induce an exact sequence

    0→a_0A→a_2A→V→0.                                (4)

Here is exactness with all three components retained. For the old P_0
component, the first map identifies B with B and the last component is
zero. For the old P_2 component, the first component is zero and the
second map identifies B with B. On C_0, the first map identifies
Hom_B(C_B,B) with itself and Hom_S(C_0,P_1)=0. This proves (4) as an
actual A-module sequence.

Both nonzero source projectives in (4) are different flag summands, so
the first map is radical. The last map is the projective cover of V;
V has only its old P_2 component B. Consequently pd(V_A)=1.

The actual augmentation sequence is

    0→H(J)→fA→k_ε→0,
    H(J)=a_0A⊕V^2.

Combining it with (4) gives

    0→(a_0A)^2→a_0A⊕(a_2A)^2→fA→k_ε→0.             (5)

The first map is the two copies of (4). The middle map is induced by
the inclusion P_0→J and the maps P_2→P_1 into the two projective
summands of J. They are radical maps between distinct flag summands.
Thus (5) is minimal, its last nonzero term is nonzero, and

    pd((k_ε)_A)=pd((k_ε)_(A_full))=2.                (6)

## 3. The left augmentation has an infinite minimal resolution

For a right S-module Y put F(Y)=Hom_S(Y,E'⊕J), with the actual left
A-action by postcomposition. There is an exact sequence

    0→F(C_0)→Af→{}_εk→0.                            (7)

Take a minimal injective coresolution of C_B over B,

    0→C_B→B^(t_0)→B^(t_1)→B^(t_2)→⋯.              (8)

It is infinite, and every t_i is positive: C_B is nonprojective and B
is self-injective. Every successive cosyzygy is nonzero and
projective-free. All differentials between the injectives in (8) have
entries in rad B, since minimality makes them kill the socle of their
domain.

For any finite right B-module W there are natural identifications

    Hom_S(W⊗T_0,P_0)=Hom_B(W,B),
    Hom_S(W⊗T_0,P_2)=Hom_B(W,B),
    Hom_S(W⊗T_0,P_1)=0.                             (9)

Hence applying F to (8) tensored with T_0 is exact: on each flag
component it is either the exact functor Hom_B(-,B) or zero. Together
with (7) this gives a left projective resolution

    ⋯→(Aa_0)^(t_2)→(Aa_0)^(t_1)→(Aa_0)^(t_0)
       →Af→{}_εk→0.                                 (10)

The maps between old projectives are radical by (8), since a_0Aa_0=B.
The first map into Af is radical because its image is precisely the
scalar-zero kernel of the augmentation cover in (7).
Thus (10) is minimal and never terminates. In particular

    pd(_A k_ε)=∞.                                    (11)

This argument keeps the added Q summands: the last zero in (9) is why
they introduce no new terms into (10).

## 4. Both regular dimensions are infinite

First restrict RIGHT A-modules to the old corner a_0Aa_0=B. Every right
indecomposable A-projective restricts to a free right B-module: the
values on a_0A,a_2A,fA are respectively

    Hom_S(P_0,P_0), Hom_S(P_0,P_2), Hom_S(P_0,J),

and each is B. The right injective I_f=D(Af), however, restricts to

    I_f a_0=D(a_0Af)=D Hom_B(C_B,B).                 (12)

Its B-dimension is b-m, strictly between zero and b. It is therefore
nonprojective over the local self-injective B and has infinite pd.
Exact restriction carries finite A-projective resolutions to finite
B-projective resolutions, so (12) proves

    pd((I_f)_A)=∞,       id(_A A)=∞.                 (13)

For the other side use Nakayama duality on the retained projective P_0.
The corresponding right A-injective is

    I_0=D Hom_S(P_0,E'⊕J)
        ≅Hom_S(E'⊕J,P_2).

Restriction of maps to M is onto because P_2 is S-injective. Its kernel
is H(P_2)=a_2A, and the image has scalar A-action. Its dimension is

    dim Hom_S(M,P_2)=dim Hom_B(N,B)=m>0.

Therefore there are actual exact sequences

    0→a_2A→I_0→(k_ε)^m→0,
    0→({}_εk)^m→Aa_0→D(a_2A)→0.                    (14)

The last term in the second line is left A-injective. Equation (11)
forces it to have infinite left projective dimension. Consequently

    id(A_A)=∞.                                      (15)

Morita invariance transfers (13) and (15) to A_full. These conclusions
do not rely on bounded resolution nontermination.

## 5. The second module in the Frobenius test is nonperfect

Fix a Frobenius functional τ on R with τ(ab)=τ(bν_R(a)), and let
Y=ν_R^(-1)(X) be the ACTUAL right ideal used in the trace criterion.
Under the Morita equivalence supplied by P≅S^2, its right R-module is

    Y≅Hom_S(P,N_S(M)),

where N_S is the Nakayama functor; write N_B for its analogue over B.
In particular its restriction to
the old P_0 corner contains the direct summand

    Hom_S(P_0,N_B(N)⊗T_2)≅N_B(N).                   (16)

The remaining contribution from N_S(Q)=P_0^2 is B-projective. The
summand in (16) is nonprojective. As in Section 4, every right
A_full-projective restricts to a B-projective at this old corner.
Thus

    pd(Y_(A_full))=∞.                               (17)

The family achieves p=2 in the trace test but fails its finite-q
requirement; neither orientation supplies a GSC counterexample.

## 6. A small nonperiodic choice

Take k=Q, q=2, and

    B=k⟨x,y⟩/(x²,y²,xy+qyx),       N=(x+y)B.

Then b=4, m=2, so dim R=96, dim X=40, dim A_full=57 and dim A=31.
The three simple endomorphism division rings of A are k, so A is basic.
Its right augmentation has projective dimension two and both regular
injective dimensions are infinite by the preceding arguments.

More generally N_λ=(x+λy)B, λ≠0, has basis x+λy,xy. Left
multiplication by x+λy gives a projective cover B→N_λ whose kernel is
N_(λ/q). Thus Ω_B N_λ≅N_(λ/q). The parameter λ is determined by the
ratio of its x- and y-actions, so these two-dimensional modules are
pairwise nonisomorphic for distinct λ. For q of infinite order they
are not syzygy-periodic. The tensor factor T_0 carries this infinite
orbit to S. Nonperiodicity does not overcome (12) or (16).

## Canonical implications

There is now an explicit family passing the mixed-source and
Nakayama-support restrictions AND possessing a finite right augmentation
resolution of length two. Nonetheless its twisted ideal has infinite
pd and both regular dimensions are infinite. The full Frobenius
finite-gap input remains missing. Testing only the augmentation, the
Nakayama permutation, or source nonperiodicity would revisit this family
without addressing the failed finite regular side.

The structural proof is the durable evidence. No data/ file is produced.
The separate dg and corrected-counit routes are unchanged.
