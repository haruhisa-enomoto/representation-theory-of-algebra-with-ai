# Linear growth of first extensions in both directions on labels

Date: 2026-12-16T16:29:34+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
over algebraically closed k with simple target B⊂F and strict
separator θ. Work over the **fixed original B** unless indicated,
and use left modules, k-duality D and k-dimensions |−|. The labels
are the negative and positive relative simples. Write p for absolute
weight. No escape assumption is needed.

## Growth on the labels

Prescribe the sign of W. There are arbitrarily long negative
labels V and a constant c_V>0 for each such V with

    hom(V,W) ≥ c_V |W|,         ext¹(W,V) ≥ c_V |W|,
    ext¹(V,W) ≥ c_V |W|                                           (1)

for every sufficiently long W of the prescribed sign. All dimensions
are over B. The V can be taken to admit any one prescribed finite
stage. For the two target signs the choices of V may differ.
The other Hom vanishes by the sign tests or lengths. Dually there
are arbitrarily long positives V with hom(W,V) and both first
extension dimensions satisfying the bounds.

For example one gets an infinite sequence of negatives of strictly
increasing length with all three bounds for every pair V earlier
than W. Likewise for positives with the Hom reversed. In addition
to the growth assertions we have a restriction on projective
dimension:

    there are arbitrarily long negatives V with
    Ext¹_B(V,F) containing a nonzero projective right F-module,

and likewise for Tor₁^B(F,V) with left F-modules, possibly with
different V. If Tor₁^B(F,F) vanishes then right F has projective dimension at
least two over B. The dual conclusions hold on the other side.

## A finite sequence detected at all later stages

Given any sufficiently late stage S and ε>0, after increasing S
there is a finite sequence of S-modules

    0 → U → Z → C → 0,                  Z,C ∈ f_S,               (2)

where U is a negative S-label and p(Z)<ε. Every B-map from Z
to any F-module kills U. In fact this holds already for maps to
all modules over one later stage and thus all subsequent stages.
In particular each of the following maps has the indicated
property:

    Hom_B(U,F) → Ext¹_B(C,F)                 injective,
    Tor₁^B(F,C) → F⊗_B U                     surjective.          (3)

Indeed take S as a new base in the
[finite-rank obstruction](2026-12-16-123618-finite-rank-operators-on-opposite-sides-have-zero-product.md).
The [stage transfer](2026-12-13-035704-the-minimum-rank-hypotheses-at-finite-stages-and-on-images-of-tilting-modules.md)
and the same cofinal target allow this. In particular the images of
finite-rank right S-endomorphisms of F/S do not span F/S. Take a
stage A above S with A/S not contained in this sum. Set Z=D(A/S)
for the right S-action. This is in f_S. We may take p(Z)<ε
since the positive weights θ[D(S_S)] on the duals of the right
regular modules decrease to their infimum over the stages,
with differences the absolute weights of the duals of the
successive quotients. Here the regular modules and their duals
are measured in the fixed B-coordinates.

The induction unit Z→F⊗_S Z cannot be monic. Otherwise all
vectors in A/S would be values at 1 of right S-maps F→A/S
by tensor duality and extension of linear forms. The images
of these maps are spanned by images of maps F/S→A/S:
for such a map d on F, the right F-ideal (ker d)F equals F
since it has finite codimension. Write 1=Σ x_j y_j with x_j
in ker d and use the maps z↦d(x_j z). This contradicts the
choice of A.

The nonzero kernel K of the unit lies in f_S and Z/K does too,
as it embeds in an F-module. Choose a negative S-label U in K with
K/U in f_S by a relative-simple filtration. This gives (2). Every
map from Z to an F-module is S-linear even over B, since
F⊗_B S=F by the sign tests and multiplication. Equivalently
F⊗_B Z=F⊗_S Z. The map U→F⊗_B Z vanishes already after replacing
F by a sufficiently late finite stage, by finite dimensionality of
U and passage to the direct limit. Adjunction proves the claimed
uniform vanishing on modules. Right exactness of tensor and the
two long exact sequences give (3).

## Finding a single negative label

Hom_B(U,F) contains a nonzero projective right F-submodule:
U embeds in F by the label test, and the Hom embeds in a
finite power of F. Also F⊗_B U has a nonzero projective left
F-submodule, since it maps nontrivially to F by adjunction.
We use here that every nonzero submodule of a finite power of
F contains a nonzero projective. Project onto one coordinate,
find a nonzero idempotent in the resulting one-sided ideal by
algebraicity and simplicity, and lift its principal ideal by
projectivity, as in the [diagonal calculation](2026-12-12-064243-the-state-simplex-and-finitely-presented-modules-at-a-strict-cut.md#the-diagonal-and-the-limit-of-the-one-sided-argument).
Thus both middle functors on C in (3) contain a nonzero projective
on the appropriate side, using a lift in the Tor case.

Filter C by negative S-labels, which restrict to negative B-labels
admitting S. For either functor separately, some factor V gives
a value containing a nonzero projective. Indeed for any exact
sequence X→Y→Z' of F-modules, if eF embeds in Y for e a nonzero
idempotent then it either embeds by projection in Z' or its
nonzero intersection with the image from X contains another
such projective, which lifts to X. Use left ideals in the other
case. Apply this observation successively to the first-degree
terms of the long exact sequences. This proves the two assertions
about F-modules. The labels can be made arbitrarily long by
choosing S late. Since each negative label V embeds into F
on the left, nonzero Tor₁^B(F,V) also forces projective
dimension at least two for right F if Tor₁^B(F,F)=0.


## From projectives to linear lower bounds

Take first eF⊆Ext¹_B(V,F) as above. The image of e is represented
by an extension with coefficients in A e for some finite stage A
containing e, since Ext¹ from finite modules commutes with the
direct limit. On left A-modules Y this gives a natural map

    eY → Ext¹_B(V,Y),

by pushing out along A e→Y. The map is injective on F by
construction. Therefore it is injective on every Y admitting
an A-linear embedding into F. This applies in particular to
all sufficiently long negative labels W. Their B-linear
embeddings in F are A-linear since the defect factors through
a sum of copies of A/B in t and F receives no map from t.

For the other choice, let F e⊆Tor₁^B(F,V). Again at some
finite stage A the image of e is represented by a class with
coefficients in e A. This gives natural maps

    Y e → Tor₁^B(Y,V)

on right A-modules Y by taking the map induced by e A→Y.
The same argument gives injectivity on every sufficiently long
D W for W a positive label. Apply finite duality to recover
the bound for Ext¹_B(V,W).

In either argument e acts with rank at least c |W|, c>0, on
all sufficiently long labels since 1 is a finite sum of terms
x e y in F, and a stage containing the coefficients acts on
those labels. This proves the last bound in (1). The first two
are the earlier bounds of
[Claim 96](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md)
applied to V[1] and to D V at the opposite cut. Equivalently
for Hom one may use the embedding of V into F and the same
rank argument with evaluation on a nonzero vector. Apply the
opposite argument throughout for the assertion with fixed
positive V. For the opposite regular signs, embeddings and
stage tests we use the same target and opposite actions.

## Scope

The new bound concerns extensions from a negative or into a
positive. It requires selection of the fixed label on that
side. The arguments do not give injectivity of either map
on all finite A-modules for an individually selected V.
No vanishing of Tor₁^B(F,F) is asserted here.
