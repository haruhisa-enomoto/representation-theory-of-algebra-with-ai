# Ordinary singular functors from algebras of representation dimension at most three

Date: 2027-01-01T02:39:50+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. The result

Let A,B be finite-dimensional algebras over k. Use **right**
modules for the singularity categories T_A,T_B. Write q_A for
the quotient and |−| for k-dimension. Let G be a finite right
A-module with A∈add G. Put C=add G. Suppose that

* Γ=End_A(G) has finite global dimension, and
* every simple covariant functor on C vanishing at A has
  projective dimension at most three.

Here functors are additive k-linear with finite-dimensional
values. Covariant ones are left Γ-modules by evaluation at G,
contravariant ones are right Γ-modules. In particular the
hypotheses hold when Γ has global dimension at most three.
They hold for every algebra of representation dimension at
most three, by choosing the corresponding generator-cogenerator.

**Theorem.** If F:T_A→T_B is an ordinary k-linear triangle functor
with thickly generating image, the little **left** finitistic
dimension of B is finite.

There is a more precise finite-window calculation which does
not require generation. For every fixed finite list of right
A-modules V choose bounded representatives U_V over B for
F(q_A V), and write

    v_n(V,X) = |H_n(U_V ⊗ᴸ_B X)|

for a finite left B-module X, in homological indexing. For every
L≥1 there is a cutoff N₀ such that for every N≥N₀ and every X
there is a finite left A-module W satisfying

    |Tor_j^A(V,W)| = v_{N+2+j}(V,X) + v_{N+1+j}(V,X)        (1)

for all V on the list and 1≤j≤L. Moreover W admits an exact
sequence

    0 → D → E → W → 0,              D,E∈add G^*,             (2)

where (−)^*=Hom_A(−,A) on right modules. The cutoff can depend
on L. No uniform estimate on all infinite resolutions is asserted
by (1).

The key to the argument is a rank identity between the first
and third differentials of two consecutive projective resolutions
over Γ. To deduce it one compares two calculations for a
contravariant test functor, first on that functor and then on its
simple composition factors.

## 2. The finite calculations

