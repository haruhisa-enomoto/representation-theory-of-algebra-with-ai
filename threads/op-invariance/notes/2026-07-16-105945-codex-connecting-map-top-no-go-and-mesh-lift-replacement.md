Date: 2026-07-16T10:59:45+09:00
Agent: codex
Type: proof
Campaign: representation-directed-op-algebraically-closed
Strand: mesh-ladders
Related strands: hammocks, common-core-operators, acyclic-branch-interaction

# Scheuer's connecting map is top-only; the canonical replacement is its AR lift relation

## Outcome

The literal next step proposed after the unreduced-bar capacity computation is
too small for a general reason.  If Scheuer's canonical adjunction extension

```text
eta_X: 0 -> tau X -> gamma X -> I_a -> 0
```

is pulled back along `p_X:X->I_a` to the almost-split sequence ending in
`X`, then the connecting map, restricted along `p_X`, kills every radical map
into `X`.  It sees only the simple top of the representable functor
`Hom(-,X)`.  Thus it cannot be applied as a scalar functional to the terminal
radical factor of the unreduced bar: that prescription annihilates precisely
the bar data that had full finite-control capacity.

The same pullback square supplies a different, genuinely useful natural map.
Every radical map `f:Z->X` has a lift `g:Z->gamma X` satisfying

```text
pi_X g = p_X f,
```

and the class of `g` modulo maps through `tau X` is unique.  Hence there is a
canonical natural transformation

```text
t_X: rad(-,X) -> Hom(-,gamma X)/Hom(-,tau X).          (0.1)
```

The dual coextension gives the outgoing analogue.  Formula (0.1), not the
connecting functional, is the correct number-free hammock transport on a bar
factor.

There is also an exact global infrastructure for iterating its ambiguity.
Representation-directed algebras over an algebraically closed field are
standard, so their module categories are controlled by their mesh data; and
Iyama's Radical Layers Theorem resolves all radical layers by AR ladders with
no valuation restriction.  Since the radical is nilpotent in the present
finite directed category, the ladder is finite for each algebra, without any
bound on `|ind A|`.

This changes the active proof gate.  The object to construct is the finite
marked mesh--bar total complex obtained by combining (0.1), the bar
multiplication differential, and the already canonical relative exterior
cross-effects.  The remaining theorem is that its two filtrations induce the
common-core partial inverses.  No size layer is involved.

## 1. The radical representable has its AR presentation

Let

```text
xi_X: 0 -> tau X --i_X--> E_X --b_X--> X -> 0         (1.1)
```

be the almost-split sequence ending in a nonprojective indecomposable `X`.
For every indecomposable `Z`, left exactness of `Hom(Z,-)` and right
almost-splitness give

```text
0 -> Hom(Z,tau X) -> Hom(Z,E_X) -> rad(Z,X) -> 0.      (1.2)
```

Indeed, the image of `Hom(Z,b_X)` is the set of non-retractions
`Z->X`, which is `rad(Z,X)` for indecomposable `Z,X`.  Thus (1.2) is an
exact sequence of functors on `ind A`.  Dually, the left almost-split map
gives the corresponding presentation of `rad(X,-)`.

In a representation-directed category a nonzero radical endomorphism of an
indecomposable would be a length-one cycle.  Therefore

```text
rad(X,X)=0,
```

and, over an algebraically closed field, `End(X)=k`.  Consequently the only
part of `Hom(-,X)` not covered by (1.2) is the scalar identity at `X`.

## 2. The connecting morphism factors through the simple top

On Scheuer's one-point-extension part, write the canonical extension as

```text
eta_X: 0 -> tau X -> gamma X --pi_X--> I_a -> 0.       (2.1)
```

Scheuer's pullback square says that (1.1) is the pullback of (2.1) along the
unique nonzero component map `p_X:X->I_a`.  Let

```text
delta_Z:Hom(Z,I_a) -> Ext^1(Z,tau X)
```

be the connecting map.  Naturality of pullback gives

```text
delta_Z(p_X f)=f^*[xi_X]                               (2.2)
```

for every `f:Z->X`.

If `f` is radical, (1.2) writes `f=b_X h`.  Pulling (1.1) back along its
own epimorphism `b_X` splits, so (2.2) is zero.  Conversely, at `Z=X`,

```text
delta_X(p_X)=xi_X != 0.
```

Since `End(X)=k`, it follows that the kernel of the composite natural
transformation

```text
Hom(-,X) --p_X*--> Hom(-,I_a) --delta--> Ext^1(-,tau X)
```

is exactly `rad(-,X)`.  Equivalently, it factors as a nonzero map from the
simple functor

```text
S_X=Hom(-,X)/rad(-,X).                                 (2.3)
```

The dual statement holds for the coextension and the simple quotient of the
outgoing representable.

This is a uniform no-go, not a failed specialization: applying the connecting
functional directly to a radical terminal bar factor gives zero.  The small
control reconstruction agrees with the proof: the restricted connecting-rank
vector of every canonical extension is supported only at its distinguished
boundary object.  Those scratch checks are not needed as evidence for (2.3).

## 3. The canonical quotient lift

