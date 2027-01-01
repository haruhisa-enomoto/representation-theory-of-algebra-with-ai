# Finite tests on singular triangles for comparison of entire opposite resolutions

Date: 2027-01-01T05:23:10+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. A finite list of triangles

Let A be any finite-dimensional algebra over a field k.
Use finite right modules and write C_A for their category
modulo projectives, T_A for the ordinary singularity category
and q for the functor to T_A. Write Ω for minimal syzygy and
Σ=Tr Ω Tr for its left adjoint on C_A, using the opposite
syzygy between the two transposes. For this adjunction see
§1 of the [opposite functor proof](2026-12-24-065404-passing-a-left-triangle-functor-to-the-other-side-of-the-algebra.md).

Take a finite right module G with A,DA in C=add G, where D
is k-duality, and put Γ=End_A(G). For a finite right
Γ-module s, take a projective resolution with terms

    Hom_A(G,Y_p),              Y_p∈C,              p≥0.

Evaluate at A, viewing s as a functor on Cᵒᵖ. This is exact
since Hom_A(G,A) is projective. We obtain short exact sequences

    0 → Z_{p+1} ─j_{p+1}→ Y_p ─u_p→ Z_p → 0,             Z₀=s(A).       (1)

The differential from Y_p to Y_{p−1} is j_p u_p. Write
δ_p:q Z_p→q Z_{p+1}[1] for the connecting morphism in T_A.

**Theorem.** The following conditions on G are equivalent.

1. For each simple right Γ-module s we have δ₃=0 in T_A.
2. For every finite right Γ-module s and every p≥3 we
   have δ_p=0 in T_A.
3. There exists m≥0 such that for every right A-module U
   the module V=Σ^m U admits an exact sequence

       0 → V → G₀ → G₁ → 0,                 G₀,G₁∈C,                   (2)

   which stays exact under Hom_A(−,G). One can use any
   ordinary representative of the stable module V.

Condition 1 requires only the indicated connecting map for
one resolution of each simple, **including** simples with
s(A)≠0. Condition 2 works for any resolutions. Equivalently
in condition 1, after some syzygy the map u₃ splits
epimorphically modulo projectives. No global dimension bound
on Γ is required.

If these conditions hold then every ordinary k-linear
triangle functor F:T_A→T_B to the corresponding category of
any finite-dimensional k-algebra B satisfies the **entire
opposite resolution comparison** of the
[representation dimension three theorem](2027-01-01-050039-entire-opposite-resolutions-under-ordinary-singular-functors-from-representation-dimension-at-most-three.md),
including the assertions on arbitrary fixed modules and maps.
Explicitly, write

    H_n(M,X) = H_n(F(q M)⊗ᴸ_B X)

for bounded representatives on fixed right A-modules M and
finite left B-modules X, in homological indexing with values
on maps taken via roofs on tails. There is b≥0 and to each X
one can assign a finite left A-module W_X such that

    Tor_j^A(−,W_X)|_C ≅ H_{b+j}(−,X)|_C               for j≥1.           (3)

For each fixed M the dimensions agree for all sufficiently
large j, uniformly in X. For any fixed map one has equality
of sums of ranks in degrees j,j+1 on the two sides on a
uniform tail. If the image of F thickly generates then with
constants c,h independent of j,X one has

    |Ω_B^{j+h} X| ≤ c |Ω_A^j W_X|,     |Ω_A^j W_X| ≤ c |Ω_B^j X|        (j≥0),    (4)

using k-dimension and minimal left syzygies. In that case
**B has finite little left finitistic dimension**.

Section 5 gives an alternative finite test for generators
constructed using two layers of right syzygies, or more
generally any finite number of layers.

## 2. The three equivalent conditions

For any V let h_V=Hom_A(V,−)|_C, viewed as a left Γ-module.
Then

    pd_Γ h_V ≤ 1       ⇔       V admits (2) exact under Hom_A(−,G).     (5)

Indeed a projective resolution of length at most one has
terms h_{G_i} and its maps come from G₀→G₁ and V→G₀ by
Yoneda. Evaluation at DA and k-duality give the exact
sequence of modules. The converse follows by applying
Hom_A(−,G). Adding or removing projective summands of V
does not change (5).

