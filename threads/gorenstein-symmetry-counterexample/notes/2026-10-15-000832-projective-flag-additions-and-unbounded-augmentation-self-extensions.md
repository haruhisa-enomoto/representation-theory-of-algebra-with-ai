# Projective flag additions and unbounded augmentation self-extensions

Date: 2026-10-15T00:08:32+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: adding source-projective summands to an ordinary symmetric-source
flag. Every such addition to the degree-478 input retains infinite left
regular injective dimension. Adding its missing upper projective type
forces BOTH regular dimensions infinite. The original flag's right regular
dimension remains undecided.

## 1. Adding a source projective gives a split extension

Let S be a finite-dimensional symmetric k-algebra, M a nonzero finite
right S-module, and 0→M→J→C→0 its injective-envelope sequence. Write

    P=eS⊕J,          T=eS⊕C,
    B=[[S,0],[M,k]],  U=(eS,0)⊕(J,k,i),
    A=F(S,M,e)=End_B(U).

Multiplication is composition; ε:A→k is the scalar action on M. For a
right S-module Y put H(Y)=Hom_S(T,Y), with the actual right A-action
by precomposition through the quotient P→T.

Let Q be any finite S-projective, and form the new flag

    A_Q=F(S,M⊕Q,e).

Its envelope is J⊕Q, with the identity inclusion on Q. Relative to
P⊕Q, its endomorphisms are exactly the matrices

    [[a,           0],
     [z, ε(a) id_Q]],       a∈A, z∈Hom_S(T,Q).

Indeed scalar restriction to the whole M⊕Q forces the upper-right block
to vanish, the lower-right block to be scalar, and the lower-left block
to annihilate M. Matrix multiplication therefore gives an actual
augmented-algebra isomorphism

    A_Q ≅ A⋉Z,      Z={}_ε k⊗_k H(Q),       Z²=0,       (1)

where the left A-action on Z is scalar and its right action is that of
H(Q). The section a↦diag(a,ε(a)id_Q) is multiplicative. This extension
is split; the [original flag quotient](2026-10-14-214521-the-actual-nonsplit-quotient-and-two-flag-resolution-modules.md)
has a different kernel and is nonsplit.

For any split augmented extension B=A⋉Z, inflation along B→A and
restriction along its section A→B are exact functors with composite the
identity. Their maps on Yoneda extensions give, for inflated modules,

    Ext_A^m(L,N) ↪ Ext_B^m(L,N)                         (2)

on either side and in every degree. In particular an infinite projective
dimension over A remains infinite over B. This assertion concerns the
same inflated module, including the augmentation simple.

## 2. Bar words give a repeated self-extension obstruction

Let A be any finite-dimensional augmented k-algebra, V a finite right
A-module, and

    B=A⋉({}_ε k⊗_k V).

Use homological grading. Let E_• be the normalized two-sided bar complex
B(k,A,k), and let D_•=B(V,A,k). The normalized bar complex B(k,B,k)
decomposes by the number r of square-zero letters Z. Its r-th summand is

    E_• ⊗_k (ΣD_•)^(⊗r),                              (3)

where Σ raises homological degree by one. To see this directly, write a
bar word uniquely in the form

    a⊗...⊗a ⊗ z ⊗ a⊗...⊗a ⊗ z ⊗ ... ⊗ z⊗a⊗...⊗a,

with a∈ker ε and z∈Z. Multiplication of two adjacent A-letters and
right multiplication of a Z-letter by an A-letter give the separate
bar differentials in (3). Products a z and z z' are zero, so no
differential changes r or couples two such factors. The standard tensor
signs give exactly (3).

The Künneth formula over k now gives an isomorphism of graded vector
spaces

    Tor_*^B(k,k)
      ≅ ⊕_(r≥0) Tor_*^A(k,k)
          ⊗_k (Σ Tor_*^A(V,k))^(⊗r).                  (4)

All degrees in D_• and E_• are nonnegative, so only finitely many r
contribute in any fixed degree. No convergence or formality assumption
is involved. No multiplicative assertion about (4) is needed.

If d≥0 and t=dim_k Tor_d^A(V,k)>0, the degree-zero class of E_• and r
copies of this Tor group give

    dim_k Tor_(r(d+1))^B(k,k) ≥ t^r    for every r≥1.  (5)

Field duality identifies these dimensions with the augmentation
self-Ext dimensions, for both left and right modules. Hence the
augmentation has infinite projective and injective dimensions on both
sides. The hypothesis is a nonzero Tor group for V, not an assumed
finite resolution over A.

## 3. A source calculation detects Tor in degree one

Return to a symmetric-source flag A=F(S,M,e), assume M is nonprojective,
and suppose

    I_S(C)∈add(eS).                                    (6)

For any S-projective Q let

    T_Q=QeS,       L_Q=Q/T_Q,       C_1=Ω_S^(-1)C.

Here T_Q is the trace of retained projectives in Q, and C_1 is the
cokernel of the injective envelope of C. There is an isomorphism

    Ext_A^1(H(Q),k_ε) ≅ Hom_S(L_Q,C_1).                (7)

The Ext group in (7) is for RIGHT A-modules. Consequently its dimension
equals dim_k Tor_1^A(H(Q),{}_A k_ε).

Choose a surjection q:Q_0→T_Q with Q_0∈add(eS), view it as a map to Q,
and put K=ker q. Every map C→Q factors through I_S(C), since Q is
injective, and hence through add(eS). Its last factor to Q has image in
T_Q and lifts to Q_0. Maps eS→Q lift as well. Thus H(q) is onto and
there is an actual right A-module sequence

    0→H(K)→H(Q_0)→H(Q)→0.                            (8)

