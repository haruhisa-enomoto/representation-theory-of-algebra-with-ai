# Coupled positive coordinates remove the reverse-source lift exception

Date: 2026-10-15T08:51:04+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: arbitrary right B-coefficients in the regular-left-row context
which have e_1B as an actual direct summand. In particular every right
radical-square-zero coefficient with nonzero b-action is excluded.
No GSC counterexample or qualifying finite regular side is established.

## 1. Statement and the missing positive correction

Retain the actual construction of claim123, with right modules and
traversal-order products:

    S=k(0 --a_0,a_1--> 1 --b--> 0)/(ba_0,ba_1),
    B=S/(a_1b), C=B/(a_0b),
    K=w(N)⊕v(N), a_0v=w, a_1v=wΦ, bK=0,
    h(x)=a_1b, xa_i=w(u_i), bx=v(n), Φn=u_1b,
    A=[[S,S],[K⊕kx,S]].

As usual Q_i=e_iA and P_i=f_iA are the upper and lower projectives;
c_0,c_1,d are the lower arrows and g,τ are the forward bridges.
In particular

    gx=a_1b, xg=c_1d, dx=v(n), (g+τ)K=K(g+τ)=0.

Let V=e_1B, with q at 1 and s=qb at 0. Suppose there are actual
B-linear maps ι:V→N and π:N→V with πι=1. Then, for EVERY Φ and
every compatible lift, including π(n)≠0,

    bar V is a direct summand of Ω_A²D(Ae_1),
    id(_A A)=∞.                                         (1)

A bar denotes upper inflation through A→B. This strengthens the
[diagonal section](2026-10-15-075219-regular-row-duals-require-an-active-rank-one-reverse-source.md).
Its earlier retraction used only a selected negative coordinate and
therefore required π(n)=0. Here positive a_1 and a_1b coordinates in
the SAME second projective cover cancel that obstruction, using gx=a_1b.
The new map is defined on the full cover kernel, not on each radical
projective separately.

## 2. Covers, basis and the diagonal section

Put I_1=D(Ae_1), s_1=dim Ne_1. Its minimal cover has the form

    P=Q_0^a⊕P_0^(s_1) → I_1,       0≤a≤2.

Choose a basis q_1,...,q_(s_1) of Ne_1 with q_1=ι(q), extending
it by a basis from a chosen complementary right module. Write

    Φq_i=Σ_j p_ij q_j.

The selected lower cover generators are dual to w(q_i). Their c_0
images form the dual basis of v(Ne_1), and their c_1 images give the
transpose matrix above. Thus Z=ΩI_1 has the independent f_1 top vectors

    F_i=c_(1,i)-Σ_j p_ji c_(0,j).

Incoming radical actions cannot produce their independent c_1
coefficients. Choose the corresponding P_1^(s_1) in a minimal cover
P'→Z. Denote its kernel by H=Ω²I_1. On the selected negative parts
its differential is exactly

    (z_i)↦(Φz_j-Σ_i p_ji z_i)_j.                         (2)

Consequently the maps

    q↦(v(q_i))_i,       s↦(v(q_i b))_i                  (3)

in these P_1 coordinates, zero elsewhere, give an A-linear inclusion
bar V→H. The tuple and its b-product are cycles by (2). Its other
right-arrow products agree with V because ba_j=0 and the forward
bridges kill K. This section does not require Φ to preserve the
chosen V-summand.

Write π(n)=θs. The negative-coordinate map π alone would send
(dx)=v(n) to θs, and is not a valid retraction when θ≠0. We now retain
the positive cover coordinates which compensate for this product.

## 3. A coefficient identity on the whole second kernel

Index the upper Q_0 summands of P' by j, and let y_j∈Z be the image
of their generator. In the FIRST cover P, write the primitive part
of y_j as

    Σ_i l_ji x_i,

where x_i is the primitive x in its ith lower P_0 coordinate. Set
η_j=l_j1. Every other component of y_j is either negative w(N),
or in the radical of an original upper Q_0.

