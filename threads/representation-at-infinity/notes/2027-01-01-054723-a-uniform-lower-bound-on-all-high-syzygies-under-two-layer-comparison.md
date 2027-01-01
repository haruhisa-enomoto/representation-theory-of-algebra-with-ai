# A uniform lower bound on all high syzygies under two-layer comparison

Date: 2027-01-01T05:47:23+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Use finite-dimensional k-algebras and ordinary singularity
categories T_A,T_B of finite **right** modules. Suppose A
has Ω-extension dimension at most one. Thus on one side all
sufficiently high syzygies are summands of extensions of
two members of add T for a fixed finite module T.

**Theorem.** Let F:T_A→T_B be an ordinary k-linear triangle
functor with thickly generating image. Then there exist
C,N such that for all finite **left** B-modules X,

    |Ω_B^j X| ≤ C |Ω_B^{j+1} X|                     for all j≥N,        (1)

where |−| denotes k-dimension and Ω is minimal syzygy.
It also suffices that F be k-linear, commute with shift,
have thickly generating image and take consecutive arrows
of triangles to weak kernel pairs.

In particular this bounds the little left finitistic
dimension. The positive left syzygy eigenvalues are
bounded away from zero and a nonzero two-sided orbit of
left syzygy profiles has no zero term. The last assertions
follow by continuity on the closed cone of outgoing Hom
profiles as in §3 of the
[hereditary factor estimate](2027-01-01-013500-a-lower-bound-on-every-high-syzygy-from-ordinary-singularity-data.md).
For A itself, take the identity on each side, using
[left–right symmetry](2027-01-01-052646-the-eventual-extension-dimension-of-syzygies-is-left-right-symmetric.md).
The theorem concerns finite modules. It does not bound
the big finitistic dimension.

We give the changes needed in the
[two-layer comparison proof](2027-01-01-054213-ordinary-singular-functors-from-algebras-with-two-layer-syzygies.md).
The issue is to retain a finite-dimensional calculation
in its §7 while ignoring spaces of negligible size. The
modification allows arbitrarily large spaces at earlier
resolution terms.

## 1. A functor on sequences

Fix positive integers d_i and a nonprincipal ultrafilter 𝒰
on the positive integers. Write o(d_i) for a nonnegative
sequence whose quotient by d_i tends to zero along 𝒰.
For any sequence of finite-dimensional k-spaces V_i take

    R(V)= (∏_i Hom_k(k^{d_i},V_i)) / { (f_i) : rank f_i=o(d_i) }.

This is a k-space. Sequences of linear maps, defined on
a set in the ultrafilter, act by postcomposition. This
functor is additive and exact since a sequence exact in
each coordinate can be split in each coordinate. It
commutes with fixed finite sums, images and tensoring by
a fixed finite-dimensional space. If the spaces are right
modules over a fixed finite-dimensional algebra, R commutes
with tensor over that algebra by a fixed finite left module,
by taking a finite presentation.

We have R(V)=0 precisely when |V_i|=o(d_i), by testing
maps of rank min{d_i,|V_i|}. Consequently R sends a
sequence of linear maps to an isomorphism precisely when
both its kernel and cokernel dimensions are o(d_i). We
call the sum of these dimensions the defect.

Suppose (1) fails. Choose finite left B-modules X_i and
j_i→∞ with

    d_i=|Ω_B^{j_i} X_i|>0,                  |Ω_B^{j_i+1} X_i|=o(d_i).

Replace the terminal ultraproduct of §2 of the two-layer
comparison by

    H^a(M)=R( ( H_{j_i−a}(F(q M)⊗ᴸ_B X_i) )_i ).

This is a cohomological sequence. As there, fixed diagrams
and relations hold in the coordinates on a set in 𝒰,
because j_i→∞. In the weak kernel version, exactness on
each consecutive pair follows by completing the second
arrow to a triangle and factoring its preceding map through
the first arrow.

On the target, before composition with F, the sequence
is nonzero in degree zero on B/rad B since the size of
the top of Ω_B^{j_i} X_i is at least d_i/|B|. On every
fixed bounded complex it vanishes for all sufficiently
negative a. Indeed for a fixed module and h≥1 the tensor
homology in degree j_i+h is bounded by a constant times
|Ω_B^{j_i+h} X_i|=o(d_i), by the one-step syzygy upper
bound. Use finitely many shifts and triangles. Thus as
in §2 there we can shift to give H⁰(S)≠0 and H^a(M)=0
for a<0 on every right A-module M, with S=A/rad A.