Equation (2.2) also shows that `p_X f` lies in the kernel of `delta_Z` for
every radical `f`.  Exactness of `Hom(Z,-)` applied to (2.1) therefore gives
some `g:Z->gamma X` with

```text
pi_X g=p_X f.                                          (3.1)
```

If `g'` is another lift, then `g-g'` lies in the image of
`Hom(Z,tau X)`.  Hence (3.1) defines the class `t_X(f)` in (0.1),
independently of all choices.  Compatibility with precomposition is
immediate, so `t_X` is a natural transformation.

The pullback square gives the equivalent objectwise description

```text
Hom(Z,E_X)
  = Hom(Z,X) x_(Hom(Z,I_a)) Hom(Z,gamma X).             (3.2)
```

Projection of (3.2) to `Hom(Z,X)` has image `rad(Z,X)` and kernel
`Hom(Z,tau X)`.  Thus the apparent nonuniqueness of an AR lift is not
arbitrary coefficient freedom: it is exactly one mesh term.  The dual
pushout square gives the corresponding natural transformation on
`rad(X,-)`.

## 4. Exact literature bridge to a finite mesh-ladder complex

Two checked sources make the replacement route genuinely
representation-directed and number-free.

First, O. Bretscher and P. Gabriel, *The standard form of a
representation-finite algebra*, Bull. Soc. Math. France 111 (1983), 21--40,
works over an algebraically closed field.  It records that a locally bounded
directed locally representation-finite category is schurian at

```text
references/derived/text/bretscher-gabriel-standard-form-full.txt:222-227
```

and identifies every schurian algebra with its standard form at lines
`823-833`; the standard form is defined from the projective points of the mesh
category at lines `727-743`.  A representation-directed algebra has acyclic
ordinary quiver (an oriented cycle would already be a cycle of nonzero maps
between indecomposable projectives), so these results apply.  In particular,
there are no hidden non-mesh deformation parameters in the directed scope.

Second, O. Iyama, *tau-Categories I: Ladders*, Algebr. Represent. Theory 8
(2005), 297--321, states the Radical Layers Theorem at

```text
references/derived/text/iyama-tau-categories-i.txt:849-863
```

and explicitly notes that it applies to `mod Lambda` for every Artin algebra
without additional restrictions.  Its ladder diagrams give minimal
projective resolutions for all radical layers at lines `783-826`; the
introduction emphasizes that no restrictive arrow-valuation hypothesis is
used at lines `80-120`.

Finally, Scheuer's adjunction maps and the load-bearing pullback square are in

```text
references/derived/text/
  scheuer-canonical-decomposition-hammock-layout-check.txt:347-429
```

with the visually checked permanent page

```text
references/derived/pages/
  the-canonical-decomposition-of-the-poset-of-a-hammock_p8.png.
```

All extracted literature is in the permanent `references/derived/` workspace;
no PDF text was written to a temporary directory.

## 5. New active construction

For a coordinate ideal functor `J_R(-,X) subset rad(-,X)`, pull (3.2) back
over `J_R(-,X)`.  This gives a canonical two-term lift with common kernel
`Hom(-,tau X)` and quotient `J_R(-,X)`.  Do this simultaneously for all
occurrence labels in the Q bar, and dually in the S bar.  Then:

1. use Iyama's right and left ladders as the vertical mesh differential;
2. use multiplication of adjacent factors as the horizontal bar
   differential;
3. use Scheuer's pullback/pushout squares as the comparison between the two
   filtrations; and
4. apply the relative exterior cross-effects `Cr_r` before totalization, so
   branch collisions retain the canonical signs and multiplicities of claim
   74.

The two different lift orders are then two filtrations of one finite total
complex.  This is the proposed source-insertion mechanism.  The precise open
gate is:

```text
Marked mesh--bar comparison lemma.
For every common core K, the two filtered comparison maps on the marked
total complex induce partial inverses on the Q and S closure-projector
images, with filtration degree equal to kept-set size.                 (5.1)
```

Statement (5.1) is not proved here.  It is stronger than associativity of an
unmarked bar construction: the coordinate marks and their exterior
cross-effects must survive, and the induced maps must be partial inverses,
not merely quasi-isomorphisms after forgetting the state filtration.  It is
nevertheless a materially new mechanism rather than a renaming of OP: all
objects, local differentials, lift ambiguities, and the source-insertion
comparison are now fixed by AR data.  Only the marked filtered comparison
lemma remains.

## Proposed ledger changes

1. Add a proved/agent claim that Scheuer's connecting map restricted along
   `p_X` factors through the simple top `S_X`, while its kernel canonically
   produces the radical lift transformation (0.1), with the dual statement
   for coextensions.
2. Correct O12's next discriminator: do not use the connecting morphism as a
   scalar on a terminal radical factor.  Use the quotient lift (0.1) and
   totalize its mesh ambiguity with the bar differential.
3. Record Bretscher--Gabriel standardness and Iyama's Radical Layers Theorem
   as checked literature inputs for the representation-directed mesh-ladder
   route.
4. Replace the generic-coefficient gate by the marked mesh--bar comparison
   lemma (5.1), retaining crossing, hereditary D5, and the commutative square
   only as adversarial controls.
