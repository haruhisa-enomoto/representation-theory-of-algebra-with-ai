# Filtrations by labels of just one sign at every stage

Date: 2026-12-29T13:08:18+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use the notation and the quotient lemma of [filtration lemma](2026-12-29-124702-filtrations-at-every-stage-and-inverse-matrices-of-the-two-tilting-faces.md). In particular
S is a sufficiently late stage of the minimum model B⊂F over an
algebraically closed field, with cut (t,f). We use the
[stage tests](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md),
[unit test](2026-12-15-235429-the-largest-stage-acting-on-one-label-and-a-quadratic-bound.md)
and [two tilting faces](2026-12-16-133602-the-two-tilting-faces-detected-by-induction-at-a-stage.md).
Set

    J = ker(S⊗_B −),    G = ker Hom_B(S,−),   V = {}^⊥G,
    ℰ = J^⊥∩V.

Use ordinary short exact sequences. Write 𝒫,𝒩 for **all** positive
and negative labels admitting S. In particular these lists need
not consist only of S-simples. Then

    t∩J^⊥ = t∩ℰ = Filt_B 𝒫,           f∩V = f∩ℰ = Filt_B 𝒩.          (1)

This strengthens the filtration result in ℰ, which permits factors
of both signs.

## Proof

The two displayed intersections in each equality agree by J⊆t⊆V.
The stated labels belong to the intersections and these are extension
closed. It suffices to prove the remaining inclusion on the positive
side, since the negative side follows by duality.

Let 0≠X∈t∩ℰ. Choose an ordinary nonzero t-submodule P of smallest
dimension. It is a positive label, lies in J^⊥ by inclusion, and
therefore admits S. Indeed the unit test says a positive label not
admitting S lies in J. Pull back the J-torsion radical of X/P to
W⊆X. Then W∈t by extension closure and W∈J^⊥ by inclusion.
The quotient X/W lies in J^⊥ by construction and in t as a quotient.
By induction on ordinary dimension we are done unless W=X. Thus
assume X/P∈J.

Take the unit to the induced module and write

    0 → K → X → Q=S⊗_B X → 0.

The unit is onto because X∈t and D(S/B)∈f on the other side.
It is nonzero since X∈J^⊥. The residual module K belongs to ℰ
by the dual part of the quotient lemma applied to X→Q.
The composite P→Q is S-linear by the positive source and is onto.
Indeed a nonzero S-module cokernel would be an ordinary quotient
of X/P∈J, which is impossible. Put P₀=ker(P→Q), an S-submodule
of P. Hence

    P₀ ⊆ K,           K/P₀ ≅ X/P ∈ J.

Let fK=K/tK be the torsion-free quotient of K. The image of P₀ in
fK is an S-module by the f-quotient test, and its cokernel belongs
to J. The quotient lemma implies that P₀→fK is onto. It is moreover
S-linear for the resulting action. Thus

    P → X/tK

is surjective with S-invariant kernel ker(P₀→fK). In particular
X/tK admits S. By adjunction this quotient factors through the unit
X→Q. It follows that K=tK. This proves K∈t.

Now apply induction to K. The quotient Q admits S and belongs to t.
Every such S-module has an ordinary filtration by 𝒫. Take a shortest
nonzero t-submodule, which is S-stable by the stage tests, and repeat
on the quotient. This also covers the case K=0, so the induction
and (1) are proved.

## A local unit criterion

The part of the proof beginning with the unit only requires an
S-admitting t-submodule P with X/P∈J. More generally suppose X∈t
and some map P→X from an S-module P∈t has cokernel in J. Then
K=ker(X→S⊗_B X) belongs to t. Indeed P→Q is again S-linear and
onto. The map P₀→fK now need not be induced by an inclusion,
but its cokernel is still in J, giving the same proof.

## The obstruction to a torsion kernel for all units

The proof does not show directly that every X∈t∩ℰ has
K_X=ker(X→S⊗_B X)∈t. If that conclusion fails, choose a failure X
of smallest ordinary length. There are S-modules T,K,P where T is
a positive label, K a negative label and P∈t, with the following
properties.

* P is the unique maximal proper t-submodule of X, X/P=T and
  K=K_X⊆P is an essential S-submodule of P.
* With Q=S⊗_B X and L=P/K, the splice of the S-exact sequences

      0 → K → P → L → 0,            0 → L → Q → T → 0

  is nonzero in Ext²_S(T,K) and vanishes in Ext²_B(T,K).

Indeed K_X belongs to ℰ by the quotient lemma. Quotienting X
by tK_X preserves membership in t∩ℰ since the quotient is an
extension of Q by fK_X, both in ℰ. It preserves Q as universal
S-quotient by adjunction. Thus K=K_X already belongs to f.

Each proper t-submodule P' of X is in ℰ by inclusion and admits S.
Indeed its unit kernel lies in t by minimality and maps to K by
naturality. If the sum of the proper t-submodules were all of X
the local unit criterion would apply, a contradiction. Hence there
is a unique maximal proper one P. Its quotient T is a positive
label and admits S, since otherwise T∈J would give the same
contradiction by the criterion. Thus K⊆P and K is an S-submodule
of P by the map P→Q, linear by the source sign.

For any nonzero S-submodule R⊆P the quotient X/R is in t∩ℰ,
being an extension of T by P/R. Its universal S-quotient is
Q/im R since P→Q is S-linear. Hence

    K/(K∩R) ∈ t.

This proves essentiality and also that K is a negative label.
Indeed any proper nonzero ordinary f-quotient of K would have
an S-stable kernel by the f-quotient test.

The splice vanishes over B since its second sequence lifts to an
extension of T by P there, namely X. If it vanished over S, there
would also be such an S-lift. The two lifts over B differ in
Ext¹_B(T,P) by the pushforward of a class in Ext¹_B(T,K). The
latter class lifts to S by the
[extension comparison](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md)
for the two labels. Hence X itself would admit S. Every action of S
on X splits the unit, which here is surjective, a contradiction.