Use the
[array construction](2027-01-01-005336-ordinary-singularity-comparison-for-tensor-constructions.md#2-homological-functors-with-values-in-arrays).
In cohomological indexing put

    H^i(M) = ( H_{N−i}(F(q_A M) ⊗ᴸ_B X) )_{N,X}.

For an object of T_B use a lift and for a map use roofs.
All arrays are taken modulo agreement for all sufficiently
large N uniformly in X. These values give a cohomological
sequence of covariant functors on Dᵇ(mod-A) since fixed perfect
complexes over B contribute zero on a common tail. This array
category is split abelian by taking kernels, cokernels and
splittings pointwise. Every fixed finite collection of diagrams,
equations and exactness conditions holds at each position for
N sufficiently large. In particular, on C we have actual
Γ-modules M_i=H^i(G) at these positions, using the finite
multiplication table. They vanish at A. All calculations below
use a fixed finite range of i and finitely many fixed tests
at a time. The index i may be any integer, including negative
integers.

Take minimal projective resolutions at each position, writing
h_Y=Hom_A(Y,−)|_C. The second hypothesis and finite length
give the shape

    0 → h_{E_{i,3}} → h_{E_{i,2}} → h_{E_{i,1}}
                                      → h_{E_{i,0}} → M_i → 0.        (3)

The objects E_{i,p} are variable in C. A contravariant functor
s on C has a fixed finite projective resolution by Hom_A(−,Y_p)|_C
by the first hypothesis. For such s we use

    T_{p,i}(s) = Tor_p^Γ(s,M_i)
                ⇒ H^{i−p}(s(A)).                                    (4)

Indeed the complex with terms Y_p in degrees −p represents
s(A) in Dᵇ(mod-A) by evaluation at A. Here s(A) carries the
right action from the endomorphisms of A. Filter this bounded
complex by the stupid truncations. The spectral sequence of
the resulting triangles begins with H^i(Y_p) and the induced
differential, so its second page is the displayed Tor, and
the differential on page r goes from (p,i) to (p−r,i−r+1).
It abuts to a finite filtration on the indicated H. This
construction uses only long exact sequences and the exact
couple of the filtration. It can first be made in arrays and
then taken pointwise in every fixed finite range. In particular
the cutoff does not depend on the variable resolutions (3).
From page two on we have only the columns p=0,1,2,3.

## 3. Comparing ranks

For any fixed s with s(A)=0, write t_{p,i}=|T_{p,i}(s)|.
The abutment in (4) vanishes. The only possible arrows
are from columns 2 to 0 and 3 to 1 on page two, and from
3 to 0 on page three. Thus for nonnegative integers k_i
(the ranks on page three with target (0,i)),

    t_{0,i−1} = t_{2,i} + k_{i−1},
    t_{3,i+1} = t_{1,i} + k_{i−1}.                                   (5)

In fact the arrow out of column 2 on page two is injective
and the one into column 1 is surjective. The remaining terms
in columns 3 and 0 pair by isomorphisms.

Compute (4) on its second page using (3). Write

    e_{p,i}=|s(E_{i,p})|,       r_{p,i}=rank(s(E_{i,p})→s(E_{i,p−1})),

with r_{0,i}=r_{4,i}=0. Then t_{p,i}=e_{p,i}−r_{p,i}−r_{p+1,i}.
For a simple s the ranks are zero by minimality. The simple
functors with s(A)=0 are indexed by indecomposable
nonprojectives Y in C. For such a simple the number e_{p,i}
is the multiplicity of Y times the dimension of its
endomorphism division algebra. Its k_i is also a multiple of
that dimension by (5). Take K_i in C without projective
summands whose multiplicities are those quotients of k_i.
Write (−)' for deletion of projective summands. The identities
for these finitely many simples say

    E_{i−1,0}' ≅ E_{i,2}' ⊕ K_{i−1},
    E_{i+1,3}' ≅ E_{i,1}' ⊕ K_{i−1}.                                   (6)

For any of our fixed s with s(A)=0, applying s gives

    e_{0,i−1}−e_{2,i}=e_{3,i+1}−e_{1,i}=|s(K_{i−1})|.

Subtract this equality from t_{0,i−1}−t_{2,i}=t_{3,i+1}−t_{1,i}
in (5). The two terms r_{2,i} cancel. This gives the rank
identity

    r_{3,i} + r_{3,i+1} = r_{1,i−1} + r_{1,i}.                        (7)

The two consecutive indices will stay paired in (1).

## 4. Reading off Betti numbers

Evaluate (3) at A. Since M_i(A)=0 this gives an exact sequence
of finite left A-modules. Split it into the short exact sequences

    0 → E_{i,3}^* → E_{i,2}^* → Z_i → 0,
    0 → Z_i → E_{i,1}^* → E_{i,0}^* → 0.                              (8)

Fix V on the list and use the tests

    s_j(Y)=Tor_j^A(V,Y^*),                  0≤j≤L.

Use e_{p,i}^j,r_{p,i}^j from §3 for s_j. For j≥1 we have
s_j(A)=0. In that range set B_i^j=|s_j(K_i)|. Put

    a_i^j=e_{0,i}^j−r_{1,i}^j,           b_i^j=e_{1,i}^j−r_{1,i}^j,
    c_i^j=e_{2,i}^j−r_{3,i}^j,           d_i^j=e_{3,i}^j−r_{3,i}^j

also for j=0. Write β_j(Z)=|Tor_j^A(V,Z)|. By (8),

    β_j(Z_i) = c_i^j + d_i^{j−1} = b_i^j + a_i^{j+1},                (9)

using d_i^{−1}=0 and each equality in the available range.
At j=0 the complex with terms V⊗_A E_{i,p}^* has zero homology
at p=0,1 by right exactness of tensor. Its homology at p=2
has dimension c_i^0−b_i^0=a_i^1 by (9), and at p=3 it has
dimension d_i^0. These are exactly the two remaining columns
of (4) for s₀. They survive, giving

    |H^{i−3}(V)| = d_i^0 + a_{i−1}^1.                                 (10)

For any family x_i write [x]_i=x_i+x_{i+1}. Equations (6)
and (7) give for j≥1

    [c^j]_i + [B^j]_{i−1} = [a^j]_{i−1},
    [d^j]_i = [b^j]_{i−1} + [B^j]_{i−2}.                              (11)

Hence, setting W_i=Z_i⊕K_{i−1}^*, we get

    [β₁(W)]_i = [d⁰]_i + [a¹]_{i−1}
              = |H^{i−3}(V)| + |H^{i−2}(V)|,

    [β_{j+1}(W)]_{i+1}
              = [d^j]_{i+1} + [a^{j+1}]_i
              = [b^j]_i + [B^j]_{i−1} + [a^{j+1}]_i
              = [β_j(W)]_i                     (1≤j<L).

Here we used (9) twice, then (10) in the base case. Iterating
proves (1) with W=W₀⊕W₁. It has (2) by the first sequence
in (8), adding a split summand. For example all indices needed
for the calculation lie within −L−4≤i≤4, apart from the
finite enlargements for the spectral sequences in §2.
The same W works for every fixed test on the list.

## 5. The finite-pd bound

We include the needed form of the Igusa–Todorov argument.
For a fixed finite left module U, the finite projective
dimensions of cokernels of injections f:D→E between objects
of add U are bounded.

Indeed syzygy Ω acts on the split group of the stable
category, free abelian on the nonprojective indecomposables.
On the subgroup generated by the summands of U the kernels
of its powers stabilize by finite generation. Fix t after
stabilization. If the cokernel of f has finite pd, the map
Ωⁿ f is a stable isomorphism for n sufficiently large. This
follows by the horseshoe construction, since the syzygies of
the cokernel then vanish. Thus ΩᵗD and ΩᵗE are stably
isomorphic by the choice of t. Delete projectives and identify
them. Now Ωᵗ f is represented by an endomorphism of a summand
of a finite sum of ΩᵗU. Split that endomorphism into its
invertible and nilpotent parts by Fitting's lemma. The
nilpotent part must be supported on a finite-pd summand,
since some power of the syzygy functor sends this endomorphism
to a stable isomorphism. Let u be the largest finite pd of
the indecomposable summands of ΩᵗU, using zero for the empty
set. It follows that Ω^{t+u} f is a stable isomorphism.
The long exact sequence of Ext into any finite module now
gives pd coker f≤t+u+1.

Apply this bound to U=G^*, and let m≥1 exceed it. If little
left finitistic dimension for B were infinite we could take
finite left modules X of finite pd tending to infinity. For
V=S=A/rad A use the largest n with v_n(S,X)≠0. This exists
for all sufficiently high pd and tends to infinity. Indeed
U_S is bounded and q_B U_S thickly generates. Thus
|Tor_p^B(B/rad B,X)| is bounded by a fixed multiple of a
fixed finite sum of translates of v_p(S,X) uniformly for
large p, by triangles, summands, and shifts in arrays.
Take p=pd X and use minimality.

Use (1) with L=m+1 and N=n−m−1. This gives β_m(W)≠0 and
β_{m+1}(W)=0, whence pd W=m by minimality with V=S.
This contradicts the bound for (2) and proves the theorem.

## 6. Ranks of maps in a finite window

There is also a version matching arrow ranks. Fix finitely
many maps f:V→V' of finite right A-modules. Let ρ_n(f,X)
denote the rank on H_n after the same functors and tensor
as in §1, using roofs, at sufficiently large n. After
increasing the cutoff there is one finite left module W'
with

    rank Tor_j^A(f,W') = ρ_{N+1+j}(f,X) + 2ρ_{N+2+j}(f,X)
                                       + ρ_{N+3+j}(f,X)

for 1≤j≤L and every listed map. In fact choose P projective
mapping onto V' and let R be the kernel of V⊕P→V'.
Include R,V,V' for all listed maps in (1) with length L+1.
For j≥1 the sum of the ranks in degrees j and j+1 on W
is

    |Tor_{j+1}^A(V',W)| + |Tor_j^A(V,W)| − |Tor_j^A(R,W)|

by exactness. The analogous formula holds for the ρ and v
at large indices since the projective summand contributes
zero. Equation (1) now gives the claim for W'=W⊕ΩW by
dimension shifting.
