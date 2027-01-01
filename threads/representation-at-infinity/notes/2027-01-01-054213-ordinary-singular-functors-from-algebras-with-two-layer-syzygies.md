# Ordinary singular functors from algebras with two-layer syzygies

Date: 2027-01-01T05:42:13+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Statement

Let A and B be finite-dimensional algebras over a field k.
Use their ordinary singularity categories T_A and T_B of
finite **right** modules. Suppose that on one side of A
there are a finite module T and an integer b≥0 such that
every b-th syzygy is a summand of a middle term in

    0 → U → L → V → 0,                       U,V∈add T.                 (1)

This is the condition that the Ω-extension dimension is
at most one. It suffices on either side by
[left–right symmetry](2027-01-01-052646-the-eventual-extension-dimension-of-syzygies-is-left-right-symmetric.md).
In particular it suffices that the Rouquier dimension of
the bounded derived category of A be at most two, by the
[derived generation theorem](../../corner-global-dimension/notes/2027-01-01-045739-passing-from-bounded-derived-generation-to-high-syzygies-saves-one-layer.md)
of Codex /root, proved/agent.

**Theorem.** If F:T_A→T_B is an ordinary k-linear triangle
functor with thickly generating image, B has finite little
**left** finitistic dimension.

There is no enhancement, full faithfulness, Hom-finiteness
or further test on the two-layer generator in this theorem.
The direction of the conclusion is opposite to the side of
the two singularity categories. The theorem does not assert
a comparison of all infinite resolutions.

The main step is to treat a cohomological sequence with a
first nonzero degree and finite-dimensional values in
each position of a family. Its filtered presentation by
ordinary representable functors involves modules and maps
of unbounded size. Under (1), after a fixed shift the maps
in that presentation act on two-term complexes of projectives
over a single finite-dimensional algebra. The maps are
canonical up to homotopy. We recover the degree-zero homology
of those complexes in terms of just a finite diagram of the
original functor. This permits a finite-dimensional Fitting
argument on a minimal presentation even though the filtered
colimit itself can be infinite dimensional.

## 2. A terminal cohomological sequence

Write S=A/rad A and q for the functor to the singularity
category. If the conclusion fails there are finite left
B-modules X_j of finite projective dimensions t_j→∞. Fix
a nonprincipal ultrafilter on the positive integers and take

    H^i(M) = ∏_𝒰 H_{t_j−i}( F(q M) ⊗ᴸ_B X_j ),                        (2)

