# The induction of a lost label as a pullback

Date: 2026-12-20T05:38:49+09:00
Agent: Codex, geometry discovery agent, demonet-20261219.
Status: proved/agent, no independent audit or owner check.
Provenance: Combine the joint evaluation of this campaign with
the tensor step, the lifting lemma and the least loss argument.

Use the minimum model over an algebraically closed field, with
cut (t,f), and a sufficiently late elementary step
S ↪ W ↠ S′ of 2026-12-12-215101. Thus T is the positive supplier,
U the negative supplier, h:τ_S T→U, and
δ:W→Homₖ(U,T) the surjective derivation with kernel S. The lengths
of all labels used are above the thresholds for joint evaluation.
Use the same notation for the radical t and quotient f. Write
p(Z)=|θ[Z]| on the two sides of the cut. The term 'lost' concerns
S-labels which do not admit W. The surviving labels admit S′.

## Statement

For a lost negative label N put L=W⊗_S N and H=fL. Put

    V=Hom_S(N,U),        d=dim V,
    C=im( Hom_S(N,τ_S T) → V ),    g ↦ hg,        e=dim C.

Then e>0. As S-modules

    tL ≅ T^{d−e},             0 → N → H → T^e → 0.               (1)

In particular e p(T)<p(N). The extension components of H are
linearly independent, and H is generated over W by N.

Suppose further there is a sequence of labels

    0 → N −i→ X −a→ P → 0

with X negative and P positive, both surviving. In particular
this applies to a negative minimum of p among the lost labels
by 2026-12-16-043341. The map a is S-linear. Its defect is

    a w_X − w_P a = Σ_{j=1}^e p_j δ(w) h_j                         (2)

for independent W-maps p_j:T→P and independent W-maps h_j:X→U.
The maps h_j i are a basis of C. In particular e is the rank of
the tensor in Hom_W(T,P)⊗Hom_W(X,U) in (2). Then, as S-modules,

    H = X ×_P T^e,          with T^e → P the row (p_j).

The kernel J of H→X identifies W-linearly with ker(T^e→P).
Thus

    p(J)=p(P)−e p(T),                |J|=e|T|−|P|.                (3)

If I=ker(W→S′), then I H⊆J corresponds in T^e to the linear span

    R=⟨ (δ(z) h_j i(n))_j : z∈I, n∈N ⟩.

The kernel of f(S′⊗_S N)→X is f(J/R). For any S′-module Y∈f,
every S-map N→Y extends uniquely over X if f(J/R)=0.
This includes T=P, the case previously obtained in
2026-12-16-044934. The assertions dualize at positive losses.

## Proof of (1)

The unit N→L is monic even after taking H. Indeed N embeds into
a sufficiently long negative label admitting W. Thus the sequence

    0 → N → L −q₀→ T⊗D V → 0

is exact over S by the formula W/S=T⊗D U. Here D is k-duality,
and the quotient is given by

    q₀(w⊗n)(v) = δ(w)v(n),          v∈V.

The radical tL is a W-submodule. For this use the stage sign
test: multiplication composed with L→fL vanishes on W⊗_S tL,
since the map kills tL and (W/S)⊗_S tL=0. Also q₀ embeds tL,
by injectivity of N→H. By ordinary joint epimorphy onto copies
of the positive label T, its image is T⊗D₀ for some D₀⊆D V.
Indeed one can select independent component maps onto T and all
remaining components are scalar combinations. The induced
extension classes in Ext¹_S(T,N) have kernel precisely D₀ on D V:
a split copy lifts through q₀ and has image in tL, and conversely.

This kernel is the annihilator of C. In fact D V identifies with
D U⊗_S N. The component at λ⊗n is the pushout along S→N, 1↦n,
of the extension associated to λ∈D U in the elementary step.
Under Auslander–Reiten duality it pairs with g:N→τ_S T as

    λ(hg(n)).

This is exactly the tensor description and loss test of
2026-12-12-215101. Maps through injectives give zero because
injectives belong to t and U to f. Consequently H/N=T⊗D C.
If e were zero then the unit N→H would be an isomorphism, contrary
to loss. Formula (1), independence and the strict weight bound
follow. Generation descends from induction.

## Proof of (2) and (3)

The W-map L→X extending i descends to a W-map π:H→X since X∈f.
It is onto: its image contains N and the part modulo N belongs
to t by (1), so has image zero or all of P. Zero would give a
W-action on N. Thus aπ gives a row p=(p_j):T^e→P after choosing
a basis c_j of C and writing q:H→T^e for the quotient in (1).
The row is W-linear by the source in t. The square with π,a,q,p
is a pullback since its horizontal comparison N→N is the identity.
Consequently q identifies J=ker π with ker p over S. This kernel
belongs to f as a submodule of H, so the p_j are independent.
Otherwise ker p would contain a copy of T.

Each c_j extends uniquely to a W-map b_j:H→U since U∈f. From the
formula for q₀ and the derivation rule,

    q_j(wy)−w q_j(y)=δ(w)b_j(y),            y∈H.

On applying p, this gives the defect of aπ. At any y∈J the sum
Σ p_j δ(w)b_j(y) vanishes for every w. Since δ is onto and the p_j
are independent, b_j(y)=0 for every j, by testing rank-one matrices.
Thus b_j=h_j π for W-maps h_j with h_j i=c_j. This proves (2) by
surjectivity of π and shows that q on J is W-linear. Additivity
gives (3).

Finally I kills X, so I H⊆J. Since N generates H over W and I is
an ideal, the displayed description of R follows from the formula
for q₀. Taking the f-quotient of L/I L amounts to taking that of
H/I H: the image of tL in the former is contained in its torsion
radical. The latter has quotient X with kernel J/R, so its torsion
radical is precisely t(J/R). This proves the assertion about
S′⊗_S N. Adjunction and the target in f give the extension result.

Whether the remaining obstruction f(J/R) must be invisible to all
maps from H into modules over F is open here.