Suppose condition 1 holds. In each indicated triangle q u₃
is split epic. A section and the identity of its composite
lift to one finite syzygy stage in the stable category by
the colimit formula for maps in T_A. Indeed the objects on
each side are modules in degree zero. Choose a common m
for all the simple right Γ-modules. Thus Ω^m u₃ is split
epic in C_A in every test. By the adjunction, Hom_A(V,u₃)
is surjective modulo projectives for V=Σ^m U, for every U.
It is also surjective before passage to the stable category
since u₃ is surjective and we may lift a projective
factorization.

But Tor₂^Γ(s,h_V) is the homology at Hom_A(V,Y₂) in the
resolution after applying Hom_A(V,−) to its evaluated
terms. This homology is precisely the cokernel of
Hom_A(V,u₃) by (1). It vanishes on all simples, so
pd_Γ h_V≤1 by minimality of a projective resolution. This
proves condition 3.

Conversely let (2) hold and p≥3. For any a:V→Z_p extend
j_p a to a map b:G₀→Y_{p−1}, using (2). Its composite
to Y_{p−2} factors through a map c:G₁→Y_{p−2}, killed by
the next differential to Y_{p−3}. Exactness of the given
Γ-resolution at position p−2≥1 implies that c lifts to
Y_{p−1}, since G₁∈C. Subtracting this lift composed with
G₀→G₁ from b gives a map into Z_p extending a. This map
lifts along u_p by the same exactness at position p−1.
Thus Hom_A(V,u_p) is surjective. Taking V=Σ^m U for all U
proves by adjunction that Ω^m u_p is split epic in C_A.
Hence δ_p=0. This proves condition 2, and the remaining
implication is immediate.

Condition 2 also shows that qG thickly generates T_A.
Take s=Hom_A(−,M)|_C for each right module M. Then q Z₃
is a summand of q Y₃ and the first three triangles (1)
give q M in thick(qG).

## 3. The spectral sequence and the comparison on G

Hereafter assume the equivalent conditions. We spell out
why the finite calculations of the representation dimension
three theorem apply even when the resolutions of s do not
terminate.

As there put H^i=H_{−i}, N_i=H^i|_C and use sufficiently
negative i throughout, suppressing X. These are functors
in the array sense of §2 of the
[three-step calculation](2027-01-01-023950-ordinary-singular-functors-from-algebras-of-representation-dimension-at-most-three.md).
For a fixed finite number of diagrams, equations and
exactness assertions we take a common tail uniformly in X.
By the finite multiplication table we have actual finite
left Γ-modules N_i on such a tail, with N_i(A)=0.

In T_A the sequence

    q Y₅ → q Y₄ → q Y₃                                                    (6)

is exact under every homological functor. Indeed δ₃=δ₄=0
so q j₄ is split monic and q u₄ split epic. The kernel of
the induced map out of q Y₄ is the image from q Z₅ by
the triangle at position 4, and q u₅ is split epic.
Apply this on all simple right Γ-modules s to obtain
Tor₄^Γ(s,N_i)=0 simultaneously. Consequently

    pd_Γ N_i ≤ 3.                                                        (7)

For every other fixed finite right Γ-module s one has a
spectral sequence

    T_{p,i}(s)=Tor_p^Γ(s,N_i)  ⇒  H^{i−p}(s(A)),                         (8)

from page two on, natural for fixed finite diagrams. Indeed
use the *bounded* complex

    Z₆ → Y₅ → Y₄ → ⋯ → Y₀

in degrees −6 through 0 representing s(A) by (1), with
the filtration by stupid truncations. On applying H, the
homology in columns 0 through 4 on the first page is
the indicated Tor by the original projective resolution.
The two last columns give zero. Namely q j₆ is split
monic, and q j₅ is split monic as well, so the kernel at
H^i(Y₅) is the image of H^i(Z₆). Comparison maps of fixed
projective resolutions induce the indicated Tor maps on
page two. Thus (8) has only columns 0 through 3 by (7),
with the same differentials and convergence as in the
finite global dimension calculation. In particular no
unbounded filtration is needed.

By (7)–(8), §§2–5 of the representation dimension three
theorem apply verbatim. Their hypotheses used there are
A,DA∈C, N_i(A)=0, (7) and naturality of (8) on finitely
many tests with s(A)=0. Recall the resulting objects,
to be used below. Write

    h_{E_{i,3}} → h_{E_{i,2}} → h_{E_{i,1}} → h_{E_{i,0}}