Consider the coefficient of C_(1,1)=c_1d in the FIRST lower P_0
coordinate of P. The following are the relevant contributions of
the differential P'→Z:

- the selected P_1 coordinate i sends d to
  C_(1,i)-Σ_j p_ji C_(0,j), where C_(0,j)=c_0d in coordinate j;
- upper Q_0 coordinate j sends g to y_jg, with C_(1,1)
  coefficient η_j;
- an upper Q_1's bg has no such coefficient: the negative upper part
  of its image has zero forward-bridge product, and original Q_0
  coordinates remain in their own original summands;
- lower P_0 radical cycles c_i d also have no such coefficient.
  Their images in the first lower P_0's multiply cycles by c_i d,
  which gives zero. Original upper-cover coordinates stay separate;
- upper Q_0 radical lower cycles g c_i d have no such coefficient,
  since x_i g c_j d=(c_1d)c_jd=0.

The kernel H lies in rad P'. In particular lower projective identity
coefficients and upper Q_0 identity coefficients are zero. It follows
that every vector in H at f_0 satisfies

    δ+Σ_j η_j γ_j=0,                                    (4)

where δ is its d-coefficient in the FIRST selected P_1, and γ_j is
its g-coefficient in upper Q_0 copy j. The c_0d terms in the F_i d
images do not affect (4). Thus (4) holds for arbitrary Φ, not just
Φ(Ne_1)=0.

## 4. The coupled retraction

Define ρ:H→bar V as follows. On the negative part of the first selected
P_1, apply π to v(N). In addition, on each upper Q_0 coordinate j set

    a_1↦θη_j q,       a_1b↦θη_j s,
    a_0↦0,            a_0b↦0.

Kill all other coordinates and both lower vertices. No upper Q_0
identity vector belongs to H, so this specifies every component.

The generator checks are explicit:

1. On negative parts the right B-actions commute with π. The positive
   correction respects b, and its vertex-0 radical cycles annihilate
   a_0,a_1. Upper forward bridges have zero target under ρ.
2. On a vector of H at f_1, the selected P_1 identity coefficient is
   zero by minimality. Products of upper Q_0 lower coordinates with K
   vanish because gK=0. Thus every incoming K-action is killed.
   At f_0 the selected P_1 has only d, and d w(N)=0; the corresponding
   upper Q_0 products with w(N) also vanish.
3. The remaining incoming action is x at f_0. The first selected
   P_1 contributes θδs through dx=v(n). Upper Q_0 copy j contributes
   θη_jγ_j s through gx=a_1b. Its longer lower cycles have zero x-product
   after multiplication by g, since their x-products lie in K.
   Equation (4) makes the total zero.

Thus ρ is A-linear ON H. It is not asserted to extend separately to
radical maps out of the selected projectives. Its composite with (3)
is the identity: the section has no upper Q_0 component and its first
negative coordinate is v(ι(q)) or v(ι(s)). This proves the splitting
in (1), without a condition on π(n).

Finally the actual sequence

    0→bar N→P_1 --τ--> Q_1→bar V→0

gives Ω²bar V=bar N. Since V is a direct summand of N, it returns in
its own second syzygy and has infinite projective dimension. The
splitting into an injective syzygy therefore proves id(_A A)=∞.

The same correction strengthens the earlier general-T projection.
Suppose Φ(Ne_1)=0, T⊂N splits with retraction π, ΦT=0, and
π(n)∈Tb. Choose ζ∈Te_1 with ζb=π(n). In the retraction for selected
coordinate i, send each upper Q_0's a_1 to l_ji ζ and a_1b to
l_ji π(n). The same checks and (4), read in coordinate i, apply.
The negative sections v_i(T) are cycles and the retractions are mutually
orthogonal on them. Consequently bar T^(dim Ne_1) splits from Ω²I_1.
The old hypothesis π(n)=0 is thus replaceable by π(n)∈Tb.

## 5. The entire nonzero-b C-coefficient range is closed

