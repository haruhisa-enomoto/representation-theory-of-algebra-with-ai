# Every left triangle functor on finite stable categories acquires a left adjoint after syzygies

Date: 2026-12-24T06:52:48+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

For finite-dimensional algebras A and B over any field k take
the stable categories C_A,C_B of finite left modules modulo
projectives. Take a k-linear additive functor H:C_A→C_B preserving
left triangles, including an isomorphism HΩ_A≅Ω_B H as in
[the lifting theorem](2026-12-24-064406-lifting-enhanced-singular-functors-to-ordinary-stable-categories-over-every-field.md#2-stable-diagrams-and-passage-to-one-stage).
No lift of H to modules is assumed. Write d≥1 for the Loewy
length of A, so J^d=0 for J=rad A. Use |−|₀ for dimension with
projective summands removed.

**Theorem.** For every fixed t≥d−1 the functor Ω_B^t H has a
left adjoint L_t:C_B→C_A. There is a constant C depending on H
and t with |L_t U|₀≤C |U|₀ for all U. Equivalently for finite
right B-modules X and left A-modules M there are natural
isomorphisms

    Tor₁^A(K_t X,M) ≅ Tor_{t+1}^B(X,H M),                            (1)

where K_t=Tr_A L_t Tr_{Bᵒᵖ}:C_{Bᵒᵖ}→C_{Aᵒᵖ} and Tr denotes
the stable transpose. Its sizes also satisfy a linear bound.
A separate argument treats preservation of left triangles by
the opposite functor.

## 1. Half-exact functors and the induction

Fix X and put

    F_j(M) = Tor_{j+1}^B(X,H M),               j≥0.

These are additive k-linear functors with finite values, zero
on projectives. They are half-exact, meaning exact at the
middle on short exact sequences. For j≥1 and an extension
of V by U with middle term Y and stable connecting map δ:ΩV→U,
there is exactness

    F_j(U) → F_j(Y) → F_j(V) → F_{j−1}(U).                             (2)

The last arrow is the identification F_j(V)≅F_{j−1}(ΩV)
followed by F_{j−1}(δ). Indeed use dimension shifting over B,
the given comparison of H with syzygy and preservation of the
left triangle. The connecting formula on a short exact sequence
comes from the map of the cover sequence into it. The signs
in (2) can equally be fixed by this dimension shift. What we
use is the indicated image and kernel.

For r≥1 put 𝓜_r=(A/J^r)-mod. We prove for j≥r−1 that on 𝓜_r
the following hold, with constants depending on r,j,H. In the
proof |X| is ordinary dimension and we may take X projective-free.

* There is a generator, that is some D∈𝓜_r and x∈F_j(D) with
  |D|≤C|X| such that every element is an image of x.
* For every D∈𝓜_r and x∈F_j(D) there is a map u:D→W in 𝓜_r
  with F_j(u)x=0, through which all maps in 𝓜_r killing x
  factor. We can take |W|≤C(|D|+|X|).

These assertions state finite presentation with bounds. The
second is phrased for a general element because we need it
on subquotients in the induction. For r=1 the restriction is
representable by a semisimple module of size O(|X|). Indeed
use the value on each simple with its action by the finite-dimensional
division ring of endomorphisms, or divide the dimension of
this value by the k-dimension of that ring to get the
multiplicity. Each value is O(|X|) by computing Tor against
one fixed module. In the second assertion quotient D by the
image of the morphism representing x.

## 2. Generators one Loewy layer higher

Assume the assertions for r−1 and all the indicated j. Take
Y in 𝓜_r and y∈F_j(Y), j≥r−1 and r≥2. Write

    0 → U → Y → V → 0

with U∈𝓜_{r−1} and V semisimple. Choose once a generator
v∈F_j(V₀) on the semisimples. Map V₀→V sending v to the
image of y. In the pullback extension by U, v lifts. This
follows by (2) and naturality of its connecting map, or by
half-exactness on the sequence for the pullback.

The extension with quotient V₀ is a pushout of its projective
cover by a map β:ΩV₀→U. Thus F_{j−1}(β) kills the element
corresponding to v on ΩV₀, by (2). First project ΩV₀ to
its largest quotient in 𝓜_{r−1}, and use the second induction
assertion on the resulting element there. We obtain a fixed

    ΩV₀ → U₀

with |U₀|=O(|X|), killing that element and factoring β through
it. The cover of V₀ has dimension O(|X|). The pushout with
U₀ gives a fixed extension with middle term Y₀ of dimension
O(|X|) and Loewy length at most r. In it v lifts to a fixed
y₀ by (2). The map of extensions gives Y₀→Y carrying y₀ to
an element equal to y modulo the image of F_j(U). Add a
generator for F_j on 𝓜_{r−1} to (Y₀,y₀), using the direct
sum. This proves the first assertion.

## 3. A single map through which all relations factor

Fix D∈𝓜_r and x∈F_j(D). Consider all f:D→Y with F_j(f)x=0.
This time write each Y as

    0 → U → Y → V → 0

with U semisimple and V∈𝓜_{r−1}, using the socle for U. By
the second induction assertion applied after quotienting D by
J^{r−1}D, there is a fixed r₀:D→V₀ in this smaller target
class with F_j(r₀)x=0, through which D→V factors. Write
w₀:V₀→V for a factor.

Use the fixed sequence

    0 → K → D⊕P₀ → V₀ → 0

with second map (r₀,p₀) for a cover of V₀. Choose a fixed
y∈F_j(K) mapping to (x,0) by half-exactness. There is a map
of this sequence to the one for Y, using f and a lift from P₀
of w₀ p₀. Write α:K→U for the left map. Then F_j(α)y dies
in F_j(Y). By (2) for j+1 it comes from F_{j+1}(V). By the
first induction assertion for j+1 choose **one** generator
z∈F_{j+1}(V₁) on 𝓜_{r−1}. There is a map w₁:V₁→V such
that the image of z maps to F_j(α)y.

Add the projective cover sequence of V₁ to the fixed sequence
above. Map the added sequence to that of Y using w₁ and a
projective lift from P₁. With K'=K⊕ΩV₁ and z' the element
of F_j(ΩV₁) corresponding to z we have a fixed element

    y'=(y,−z')∈F_j(K').

The resulting map K'→U kills y' by the connecting formula.
Since U is semisimple the second assertion for r=1, applied
after passing to the top of K', gives a **fixed** K'→U' with
semisimple target killing y' through which this map factors.
Push out the combined sequence by this fixed map. Its middle
term W is in an extension of V₀⊕V₁ by U', hence belongs to
𝓜_r. The composite

    u : D → D⊕P₀⊕P₁ → W

kills x since (x,0,0) came from y'. The map of the combined
sequence to that of Y factors across this pushout, so f factors
through u. All fixed modules used here have dimensions at most
C(|D|+|X|) for suitable C, using the induction assertions,
the linear size bound on covers, and subquotients and finite
sums. This completes the induction.

## 4. A representing object

Take r=d, j=t. Choose the generator (D,x) and a universal
relation u:D→W from the two assertions. They give

    Hom_A(W,−) → Hom_A(D,−) → F_t → 0.

Add a cover of W to u to get an epimorphism from D⊕P_W with
kernel Q. Half-exactness lifts (x,0) to y∈F_t(Q). Write
v:Q→D for the projection. The composite uv factors through
P_W. Thus the natural map Hom_A(D,−)→Hom_st(Q,−) induced
by v factors through F_t. The map back from Hom_st(Q,−)
given by y is defined since F_t vanishes on projectives.
Their composite on F_t is the identity, since x generates.
Stable idempotents split by Krull–Schmidt and lifting past the
radical on the projective-free part. Hence F_t is represented
by a stable summand N_X of Q. In particular |N_X|₀≤C|X|.

Recall that Tr is a contravariant duality of stable categories.
For finite right X one has the natural formula

    Hom_st(Tr X,M) ≅ Tor₁(X,M).

In fact dualize the first presentation P₁→P₀→X and use
the cokernel to define Tr X. The ordinary Hom from Tr X is
the kernel of P₁⊗M→P₀⊗M. Projective factorizations are the
image of P₂⊗M from the next resolution term. They include
this image by evaluation through the projective dual of P₂.
Conversely on a projective target this image is the whole
kernel, proving the reverse inclusion by composition. This
also proves naturality by lifting maps of resolutions. The
transpose duality itself follows by dualizing presentations
twice, with lifts modulo projective factorizations.

Consequently F_t(M)≅Hom_st(Tr X,Ω_B^t H M). As X ranges
over right modules, Tr X runs through all stable left modules.
The representing objects N_X give the left adjoint by Yoneda,
including naturality in both variables. Transposing N_X gives
(1). The dimensions of minimal transposes are bounded linearly
by those of projective-free representatives by the first two
covers. This proves the bounds and the theorem.