for the minimal projective resolution terms of N_i and
f_i:E_{i,0}→E_{i,1}, g_i:E_{i,2}→E_{i,3} for the outer
arrows in modules. Write X_i=coker f_i, take a projective
cover P_i→E_{i,1}, and put D_i=ker(E_{i,0}⊕P_i→E_{i,1}).
Then

* g_i is epic with kernel X_i and 0→X_i→E_{i,2}→E_{i,3}→0
  remains exact under Hom_A(−,G). The middle arrow of
  the resolution is induced by E_{i,1}→X_i→E_{i,2}.
* The projection D_i→P_i is a left approximation by
  projectives, and Σ D_i≅X_i in C_A.
* There are K_i∈C with Ext¹_A(K_i,G)=0 such that in C_A
  the arrow (g_{i+1},0) from E_{i+1,2}⊕K_i to E_{i+1,3}
  is isomorphic to the arrow with components f_i,0 from
  E_{i,0} to E_{i,1}⊕K_{i−1}.
* The modules V_i=D_i⊕Ω K_{i−1} satisfy

      Σ V_i ≅ V_{i−1}   in C_A,       Hom_{C_A}(V_i,−)|_C ≅ N_i.          (9)

These conclusions use a common tail. The proof of (3)
and (4) now follows from §6 of the same theorem with
W_X=Tr V_{−b−1}, taking a minimal transpose. For (4) it
uses only thick generation by q G as shown in §2 here,
the size estimates from (9) and the minimal resolutions,
and thick generation by the image of F.

## 4. Fixed probes and the finitistic dimension

We do not know (2) for arbitrary modules M. Instead take

    s=Hom_A(−,M)|_C

in (8) for a fixed M. Calculate T_{p,i}(s) using the
resolution of N_i. We get the complex

    Hom_A(E_{i,3},M) → Hom_A(E_{i,2},M)
        → Hom_A(E_{i,1},M) → Hom_A(E_{i,0},M).

It is exact at the first two terms since g_i is surjective
and E_{i,1} surjects onto its kernel. At the remaining
terms we obtain

    T_{0,i}(s) = coker Hom_A(f_i,M),
    T_{1,i}(s) ≅ ker Ext¹_A(g_i,M).

For the second formula the cycles are Hom_A(X_i,M) and
the boundaries the image of Hom_A(E_{i,2},M), so the
formula follows by the Ext sequence of g_i. These columns
survive. Thus

    |H^i(M)| = |coker Hom_A(f_i,M)| + |ker Ext¹_A(g_{i+1},M)|.          (10)

The stable arrow isomorphism in §3 expresses the last
summand as

    |ker Ext¹_A(f_i,M)| + |Ext¹_A(K_{i−1},M)|.

Apply Hom_A(−,M) to the kernel sequence defining D_i.
Quotienting Hom_A(D_i,M) by maps through projectives
amounts to dividing by the image from P_i, by the
approximation property in §3. Thus

    |Hom_{C_A}(D_i,M)| = |coker Hom_A(f_i,M)| + |ker Ext¹_A(f_i,M)|.

Also Ext¹_A(K_{i−1},M)≅Hom_{C_A}(Ω K_{i−1},M) since
Ext¹_A(K_{i−1},A)=0. Substitution in (10) gives

    |H^i(M)| = |Hom_{C_A}(V_i,M)|.

By (9) and the stable transpose formula for Tor₁ this is
the required dimension assertion. Applying it also to the
kernel of a fixed map augmented by a projective cover proves
the paired ranks assertion by the long exact sequences,
as in §6 of the representation dimension three theorem.

For the finitistic dimension let (−)^*=Hom_A(−,A). We
have Σ Ω K_i≅K_i stably by the same Ext vanishing. Hence

    V_{i−1} ≅ X_i ⊕ K_{i−1}     in C_A.

By §3 the dual X_i^* is the cokernel of an injection
E_{i,3}^*→E_{i,2}^*. Also K_{i−1}^*∈add G^*. As Ω² Tr U
is stably U^* by the transpose presentation, Ω² W_X
is stably a cokernel of an injection between objects of
add G^*. By the finite-pd bound in §5 of the three-step
calculation the finite projective dimensions of the W_X
are uniformly bounded. If X has finite projective dimension,
(4) forces W_X to have finite projective dimension and
pd_B X≤pd_A W_X+h, with projective dimension taken as
zero on the zero module. This proves the assertion.

## 5. A test using generation by extensions

