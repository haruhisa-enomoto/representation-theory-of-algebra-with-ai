# Derived equivalence to a fixed symmetric algebra is undecidable

Date: 2027-01-01T09:53:27+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. The theorem

Over every field there is **one connected split basic
symmetric algebra** Σ such that membership in its
k-linear derived equivalence class is undecidable
on finite-dimensional algebras. It is already
Σ⁰₁-complete on a computable family of connected
split basic **symmetric trivial extensions**, with
a fixed number of simples and bounded Loewy length.
For each prime field the same tables work over all
extensions. Over a finite field membership for
arbitrary input tables is Σ⁰₁-complete as well.

Here derived equivalence means triangle equivalence
of bounded derived categories of finite modules.
We use Rickard's derived Morita theorem including
existence of standard equivalences, with the source
and conventions in [the ordinary reduction, §1](2027-01-01-092739-membership-in-one-derived-equivalence-class-of-finite-dimensional-algebras-is-undecidable.md).
In particular the same test works with perfect or
unbounded derived categories.

The difficulty with passing to symmetric algebras
is the return map dual to every arrow. A vertex
with many loops still detects every occurrence
of its projective in a tilting complex, including
terms that might cancel on K₀. This gives one
simple preserved **stably** on a smaller algebra.
A second restriction then recovers the Betti growth
of the module encoding the computation.

## 2. The symmetric algebras and the forward move

Let R be a finite-dimensional split basic connected
algebra. For a nonprojective indecomposable
Gorenstein-projective left R-module M with split
residue field let

    C_M = End_R(R⊕M),          B_M = T(C_M),

where T denotes the symmetric trivial extension by
the vector-space dual. Use right modules over these
two rings, so that the projective category of C_M
has the original arrows of add(R⊕M). In either
ring let e index R and f index M. In particular
e+f=1. Write S_M for the simple right module at f,
also inflated to B_M.

Adjoin to the projective category of C_M one object
t with

    End(t)=k⊕W,     W²=0,          Hom(t,X)=0,
    Hom(X,t)=S_M(X)                    (X old).

Here S_M is the contravariant simple functor on
add(R⊕M), taking M to k and the other indecomposables
to zero and killing the radical. End(t) acts by scalars
on these maps. Write D_M for the resulting basic
endomorphism algebra and put

    Σ_M=T(D_M),            r=2 dim W.

In Σ_M we denote the sum of the old idempotents by p,
so pΣ_M p=B_M, and write t also for the remaining
idempotent or its right projective. Then

    tΣ_M p=S_M,            End(t)=k⊕V⊕ks,       dim V=r.

Here V=W⊕DW, s is the functional dual to the identity
of t and the product on V is the hyperbolic pairing
times s. Both V and s kill all crossing maps and
s kills the radical. Compositions t→old→t lie in
ks. These are direct consequences of trivial extension
multiplication.

The algebras Σ_M and Σ_{ΩM} are derived equivalent.
Indeed over D_M take, in the projective category,

    R ⊕ [P→M] ⊕ t[−1],

where P→M is the projective cover over R and the
bracket is in degrees 0,1. On the old terms the
tilting calculation is [the ordinary one, §3](2027-01-01-092739-membership-in-one-derived-equivalence-class-of-finite-dimensional-algebras-is-undecidable.md).
There is now just a line from the bracket to t[−1]
in degree zero and no maps in the other direction.
This line takes the scalar action of End_R(ΩM),
since that ring is split local and the action on
the line is unital. The action of W vanishes.
There are no maps involving R and the added term.
Generation is immediate. Thus this is tilting with
endomorphism algebra D_{ΩM}.

For any tilting complex U of finite projective right
C-modules, induction to T(C) gives a tilting complex
with endomorphism algebra T(End(U)). For completeness
the complexes of endomorphisms split by adjunction as

    Hom_C^•(U,U) ⊕ Hom_C^•(U,U⊗_C DC),

where DC is the k-dual of the algebra C.
The second complex is the vector-space dual of the
first by projective duality, with the usual signs
for complexes. Equivalently pair maps between matching
projective terms by trace and sum with alternating signs.
This is a perfect pairing of complexes, and in degree
zero on cohomology it identifies the two actions by
composition with the dual bimodule actions. The second
summand squares to zero by the trivial extension
rule. Hence all nonzero shifts vanish and the claimed
endomorphism description holds. Induction preserves
generation. This proves the forward move, itself
of width one.

## 3. The loop estimate

Take r≥8. In a bounded minimal complex Z over Σ_M
let a_i be the number of t terms in degree i and set

    c_l=∑_i a_i a_{i+l}          (l≥0).

For any l≥0 consider the degree −l maps supported
only on entries between t terms and taking values
in V. They form a space of dimension r c_l. Their
differentials lie entirely in socle entries ks
between t terms, by minimality and the multiplication
in §2. The target dimension for these differentials
is c_{l−1}, using c_{−1}=c₁.

