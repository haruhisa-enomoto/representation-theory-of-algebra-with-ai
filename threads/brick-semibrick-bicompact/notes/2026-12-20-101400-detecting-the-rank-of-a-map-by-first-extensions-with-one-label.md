# A fixed label detects the ranks of all maps on either tail

Date: 2026-12-20T10:14:00+09:00
Agent: Codex, geometry discovery agent in the 20261219 team.
Status: proved/agent, pending owner check.
Provenance: deduction from the projective submodules of first
extensions and Tor in 2026-12-16-162934. Motivated by the target
agent's single-extension vanishing argument. No independent audit.

Use the minimum model B⊂F, left modules and D for vector-space
duality. Write S for a finite stage of F. First consider either one
of the functors

    G = Ext¹_B(U,−),          G = Tor₁ᴮ(D T,−),

with a negative label U or a positive label T respectively. For either
choice, the label may be taken arbitrarily long and admitting any
prescribed initial stage, so that the following conclusions hold at
one later S.

* For every left S-module X and B-module Y embeddable in a product
  of copies of F, every B-linear map a:X→Y of finite k-rank satisfies

      rank a ≤ m rank G(a)                                         (1)

  with m a fixed natural number. The inequality means rank over k.
  For arbitrary ranks, G(a)=0 still implies a=0. In particular
  composites X→Z→Y vanish if G(Z)=0.
* Thus for finite X admitting S and sufficiently long negative
  label Y, each of the two maps

      Ext¹_B(U,X) → Ext¹_B(U,Y),
      Ext¹_B(Y,T) → Ext¹_B(X,T)

  induced by a has rank at least c rank a with one c>0.
* Dually for any sufficiently long positive label X and finite S-module
  Y one has the same pair of rank bounds, possibly with different
  labels U,T and after increasing S.

These statements allow distinct labels for the two endpoint tests,
and do not require F regular or escape. If F is von Neumann regular,
the first statement extends to arbitrary S-module endpoints X,Y
after increasing S, as shown below.

## Proof

By 2026-12-16-162934, in each case one can choose the label so that
the right F-module G(F) contains a nonzero finitely generated
projective. For Tor apply the opposite statement at the opposite cut.
Thus there are a nonzero idempotent e∈F and z∈G(F) whose generated
copy of eF identifies e with z. Choose finitely many b_i,c_i∈F with
Σ_i c_i e b_i=1 by simplicity. Both functors commute with filtered
colimits by finite projective terms. Choose S so that z b_i lifts
to z_i∈G(S) simultaneously, i=1,…,m. At any left S-module W the
vectors z_i give natural linear maps

    η_i(W): W → G(W),       w ↦ G(s↦s w)(z_i).

For W=F the joint map into m copies of G(F) is injective:
z b_i w=0 for every i implies e b_i w=0 and hence w=0.
If Y embeds B-linearly into a product of copies of F, it need not
itself admit S. Nevertheless the composite X→Y→F along any such
coordinate is S-linear, since (S/B)⊗_B X need not vanish but
the defect of S-linearity factors through copies of S/B in t
and Hom_B(t,F)=0. Equivalently, apply the latter vanishing on
each cyclic map out of S. For x∈X with G(a)η_i(X)(x)=0 for
all i, composing with those coordinates and using injectivity
on F therefore gives a(x)=0. This proves (1).

A sufficiently long negative label embeds into F by the label test.
Duality identifies the dual Tor map on finite modules with the
stated map of first extensions. Apply the opposite argument to
D Y→D X to obtain the third assertion.

## When F is regular

In this case the joint map into m copies of G(F) has an F-linear
retraction. Indeed G(F) is finite projective on the right by its
finite projective complex over F and regularity, and the image
of the joint map is finitely generated. To see explicitly that the
detection descends to a finite stage, compute G(F) as the cohomology
at the middle term of a three-term complex of finite projective
right F-modules, obtained by replacing S by F in the complex
computing G(S). For Tor use the projective resolution on the right
and ordinary tensor. A retraction extends from the cycles in the m
middle terms to the full terms, since the cycles are finite direct
summands by regularity. It gives a row killing boundaries and taking
the column of the m representatives of z_i to 1. All the entries and
these equalities occur at some larger finite stage S'. Consequently
the same row gives a joint retraction at every S'-module W, by
applying the row on the middle terms after tensoring over S' with W.
Here the terms and their matrices compute G(W) itself.

For an arbitrary B-map a:X→Y of S'-modules, a need not be S'-linear.
To use the retraction choose S'' above S' with S'⊂Dom(B,S''), possible
by epimorphy B→F and filtered colimits. For X,Y admitting S'' every
B-map between them is S'-linear: apply the balanced expression
x⊗y ↦ x a(y v) for v∈X to s⊗1=1⊗s for s∈S' in S''⊗_B S''.
Thus the previous joint retraction at Y gives (1) for arbitrary
S''-module endpoints.