For a right C-module, split b:Ne_1→Ne_0. Its nonzero blocks give
actual V=e_1C=e_1B summands: forward-arrow images lie in ker b, and
b-images are annihilated by the forward arrows. Therefore

    N(a_0b)=0 and Ne_1b≠0
    imply id(_A A)=id(A_A)=∞                             (5)

for every Φ and every compatible lift.

The left infinity is (1). The opposite infinity is the one already
proved in the rank-one note: use the sincere-socle obstruction when
both right socles occur, and its Cartan or proper-inclusion window
when the right socle occurs only at 0. The sincere-socle argument
uses the [corrected LEFT socle comparison](2026-10-15-082301-right-preprojective-coefficients-force-infinite-regular-dimensions.md), Section 0,
not the erroneous left dimension vector (4,2) for DB.

In particular the former active rank-one exception does not survive.
The right preprojective anchors from the preceding note and the changed
right-preinjective dimension36 input all have two infinite regular
injective dimensions. Enlarging or changing those right C-coefficients
while retaining a nonzero b-action cannot provide a finite side.
For arbitrary B-coefficients, (1) asserts the LEFT infinity whenever
V splits; the opposite side is not classified by that general statement.

## 6. Probe that exposed the correction and a genuinely changed input

For the GF(5) right-preinjective input N=J_2⊕V with Φp_1=s,
n=s,u_0=z_1,u_1=0, its first right I_1 kernel decomposed into
summands of vectors (5,3,2,1) and (8,5,4,2). In the first syzygy of
the smaller summand, QPA found actual maps V→ΩH→V with invertible
composite. This prompted the positive-coordinate correction above.
The all-field conclusion uses Sections 2–5, not that finite observation.

The next ordinary input genuinely retains a nonzero a_0b-action. Over
GF(5), take N with p,s at 0 and q at 1 and

    pa_0=q, qb=s, pa_1=0,
    Φp=p+s, Φq=q, Φs=s,
    n=s, u_0=0, u_1=q.

This is the Loewy-three B-module U_3. The submodule span(q,s) is V
but is NOT a direct summand: a projection fixing q would have to send
pa_0 to q, whereas every vector at vertex0 of V is annihilated by a_0.
The construction therefore escapes (1), and it does not factor through C.
Its ordinary algebra has dimension28 by dim A=22+2 dim N.

For this input the cover P_0→I_1 is already explicit. On the upper
part, w(p),x,w(q) map respectively to a_0^*,a_1^*,e_1^*; lower c_0,c_1
have the same image. Its kernel is the four-dimensional module with
basis

    w(s) at e_0;       C_0=c_0d,C_1=c_1d at f_0;
    F=c_1-c_0 at f_1,

and actual nonzero actions

    C_0x=C_1x=w(s),       Fd=C_1-C_0,       Fv(p)=w(s).

No finite projective dimension of this kernel is asserted.
The auxiliary R_2 has the actual pd2 resolution. Bounded injective tests
through five returned right [None,None,1,2] and opposite [2,2,None,None].
Neither regular infinity is inferred from those prefixes, and the
opposite C-coefficient obstruction is NOT transferred to U_3.

Scripts loewy_three_anchor.py and preinjective_anchor.py, together with
loewy-three-anchor-dim28-GF5-bound5.jsonl and
preinjective-anchor-dim36-GF5-small-kernel-split-tests.jsonl, are in
`.research-scratch/gorenstein-symmetry-counterexample/2026-10-15-independent-regular-lifts/`.
They used qpa-rust0.2.1 after the refreshed preflight. No data/ files were
produced. These disposable computations are exploratory, not durable
computational certificates or substitutes for the displayed maps.

## Canonical implications

Strengthen claim123: a split e_1B forces the left regular infinity for
arbitrary right B-actions, Φ and lifts; every right C-coefficient with
nonzero b-action has BOTH infinities. Remove the weaker rank-one exception
and the now-subsumed right-preprojective subfamily from the catalog
statement, while retaining its matrix-source resolution and proof record.

The changed right-preinjective input is closed. The next Loewy-three
coefficient has an actual four-dimensional injective kernel but no finite
regular-side certificate. The exact GSC goal and all four tasks remain
unresolved.