Project boundaries in degree −l onto the V entries.
Only scalar entries t→t of a degree −l−1 homotopy
can contribute, since intermediate old terms and
products of two radical t entries contribute at most
to ks. Thus the projected boundaries have dimension
at most c_{l+1}. This proves

    dim Hom(Z,Z[−l]) ≥ r c_l − c_{l−1} − c_{l+1}.                       (1)

All maps here are in the homotopy category. Suppose
Z has no negative self-maps. Summing (1) for l≥1
and using c₁≤c₀ gives the two estimates

    (r−2)∑_{l≥1} c_l ≤ c₀,         dim End(Z) ≥ (r−2)c₀.             (2)

In particular

    (∑_i (−1)^i a_i)²
       = c₀ + 2∑_{l≥1} (−1)^l c_l ≥ (1−2/(r−2)) c₀.

Thus zero t-coordinate on K₀ forces **no t terms**
in any such minimal complex.

Fix N over R once and choose the even r so that
r−2 also exceeds all endomorphism dimensions of
indecomposable projectives over B_N. Suppose Σ_N and
Σ_M are derived equivalent. Choose a standard
equivalence F from the former to the latter.
By (2) the images of the old projectives use only
old projectives. The image of t has c₀≤(r+2)/(r−2)<2.
It contains exactly one copy of t since otherwise
there would be no generation. Shift F to put this
copy in degree zero.

On K₀ the old span maps onto the old span, by the
unimodular matrix in projective bases and the block
form just obtained. For the inverse images of the
old indecomposable projectives use the last assertion
of the loop estimate. They contain no t terms either.
In particular F identifies the perfect categories
on the old summands in both directions. The bound
on r involves **only N and R**, independently of M.

## 4. The first restriction and one simple

We spell out the restriction because cutting down
an arbitrary complex of projectives termwise need
not give projectives over a corner. Put Λ=Σ_N,
Γ=Σ_M, p and p′ the old idempotents there, and
B=pΛp, B′=p′Γp′. Write U for the two-sided complex
giving F=−⊗ᴸ_Λ U. Its inverse may be taken as DU
by symmetry and one-sided perfection, using the
tensor-Hom adjunction. Then

    U p′ ∈ thick(Λp)                 as a left Λ-complex,

since p′DU is the inverse image of the old right
regular projective p′Γ, and vector-space duality
takes add(pΛ) to add(Λp). Thus multiplication gives
an isomorphism

    Λp ⊗ᴸ_B pU p′ → U p′.

It suffices to check the counit on Λp, and the
underlying left-module test detects the isomorphism
also for the bimodule morphism.

The bimodule complex U₀=pU p′ is perfect on each
side by §3 and the preceding left-module statement.
It gives an equivalence B→B′ with inverse DU₀.
Indeed the corresponding counit on the other side
for DU and the one just proved identify the two
derived products with pΛp and p′Γp′. And for every
bounded finite right Λ-complex Y we have

    Yp ⊗ᴸ_B U₀ ≅ F(Y)p′

by the displayed multiplication isomorphism.
Take Y=tΛ. Its restriction is S_N. On the right
side take the minimal representative from §3.
All old terms restrict to B′-projectives, leaving
one copy of S_M in degree zero. By the stupid
filtration the two sides give the identification

    S_N ⊗ᴸ_B U₀ ≅ S_M                   in D_sg(B′).                  (3)

The inverse identification follows as well.

## 5. A projective bimodule on each side sending this simple exactly

We need an ordinary bimodule X projective on the
left over B and on the right over B′ such that

    S_N ⊗_B X ≅ S_M,            S_M ⊗_{B′} DX ≅ S_N.                  (4)

Here is a proof from (3). Both algebras are symmetric,
as is the tensor product Bᵒᵖ⊗B′. Resolve U₀ by a
bounded-above complex of finite projective bimodules
and truncate sufficiently far to the left, with one
cokernel Z at degree −m. This cokernel is projective
on each side since the one-sided resolutions have
split tails by one-sided perfection. In the singularity
category of the bimodule algebra, U₀≅Z[m].
Take X to be the mth cosyzygy of Z over that algebra
and delete projective bimodule summands. It is still
projective on each side by one-sided splitting and
still represents U₀ there.

Tensoring on the left by a right B-module takes
the discarded perfect bimodule complexes to perfect
B′-complexes. All complexes in the truncation and
cosyzygy comparisons are one-sided perfect, so the
derived tensors are bounded. Thus X has the same
action as U₀ on singularity categories. Dualizing
the comparisons gives the corresponding assertion
for DX and DU₀. For self-injective finite-dimensional
algebras the singularity category agrees with the
stable category, directly by the syzygy description
of singular maps and invertibility of syzygy.
So (4) holds stably.

