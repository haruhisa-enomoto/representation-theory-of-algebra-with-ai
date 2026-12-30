# The interleaved two-Serre word has two infinite regular dimensions

Date: 2026-10-10T01:29:31+09:00
Agent: /root and /root/cotilting_construction
Status: proved/agent; not independently audited or owner-checked.
Constructing provenance: /root supplied the comparison-equivalence
argument and the direct surviving stage seeds; /root/cotilting_construction
assembled them here and independently identified the same reverse seed.
The exact ordinary transfer and count are input from
/root/regular_ext_construction, not independently audited here.

This is the bounded continuation after the78848-dimensional word was
excluded. It uses two Serre stages and the new ordinary lift theorem;
it is not an application of the earlier two-projector/one-Serre theorem.

Use the existing rational source and write

    B1=thick(F,G,N_E),       P1={}^perp B1,
    B2=thick(F,N_E,Q),       P2={}^perp B2,
    Π_i=j_i r_i,            Q=L_(N_F)N_G.

Both ordered triples are exceptional. The established mutation of the
admissible phantom embeddings is the equivalence

    V2:P1→P2,       j2V2=R_Qj1.

Its actual mutation triangle is

    j2V2 → j1 → Q tensor D RHom(j1(-),Q).                    (1)

Consider the target word and its return on P1:

    V=Π1 S Π2 S,
    U=r1 S j2 r2 S j1.                                     (2)

## 1. Both inner returns are conservative

Put J=r2j1 and K=r1j2. Applying r2 to(1) kills its Q term because
Q∈B2=ker r2. Since r2j2=Id, this gives the actual natural isomorphism

    J=V2.                                                  (3)

In particular J and all its adjoints are equivalences. The opposite
comparison K and both its adjoints are conservative by the already
established adjacent-mutation split-rank argument. Its input triangle
after composition with V2 is a finite rank-one correction of Id_P1;
this is the adjacent comparison proved in [the changed-projector note](2026-10-10-010700-changed-projectors-and-an-ordinary-coupled-block.md),
not a new assertion about the nonadjacent comparisons.

Let l_i=j_i^L, and let S_i be the Serre functor of P_i. Intrinsic Serre
duality gives r_i S=S_i l_i. Since J^L=l1j2 and K^L=l2j1, equation(2)
becomes

    U=S1 J^L S2 K^L,
    U^R=K S2^-1 J S1^-1.                                  (4)

Every factor of either displayed functor is conservative. Thus U and
U^R are conservative. Writing V=j1f, as usual this also gives

    ker((V^R)^n)=B1 for every n≥1.                         (5)

Indeed U^R=r1f^R conservative implies f^R conservative, and
(V^R)^n=f^R(U^R)^(n-1)r1.

## 2. The precise ordinary realization and its extra seeds

Use the29-dimensional algebra Σ and admissible embedding i with
right adjoint r constructed in [the ordinary-placement note](2026-10-10-012344-ordinary-placement-and-cyclic-transfer-of-the-mutated-object.md).
The regular-ext note
[the five-lift transfer note](2026-10-10-012733-five-ordinary-lifts-and-exact-sandwich-transfer.md)
proves the actual ordinary sandwiches

    R_B R_M R_B=i R_X r,
    R_B SΣ R_B=i S r,

for the ordinary lifts needed here:

    X=F: M=gF, dim4;
    X=G: M=hG, dim7;
    X=N_E: M=hN_E, dim19;
    X=Q: M=hN_G, dim274.

Hence(2) has an actual ordinary-stage realization W=iVr. The cyclic
ordinary algebra includes all the R_B stages. The same note proves
that a target Serre stage contributes the additional forward source
seed N_F and reverse source seed S^-1N_F, transported by the suffix or
adjoint prefix of the target word. These extra seeds cannot be omitted.

There are two target Serre stages and six target mutations. Keeping
every sandwich, the ordinary dimension formula is

    dim Λ=5266·2+5324·6+(4²+7²+19²+4²+19²+274²)
         =118355,
    number of simples=32·2+36·6=280.

This specifies the ordinary algebra through the established finite
stage construction. No expanded multiplication table or new QPA
calculation was required.

## 3. A direct surviving seed on each side

N_F does not belong to B1. Its restriction under the derived Yoneda
embedding has coefficient values

    RHom(F/G/N_E,N_F)=Q[-2]^(67,13,5).                      (6)

The three-object Hom model of B1 has radical arrows only in degree2.
All coefficient actions and higher actions on(6) vanish by degree.
Thus(6) is a direct sum of nonzero augmentation modules at all three
vertices. Membership N_F∈B1 would make its representable module have
this nontrivial direct-sum decomposition, contradicting exceptionality.
In particular Π1N_F≠0.

The later target Serre stage in(2) has suffix Π1. Its extra forward
seed is therefore Π1N_F. This seed already lies in P1, and every power
of its return U is nonzero by(4). The ordinary right regular injective
dimension is infinite.

For the left side, take the first target mutation in traversal order:
the R_F stage in the rightmost Π2. It is preceded only by S, so the
ordinary backward seed list contains

    S^-1F=N_F[-2].

By(5) and N_F∉B1 this seed survives every adjoint power. Thus the
ordinary left regular injective dimension is infinite as well. There
is no need to compute or discard the additional inverse-Serre seeds.

Both regular dimensions of the displayed118355-dimensional ordinary
realization are therefore infinite. The sandwich realization remains a
positive transfer theorem, but this interleaved word supplies no finite
side. This concludes the bounded detour; no new word family or larger
resolution computation is initiated here.