The middle term is an old A-projective and has no map to k_ε. Therefore
Ext_A^1(H(Q),k_ε)=Hom_A(H(K),k_ε).

The component of the top of H(K) at the new vertex is

    Hom_S(C,K)/P_S(C,K),                              (9)

where P_S denotes maps factoring through S-projectives. Indeed products
through the retained vertices give maps through add(eS), which equal all
projective-factor maps out of C by (6). The new diagonal radical induces
projective-factor endomorphisms of C and adds nothing to this quotient.
Thus the right-hand group after (8) is D stable Hom_S(C,K).

Symmetry of S gives stable Serre duality with Serre functor Ω_S. Since
K is stably Ω_S T_Q, it gives

    D stable Hom_S(C,K)
      ≅ stable Hom_S(K,Ω_S C)
      ≅ stable Hom_S(T_Q,C)
      ≅ Ext_S^1(L_Q,C).                               (10)

For the last equality, apply Hom_S(-,C) to
0→T_Q→Q→L_Q→0. Maps T_Q→C factoring through projectives are exactly
the restrictions of maps Q→C: projectives are injective, so the first
factor always extends across T_Q→Q.

Finally L_Q e=0 and symmetry gives Hom_S(L_Q,eS)=D(L_Q e)=0. Condition
(6) therefore implies Hom_S(L_Q,I_S(C))=0. Applying Hom_S(L_Q,-) to
0→C→I_S(C)→C_1→0 identifies the last group in (10) with Hom_S(L_Q,C_1),
proving (7).

Suppose now S is split basic, e is a sum of primitive vertices, and
Q=τS is an omitted indecomposable projective. Then T_Q⊂rad Q and
L_Q surjects onto its simple top L_τ. If L_τ occurs in soc C_1 with
multiplicity t>0, (7) yields

    dim_k Tor_1^A(H(τS),k_ε) ≥ t.                     (11)

This test uses the next two source envelopes. It does not require an
augmentation resolution of A.

## 4. From the augmentation to both regular dimensions

For any flag F=F(S,M',e), including M' with projective summands, and any
retained source projective Q_0, symmetric trace duality and restriction
to M' give

    0→H'(Q_0)→Hom_S(eS⊕I_S(M'),Q_0)
      →(k_ε)^(dim_k Hom_S(M',Q_0))→0.                 (12)

The first term is RIGHT F-projective and the middle term is RIGHT
F-injective. If M'e≠0, symmetry guarantees a retained Q_0 with positive
last multiplicity. Infinite right pd of k_ε then forces infinite pd of
that right injective, and hence id(_F F)=∞.

Dualizing (12) gives a sequence with left augmentation in the kernel,
left projective in the middle and left injective as the quotient.
Infinite left pd of k_ε forces infinite pd of that left injective,
and hence id(F_F)=∞. Thus the unbounded self-Ext supplied by (11) and
(5) forces BOTH regular dimensions infinite for the enlarged flag,
whenever (M⊕Q)e≠0.

## 5. The actual degree-478 source

Use the [specified flag over F₂(q)](2026-10-14-205856-a-realized-higher-flag-passes-the-joint-euler-tests.md),
with M=M_478=Ω_S^(-478)N and e=1-p_+-p_-. Its
[minimal source resolutions](2026-10-14-212911-minimal-source-resolutions-and-full-degree-478-flag-data.md)
give

    J_n=I_S(M_n),       j_n=(b_n,b_(n-1)),
    b_(3s),p=s+1,      b_(3s+1),p=b_(3s+2),p=0.

Consequently J_478 has 160 omitted copies of p_-S and no p_+S;
J_479 is retained; J_480 has 161 copies of p_+S. Since injective
envelopes preserve socles and S is split basic symmetric, soc M_480
contains the p_+-simple with multiplicity 161.

Take Q=p_+S. In Section 3, C=M_479, C_1=M_480, and (6) holds. Hence

    dim_k Tor_1^A(H(p_+S),k_ε) ≥ 161.

Equations (1), (4) and (5) prove, for

    A_+=F(S,M_478⊕p_+S,e),

the explicit unbounded family

    dim_k Ext_(A_+)^(2r)(k_ε,k_ε) ≥ 161^r
                     for every r≥1.                  (13)

The statement holds on either side. Since M_478 e≠0, (12) proves

    id(_(A_+) A_+)=id((A_+)_(A_+))=∞.                 (14)

More generally, if Q contains p_+S with multiplicity u≥1, additivity of
H and Tor replaces the lower bound in (13) by (161u)^r. Any additional
source-projective summands preserve this obstruction.

For an ARBITRARY projective Q, the [source-kernel theorem](2026-10-14-233958-source-kernels-exclude-the-finite-gap-flag.md)
already proves pd((k_ε)_A)=∞ for the original degree-478 flag. Applying
(2) and then (12) gives

    id(_(A_Q) A_Q)=∞                                  (15)

without any restriction on the projective types in Q. A two-sided
conclusion from this note requires the extra Tor test, as above.

## Canonical implications

Adding source-projective summands cannot repair the intended finite left
regular side of the degree-478 flag. Adding its missing upper projective
type gives both regular infinities and explicit unbounded augmentation
self-Ext. This modifies M inside the fixed symmetric S; it is distinct
from adding projective bimodules to the coefficient and rebuilding S.

The original flag remains nonsplit over its quotient G, so the split bar
formula is not applied to that quotient. Its right regular dimension is
still open. The general dg and corrected-counit routes are unaffected.
This is a structural proof, with no QPA calculation or data/ output.