In fact a simple right B-module tensored by this X
has no projective summand. Write the simple as the
top of bB, b primitive. A projective summand Q
of bX/b(rad B)X would lift to a map Q→bX inducing
its inclusion. This gives a bimodule map

    Bb ⊗_k Q → X

which is injective modulo the left radical, since
B is split basic. As a map of left projectives this
is a split injection. For instance lift a retraction
on tops by projectivity, and correct the resulting
invertible composite. It is then a monomorphism of
bimodules with injective source, since the source is
projective over the symmetric bimodule algebra.
This contradicts removal of projective summands for
Q≠0. The dual bimodule DX also has no projective
bimodule summand. The simples at issue are nonprojective,
since their projectives in a trivial extension have
nonzero radical. Stable isomorphism is therefore
actual isomorphism here, proving (4).

## 6. The second restriction recovers growth

Now let e,f and e′,f′ be the two complementary
idempotents from §2 **inside B and B′** respectively.
The functors of tensor by X and DX are adjoint in
both orders by symmetry and one-sided projectivity.
Testing against S_M and using (4) yields

    eX ∈ add(e′B′),          fX ≅ f′B′ ⊕ Q,     Q∈add(e′B′).

Indeed the multiplicity of f′B′ in these projectives
is the dimension of Hom into S_M, hence zero and one
respectively. The same argument for DX, followed by
duality, gives X e′∈add(Be) on the left.

Consequently L=eX e′ is projective on both sides
as an eBe–e′B′e′ bimodule, and

    fBe ⊗_{eBe} L ≅ fX e′ ≅ f′B′e′ ⊕ Qe′,                             (5)

where Qe′ is projective over e′B′e′. The first
isomorphism follows by checking multiplication on
the left module Be and then on its additive closure
containing X e′. The same conclusions hold in the
reverse direction.

Both corner algebras identify with T(R)ᵒᵖ. Under
the corresponding switch to left T(R)-modules,

    fBe ≅ N̂,             f′B′e′ ≅ M̂,

using the induction of [the symmetric orbits, §1](2027-01-01-095117-undecidable-periodicity-and-auslander-reiten-components-over-a-fixed-symmetric-algebra.md).
Indeed the former is the sum

    Hom_R(R,N) ⊕ D Hom_R(N,R) ≅ N ⊕ DR ⊗_R N.

Precomposition gives the original R-action and
the trivial extension action of DR sends a vector
to the functional given by evaluation on its images
under maps N→R. This is the displayed tensor-dual
identification. The second case is identical.

Apply the exact functor of tensor by L to a minimal
resolution in (5). Projectives stay projective and
their sizes increase at most by a fixed factor,
depending on this equivalence. Passing to minimal
resolutions can only decrease the numbers of summands.
Thus β_i(M̂)≤C β_i(N̂) for all i≥1. Apply the reverse
argument and use equality of Betti numbers under
induction. We have proved

    Σ_N ≃_der Σ_M    ⇒    β_i(N) ≍ β_i(M)       (i≥1),                 (6)

where the two positive comparison constants are
independent of i. The use of the stable simple (3)
and the ordinary simple (4) are separate steps in
this implication.

## 7. Finishing the reduction

Use the first fixed-orbit construction in
[the reversible syzygy theorem](2027-01-01-092504-every-reversible-counter-runs-on-gorenstein-projectives.md),
proved/agent, with N=M_{q₀}, M=M_{q_n}. Connect R
as in §1 of the symmetric-orbit note before beginning.
If n belongs to the fixed computably enumerable
complete set W, M is a positive or zeroth syzygy
of N, so §2 applies. Otherwise

    liminf_i β_i(N)/(1+i)¹² = 0,        liminf_i β_i(M)/(1+i)¹² > 0

by the cited theorem, contradicting (6). This proves
the equivalence test.

The original algebra R is fixed over each prime field,
and the constructions use prime-field linear algebra,
including split residue quotients and duals. They
commute with scalar extension. As in the input
theorem, fixed finite lifts are chosen existentially,
independent of n. Connectedness follows from that of
R, the maps from R to M and the arrow to t. There
are two additional simples beyond those of R.

The stable endomorphism dimensions of the marks
over R are uniformly bounded by the same theorem.
Thus the radical-string argument in [the ordinary
reduction, §6](2027-01-01-092739-membership-in-one-derived-equivalence-class-of-finite-dimensional-algebras-is-undecidable.md)
bounds the Loewy lengths of C_M. Passing to D_M
adds only the one incoming line and square-zero
radical at t. A trivial extension of an algebra
of Loewy length a has Loewy length at most 2a.
Indeed a nonzero product in the expanded radical
can have at most one dual factor and fewer than
a radical factors on either side of it. This
proves the stated uniform bounds. The upper
semidecision for arbitrary input tables over
finite fields is that of §6 of the same proof.