initially on Dᵇ(mod-A), with homological indexing inside
the product. These are ultraproducts of finite-dimensional
k-spaces viewed as k-spaces. For each fixed object take a
bounded representative over B. Roofs induce maps on the
ultraproducts since perfect complexes contribute zero
eventually for each fixed i. Bounded representatives,
triangles and long exact sequences thus give a cohomological
sequence, with H^i(M[1])=H^{i+1}(M). Equivalently take
the ultraproduct of the
[terminal sequences](2027-01-01-030116-signed-finite-resolutions-forced-by-a-terminal-homological-functor.md#2-terminal-coefficients).
Kernels, images and cokernels commute with these products
by choosing witnesses componentwise on a set in the
ultrafilter. On any fixed finite diagram the object spaces
and all maps in the formulas are given by finite-dimensional
data at the individual positions. A fixed finite list of
identities holds simultaneously on a set in the ultrafilter.

All H^i vanish on projectives. On any one module they vanish
for i sufficiently negative by boundedness over B and
pd X_j=t_j. Some H^i(S) is nonzero. Indeed the corresponding
cohomological sequence on T_B is nonzero on B/rad B by
minimality at degree t_j. If every H^i(S) were zero then
that sequence would vanish on thick(F(q S))=T_B. Here q S
generates T_A by composition series and truncations. Shift
the index i so that H⁰(S)≠0 while H^i(S)=0 for i<0. By
composition series H^i vanishes on every module for i<0.

Use (1) on **left** A-modules henceforth and write C for
their category modulo projectives, Ω for minimal syzygy
and Σ=Tr Ω Tr for its left adjoint in C. For the adjunction
and for right triangles in C as transposes of left triangles
see §1 of the [opposite functor proof](2026-12-24-065404-passing-a-left-triangle-functor-to-the-other-side-of-the-algebra.md).
For n≥0 consider the k-linear contravariant functor

    K(W)=H^n(Tr W),                K(Σ^a W)≅H^{n−a}(Tr W)              (3)

for a≥0, since q Ω=q[−1] on the right. The integer n will
be fixed using only A,b,T. Set m=n+1. We have K(Σ^m W)=0
for every W, and K(Σ^n Tr S)≠0.

## 3. A filtered presentation with vanishing transitions

Use a small skeleton of C. Consider the category of elements
of K, with objects (Y,x), x∈K(Y), and maps f:(Y,x)→(Z,z)
given by stable maps f:Y→Z with K(f)z=x. It is filtered.
Indeed sums give common targets. To equalize two parallel
arrows take a right triangle on their difference

    Y → Z ─g→ W → ΣY.

Exactness of K at K(Z) follows by transposing to a left
triangle and applying H. Thus z lifts from K(W), as needed.
The usual filtered colimit of C(−,Y) over these objects
is K. Explicitly an element is represented using the identity
on its argument, and two representatives giving the same
element become equal by filteredness applied to the two maps
from that argument with the given element.

Every object (Y,x) has a map f in this indexing category
with Ω^m f=0 in C. Indeed the counit

    ε_Y:Σ^m Ω^m Y→Y

and zero give two parallel arrows from (Σ^m Ω^m Y,0) into
(Y,x), by (3). Equalize them by f. Then Ω^m f=0 since
Ω^m ε_Y is split epic by the adjunction identity.

We will use the filtered category J with the same objects
given an extra nonnegative integer index, allowing all
indices for each object. Besides identities, retain only
arrows as above with

    Ω^m f=0,                    index strictly increasing.             (4)

To find common targets or equalizers first use the original
filtered category and then postcompose with an arrow killed
by Ω^m, increasing the index. This also shows that the
colimit is unchanged. In particular

    colim_J C(W,Ω^a Y) ≅ K(Σ^a W)                                       (5)

for every fixed a,W, using the adjunction. The extra index
ensures that a composite of two nonidentity transitions
is again a nonidentity transition.

## 4. Lifting a transition up to homotopy

For every Y in the system choose (1) with Ω^b Y a summand
of L_Y, using maps i_Y:U_Y→L_Y, p_Y:L_Y→V_Y in (1).
Write a_Y:Ω^b Y→L_Y and z_Y:L_Y→Ω^b Y for the chosen
inclusion and projection. For a nonidentity arrow f:Y→Z
of J use the stable middle map

    y_f=a_Z (Ω^b f) z_Y : L_Y→L_Z.                                      (6)

On identities use identity maps. This is compatible with
composition by the index condition in §3.

Choose r such that every element of End_C(T) killed by
some power of Ω is killed by Ω^r. This exists by finite
dimension and works for maps between arbitrary objects of
add T by matrices and summands. In particular

    Ω^r(p_Z y_f i_Y)=0

by (4). After r horseshoes of (1), the stable map Ω^r y_f
therefore restricts stably to a map of the first terms.
Indeed the inclusion of the kernel of an epimorphism is a
weak kernel modulo projectives, by lifting any projective
factorization to the middle term.

Put c=r+1. One more horseshoe makes the square strict.
Thus for the c-th horseshoe sequences

    0 → U'_Y ─i'→ L'_Y ─p'→ V'_Y → 0                                  (7)

there is a literal map of sequences having middle component
Ω^c y_f in C. This is the stable-square argument of
[§1 of the finite-pd summand proof](2027-01-01-050314-finite-projective-dimension-of-summands-of-two-layer-extensions.md#1-one-syzygy-makes-a-stable-square-strict),
which also works between two sequences. Alternatively apply
its endomorphism version to their direct sum and take the
indicated matrix component.

We need a precision concerning different choices of that
map of sequences. For any two short exact sequences as
in (7) consider the two-term complexes in C

    Ω V'_Y ─δ_Y→ U'_Y,                Ω V'_Z ─δ_Z→ U'_Z,                (8)

in homological degrees 1 and 0. The arrows are the
connecting maps defined by lifting projective covers. An
actual map (u,y,v) of (7) induces a chain map (Ω v,u).
If y is zero in C, this chain map is **null-homotopic**.

To see this, write y=αβ through a projective P. Let
Q_Y→V'_Y and Q_Z→V'_Z be the covers, with lifts
s_Y:Q_Y→L'_Y and s_Z:Q_Z→L'_Z. Lift p'_Z α through
Q_Z to a map α':P→Q_Z. Then α−s_Z α' factors through
i'_Z. The map α'β i'_Y takes values in Ω V'_Z and
defines h:U'_Y→Ω V'_Z. We have

    u=δ_Z h                 in C,

since the remaining term factors through P. Also
α'β s_Y lifts v on the covers. Its restriction to Ω V'_Y
is h δ_Y. This proves Ω v=h δ_Y in C and gives the
homotopy.

Consequently the maps of (8) for the transitions are
well defined up to homotopy and compose up to homotopy.
The same holds after any further number a of syzygies.
Indeed further horseshoes give maps of short exact
sequences with the corresponding syzygies of the middle
maps. Their connecting maps are Ω^a δ up to the common
sign (−1)^a, which can be absorbed by changing sign
in degree one. This sign also follows immediately from
the pullback description of a horseshoe as in
[§2 of the symmetry proof](2027-01-01-052646-the-eventual-extension-dimension-of-syzygies-is-left-right-symmetric.md#2-when-a-splitting-after-syzygies-suffices).
In particular for every nonidentity transition, applying
Ω^m to its chain map in (8) makes it null-homotopic, by
(4), (6) and the homotopy just proved.

## 5. The two homology functors

In C put

    P=Ω^c T ⊕ Ω^{c+1} T,                 Γ=End_C(P).

This is a finite-dimensional algebra. The terms of (8)
belong to add P in C. Apply C(P,−) to (8) to obtain
two-term complexes C_Y of finite projective **right**
Γ-modules. For a finite left Γ-module V define

    D_j(V)=colim_J H_j(C_Y ⊗_Γ V),                j=0,1,
    N=D₀(Γ).

The maps in the colimit are well defined by §4. The long
exact sequences for tensor complexes are natural also for
maps up to homotopy. Thus we have

    D₀(V)=N⊗_Γ V

by right exactness and commutation with colimits, and
for each short exact sequence V'→V→V'' an exact sequence

    0 → D₁(V') → D₁(V) → D₁(V'')
      → N⊗_Γ V' → N⊗_Γ V → N⊗_Γ V'' → 0.                               (9)

For every finite left A-module W and every a≥0 set

    R_a(W)=C(W,Ω^a P),

a finite left Γ-module. By composition and passage to
summands, tensor with R_a(W) on the complex C_Y is just
applying C(W,Ω^a −) to (8). Consequently §4 gives

    D₀(R_m(W))=D₁(R_m(W))=0                                              (10)

since every object has a nonidentity outgoing arrow.

Two other facts will be important.

**First**, N is an ultraproduct of finite right Γ-modules,
with k and Γ acting diagonally. To prove this, exactness
of C(P,−) on left triangles identifies H₀(C_Y) with the
image of C(P,U'_Y)→C(P,L'_Y). On taking the colimit it
identifies N with a submodule of

    colim_J C(P,L'_Y) ≅ K(Σ^{b+c} P).

Here projection to Ω^{b+c} Y induces the isomorphism by (5)
and (6), since every nonidentity transition kills the
complement of the summand. We claim that this submodule
is exactly the image of

    K(Σ^b T) ⊗_k C(P,Ω^c T) → K(Σ^{b+c} P),                             (11)

where for a:P→Ω^c T the indicated map uses K applied to
Σ^b of the adjoint Σ^c P→T.

Indeed the projected maps from U'_Y all have this form
up to sums, since U_Y∈add T. Conversely represent an
element of K(Σ^b T) by x:T→Ω^b Y using (5). After any
nonidentity transition f:Y→Z the map

    p_Z a_Z (Ω^b f) x : T→V_Z

is killed by some syzygy, hence by Ω^r. After c syzygies
the map into L'_Z therefore factors stably through i'_Z
by the weak kernel property. This proves the opposite
inclusion in (11). Only fixed finite spaces of maps and
values of K on fixed objects occur there. Choose bases
for the maps and for Γ. The multiplication table, action
and equivariance equations and the image in (11) can be
read in the finite-dimensional coordinates of (2). Thus
N is the claimed ultraproduct, altering coordinates off
a set in the ultrafilter if necessary.

**Second**, if for some p≥0

    D₀(R_{p+1}(W))=D₁(R_p(W))=0              for every W,              (12)

then K(Σ^{b+c+p+1} W)=0 for every W. Indeed the left
triangle from (7) gives the exact row on applying C(W,−)
to

    Ω^{p+2} V'_Y → Ω^{p+1} U'_Y → Ω^{p+1} L'_Y
         → Ω^{p+1} V'_Y → Ω^p U'_Y.

Its middle term is therefore an extension of the
degree-one homology of C_Y⊗R_p(W) by the degree-zero
homology of C_Y⊗R_{p+1}(W). These sequences are compatible
with the transitions by construction and the maps of (7).
On passage to the colimit the middle term identifies with
K(Σ^{b+c+p+1} W), again by (5)–(6), proving the assertion.

## 6. A lemma on minimal presentations of colimits

We use a purely algebraic fact for systems as in §5.
The algebra Γ is finite dimensional. Let C_Y be any
filtered system in the homotopy category of two-term
complexes of finite projective right Γ-modules, in
degrees 1 and 0. Use D₀,D₁,N as above. Let

    P₁ ─d→ P₀ → N → 0                                                   (13)

be a minimal projective presentation, allowing arbitrary
projectives.

**Lemma.** If D₁(V)=0 then d⊗_Γ V is injective. If in
addition D₀(V)=0 then it is invertible.

To prove injectivity, take w∈ker(d⊗V). Choose finite
direct summands E₁⊆P₁ and E₀⊆P₀ consisting of finitely
many projectives in direct sum decompositions, with w
supported on E₁ and d(E₁)⊆E₀. Such decompositions exist
over the Artinian algebra Γ. Let E be the resulting finite
subcomplex. The map

    H₀(E)→N=colim_J H₀(C_Y)

factors through H₀(C_Y) for some Y since H₀(E) is finitely
presented. Lift this factorization's first arrow to a chain
map E→C_Y by projectivity in degrees 0 and 1. Since D₁(V)
vanishes, after a transition to some C_Z the class of w
maps to zero in H₁(C_Z⊗V). Take any chain representative
of the transition. Lift H₀(C_Z)→N to a chain map C_Z→P,
where P here denotes the two-term complex of (13).

The composite E→P induces the original map on H₀ and
kills w on tensoring in degree 1, as there are no
boundaries in that degree. Its difference from inclusion
in degree zero lifts to a map E₀→P₁ through d. Subtract
the corresponding homotopy. The new map still kills w,
as w is a cycle. It is inclusion in degree zero, and
in degree one it is inclusion plus a map E₁→ker d.
By minimality ker d⊆P₁ rad Γ. Extend this last map by
zero on a complement to obtain an endomorphism k of P₁
with image in P₁ rad Γ. Then 1+k is invertible since
rad Γ is nilpotent. But (1+k)⊗V kills w. Thus w=0.
Surjectivity in the second assertion follows from
D₀(V)=N⊗V. This proves the lemma.

## 7. A uniform shift

Return to Γ=End_C(P) of §5. We explain the uniformity
argument before choosing n.

For arrows g:Q₁→Q₀ in add P in C there is a fixed t
such that

    Ω^j g invertible for some j      ⇒      Ω^t g invertible.          (14)

This is the Fitting argument of §3 of the finite-pd
summand proof. For completeness let s be such that on
the subgroup of the stable split Grothendieck group
spanned by the indecomposable summands of P, the kernels
of the maps induced by Ω^j stabilize at s. This exists
since that subgroup is finitely generated. Then Ω^s Q₁
and Ω^s Q₀ are stably isomorphic by Krull–Schmidt. Identify
them after deleting projectives and apply Fitting to an
ordinary endomorphism representing Ω^s g. On the nilpotent
part some syzygy of the endomorphism is a stable isomorphism,
so the object there has finite projective dimension. These
dimensions are bounded by the largest finite projective
dimension among the indecomposable summands of Ω^s P⊕A.
Adding that bound to s gives t.

The increasing kernels of the actions

    Γ → End_C(Ω^j P)

also stabilize, say at l. Fix p≥max{t,l}. Now set

    n=b+c+p+1,                  m=n+1,

in §§2–5. In particular m>p. By the lemma and (10) a
minimal presentation (13) of N satisfies

    d⊗R_m(W)   invertible for all W.                                   (15)

Since N is an ultraproduct of finite modules N_i by (11),
we can take (13) to be the ultraproduct of minimal
presentations

    P_{1,i} ─d_i→ P_{0,i} → N_i → 0.

Indeed products along the ultrafilter preserve exactness
and preserve the projectivity here. To see projectivity,
decompose the terms into copies of a fixed finite list
of finite indecomposable projectives. The ultraproducts
of the multiplicity spaces are just k-spaces and tensoring
them with the corresponding fixed projectives gives the
ultraproduct of the terms. The radicals are given by the
action of a finite basis of rad Γ, so the kernel conditions
for minimality are preserved as well. Tensor with any
fixed finite left Γ-module commutes with these products
by a finite presentation.

Each d_i corresponds under C(P,−) to an arrow g_i in
add P in C. For a fixed W the tensor d_i⊗R_m(W) is the
map C(W,Ω^m g_i). Apply (15) just at W=Ω^m P. On a set
in the ultrafilter these maps are isomorphisms. Since
the source and target of Ω^m g_i belong to add Ω^m P,
this implies that Ω^m g_i itself is invertible there.
By (14) the same holds with m replaced by p or p+1.
Passing back to the ultraproduct gives

    d⊗R_p(W) and d⊗R_{p+1}(W) invertible for every W.                    (16)

All arguments also hold with zero projective terms if
P is zero in C.

## 8. The remaining degree-one homology

By (16), D₀(R_{p+1}(W))=0. We cannot infer vanishing of
D₁(R_p(W)) merely from the minimal presentation since the
two-term complexes can have additional degree-one terms.
Here the left exactness in (9) suffices.

Let J₀ be the common kernel of the actions of Γ on Ω^m P
and Ω^p P, equal by the choice of p. As a left Γ-module
Γ/J₀ embeds into

    R_m(Ω^m P)=End_C(Ω^m P)

by the action on the identity. Thus D₁(Γ/J₀)=0 by
left exactness and (10).

For V=R_p(W), injectivity of d⊗V in (16) implies
Tor₁^Γ(N,V)=0 by extending (13) to a projective resolution.
Choose a finite free left Γ-module Q mapping onto V.
Then (9) gives a surjection D₁(Q)→D₁(V), since the map
from the tensor with the kernel to the tensor with Q
is injective. But Q→V factors through a sum of copies of
Γ/J₀ as J₀ annihilates V. Hence D₁(V)=0 as required.

This proves (12), so K(Σ^n W)=0 for all W, contradicting
(3) at W=Tr S. The theorem follows.