## 2. Passing back from a later syzygy with negligible defect

In the stable category C of finite left A-modules fix P.
There is a t such that for each fixed m≥p≥t and each
fixed W the following holds. Given maps g_i:U_i→V_i
in add P, suppose

    C(Ω^m P,Ω^m g_i)       has defect o(d_i).

Then

    C(W,Ω^p g_i)           has defect o(d_i).                            (2)

Here all tests are made in C. We adapt the argument of §2
of the hereditary factor estimate.

Take a such that the kernels of the powers of the map
induced by Ω stabilize on the rational split Grothendieck
space spanned by the summands of P. Set D=Ω^a P. Take b
such that the kernels of the powers of Ω on End_C(D)
stabilize at b. Set t=a+b.

First the multiplicity differences between Ω^m U_i and
Ω^m V_i are o(d_i) on every indecomposable type in Ω^m P.
Indeed the test in the hypothesis is a map of projectives
over End_C(Ω^m P). Passing to their tops cannot increase
the cokernel dimension, so any excess in the target
multiplicities is o(d_i). The difference of the original
dimensions is o(d_i) too, by the kernel and cokernel
bounds. Since the finitely many projective types have
fixed positive sizes, all source excesses are o(d_i) as
well. The same multiplicity estimate then holds at a by
the first stabilization. The linear map of split groups
from stage a to m is injective on the image of the original
span, with a bounded inverse there in the finite-dimensional
coordinate norms.

Add o(d_i) summands from the fixed list to either side
of Ω^a g_i to make the two terms isomorphic. Use zero
arrows on the additions. Then add the identity on a common
complement so as to obtain an endomorphism

    z_i:D^{h_i}→D^{h_i}.

After the further m−a syzygies and the test from Ω^m P,
the added zero arrows contribute o(d_i) to the defect,
and the identities contribute zero. Put

    J=End_C(D)/ker(Ω^b).

By the second stabilization J embeds by Ω^{m−a} in the
endomorphisms of Ω^m P. Thus the matrix of z_i acting on
J^{h_i} has kernel of size o(d_i), and hence also cokernel
of size o(d_i) by squareness. For any fixed finite left
J-module L the cokernel on L^{h_i} is o(d_i) by taking a
fixed finite free module surjecting onto L. Again the
kernel has the same size. Use

    L=C(W,Ω^{p−a} D)

with action by Ω^{p−a}, which factors through J since
p−a≥b. This proves (2) by removing the added summands.
The argument includes the case D or J is zero, when the
last test is already zero.

## 3. Applying the colimit argument

Use §§3–6 of the two-layer comparison, with K(W)=H^n(Tr W).
The category of elements and the filtered complexes up to
homotopy are ordinary constructions on k-spaces. They use
no bound on the dimensions of the values of K. In (11)
of §5 there the formula for N uses only a fixed finite
list of spaces of maps, images and sums, so gives

    N=R( (N_i)_i )

for finite right Γ-modules N_i on the same coordinates.
Here P and Γ=End_C(P) are those in that proof.

In its §7 choose p at least t from §2 above and at least
the stabilization index for the kernels on Γ. Put n and
m as there. Use R on the minimal presentations of the N_i.
The result is a minimal projective presentation of N.
Indeed each term is a sum of copies of fixed projective
types with their multiplicity spaces acted on by R, by
commutation with finite sums and finite-dimensional tensor
factors. The radical conditions for minimality are preserved
by exactness and the fixed finite action of rad Γ.

Formula (15) there gives invertibility of the tensor test
on this presentation at W=Ω^m P. By §1 the corresponding
coordinate maps have defect o(d_i). They are exactly
C(Ω^m P,Ω^m g_i) for the arrows in add P corresponding to
the individual minimal presentations. Apply (2) at p and
p+1, with m=n+1≥p+1. By §1 this gives (16) there. Section 8
of that proof now yields the same contradiction, proving
(1). In particular no boundedness assumption on the ratios
|Ω_B^{j_i−a} X_i|/d_i for positive a was needed.