Suppose for b₀≥0 and d≥1 that each Ω^{b₀} M is a summand
of a module with a filtration of length d by objects of
add T, for a fixed finite right A-module T. For instance
at d=2 this is the two-layer summand condition. At b₀=0
one can always take T=A/rad A and d the Loewy length.
In addition to A and DA suppose C contains

    Σ^{b₀} Ω^j T,                      0≤j<d,                           (11)

using representatives up to projectives.

**Proposition.** Under these assumptions conditions 1–3
are equivalent to the following single type of test.
For each simple right Γ-module s the consecutive arrows

    q Y₅ → q Y₄ → q Y₃

form a weak kernel pair in T_A, meaning exactness in the
middle after Hom_{T_A}(W,−) for all W. Equivalently, in
a triangle completing the second arrow, the map into
q Y₄ immediately preceding it factors through q Y₅.
This last form asks for one factorization per simple.

Necessity was seen in (6). For sufficiency, first observe
that the same weak kernel property holds at every Y_p
for p≥4 in every resolution of a finite s. Indeed for
each W the possibly infinite left Γ-module

    N=Hom_{T_A}(W,q G)

has Tor₄^Γ(−,N)=0 on the simples. By composition series
this holds on all finite right modules, hence in all
degrees ≥4 by dimension shifting. Calculating this Tor
by the projective resolution of s gives the assertion.

Next we claim that for every such resolution any d
consecutive connecting morphisms in (1) starting with
δ_p for p≥2 compose to zero in T_A, with shifts understood.
For p≥2, Hom_A(G,u_p) is surjective by exactness of the
Γ-resolution. Apply b₀ successive horseshoes to (1) to
obtain short exact sequences

    0 → Z'_{p+1} → Y'_p ─u'_p→ Z'_p → 0,                                (12)

representing the corresponding syzygies up to projectives.
One can use the same projective resolutions of the Z_p
in adjacent horseshoes. In T_A their connecting maps
are those of (1) shifted by −b₀, up to sign, by the
morphism of short exact sequences from the split row of
projectives at each step. By (11) and adjunction we have
surjectivity of Hom_A(Ω^j T,u'_p) modulo projectives
for 0≤j<d. Surjectivity holds in modules as well since
u'_p is epic.

Here are details of the extension argument. Let ε_p be
the class of (12). For L∈add T and 0≤j<d the connecting
map

    Ext^j_A(L,Z'_p) → Ext^{j+1}_A(L,Z'_{p+1})

is zero since each class from Ω^j L lifts through u'_p.
For a module R filtered in r≤d layers, the composite of
r such connecting maps beginning at Hom_A(R,Z'_p) is
zero. Indeed after the first r−1 maps the class restricts
to zero on the submodule comprising the first r−1 layers,
by induction. Thus it comes from Ext^{r−1} out of the
last quotient, and the last map kills it. The same holds
for summands, and projective summands can be included
because the first map kills their Hom. Apply this with
r=d to the identity on Z'_p, a sum of Ω^{b₀} Z_p and
projectives. The resulting Yoneda product vanishes, so
the corresponding composite in T_A is zero. This proves
the claim.

For p≥5, the inclusion q j_p:q Z_p→q Y_{p−1} is killed
by the outgoing differential and hence factors through
the incoming differential q j_p q u_p by the weak kernel
property. By the triangle at p−1 we get

    1_{q Z_p}=q u_p a_p + δ_{p−1}[−1] b_p

for suitable maps a_p,b_p. As δ_p q u_p=0 this shows

    δ_p=δ_p δ_{p−1}[−1] b_p.

Iterating this identity at successively smaller indices
expresses δ_p for all sufficiently large p through a
product of d consecutive connecting maps. Thus δ_p=0
there.

Finally suppose δ_{p+1}=0 and p≥3. Then q u_{p+1}
is split epic. A map into q Z_{p+1} killed by q j_{p+1}
lifts to q Y_{p+1}, and the lift factors through q Y_{p+2}
by the weak kernel property at p+1. Hence the original
map is zero. In particular δ_p[−1]=0. Descending proves
condition 2 and the proposition.

Thus under two-layer generation the extra weak kernel
tests suffice for the entire opposite comparison. The
argument does not show that two-layer generation alone
implies those tests. The
[finite-pd bound for two layers](2027-01-01-050314-finite-projective-dimension-of-summands-of-two-layer-extensions.md)
applies without them on the side on which the two-layer
description holds.
