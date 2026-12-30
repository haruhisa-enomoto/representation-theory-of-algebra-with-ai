# An actual full-coefficient action on the stretched witness

Date: 2026-10-10T06:12:17+09:00
Agent: /root (recording)
Constructing agent: /root/regular_ext_construction
Status: proved/agent; not independently audited or owner-checked.
No computations or data files.

## 1. The finite kernel tested

Let W be the indecomposable stretched complex

    V --b1--> U --x22--> U --a1--> V

from the [stretched witness construction](2026-10-10-061217-stretched-zero-class-witness-and-projector-cone-obstruction.md), in degrees-3,-2,-1,0.
Keep the full dg algebra End_dg(W), including its actual differential
and negative chain degrees. The closed degree-minus-one map h with
only component

    h:W^-1=U→W^-2=U, h=x22

is nonzero in cohomology. Choose the closed degree-zero map r whose
only component is x11 on W^-2=U. Both commute with the differential
in the required graded sense; r²=h²=rh=hr=0 strictly.

On the free mixed source E,F define the actual enhanced functor H by

    H(E)=W, H(F)=W[-1],
    H(β1)=Id_W, H(β2)=r,
    H(α1)=h, H(α2)=h.                                   (1.1)

Here βi has degree1 from W to W[-1], so its coefficient is an ordinary
degree-zero endomorphism of W; αi has degree0, so its coefficient is
a degree-minus-one endomorphism. All four maps in (1.1) are retained
as actual chain maps. There are no composable nonidentity source
arrows, so these data require no further relations. They define a
perfect kernel: its two image objects are perfect, and the finite
free source is smooth. The action is zero on K0 because [W]=0.

This is a new test using the negative-degree action in the whole
stretched coefficient. It is not a pair of independent exceptional
projector kernels, and it does not replace that coefficient by its
cohomology. The following calculation actually covers arbitrary
closed r,h1,h2 in place of the choices in (1.1).

## 2. The exact eight-cell model

In the mixed presentation, the ordinary U is the twisted complex

    U=Tw(E⊕F1⊕F2,d=(β1,β2)),

where the two F copies are distinguished. The ordinary arrows are

    b_j:F→U, inclusion into F_j;
    a_i:U→F, α_i on the E component and zero on F1,F2.

The relations a_i b_j=0 hold strictly and x22=b2 a2. These are the
actual tilting-model maps, so substituting them into the four-term
complex preserves the middle quadratic map and its homotopies.

More generally put X=H(E), identify H(F)=X[-1] using H(β1), and
write H(β2)=r and H(αi)=hi. The eight cells of H(W) are

    E2: X[2], E1: X[1],
    F3: X[2],
    F1,2: X[1], F2,2: X[1],
    F1,1: X, F2,1: X,
    F0: X[-1].

The second index records the two U occurrences. Internal β1 maps
E2→F1,2 and E1→F1,1 are identities in the shifted sense. The other
maps are

    E2→F2,2: r; E1→F2,1: r;
    F3→F1,2: Id;
    E2→F2,1: h2;
    E1→F0: h1.                                          (2.1)

All are total degree1, using the listed shifts. This is the full
finite twisted complex, including the image of x22.

Cancel the two identity pairs E1→F1,1 and E2→F1,2. The first pair
has no other incoming arrow, so its outgoing h1 disappears. The
second has the incoming identity from F3, which creates the two
induced maps -r and -h2 from F3. Up to harmless sign changes on
the remaining cells, the exact result is

    H(W) ≅ X[-1] ⊕ Cone((r,h2):X[1]→X[1]⊕X).             (2.2)

The displayed cancellation takes place on the actual chain matrices;
it does not infer a decomposition by discarding null-homotopic maps.
In particular h2 survives in the remaining cone.

If X≠0, the second summand in (2.2) is nonzero. Otherwise its defining
map would identify X[1] with X[1]⊕X, impossible in a Hom-finite
Krull--Schmidt category. For example total RHom from E⊕F would have
to equal twice its own positive finite dimension. Thus (2.2) is a
decomposition into two nonzero objects. It cannot be a shift of the
indecomposable W.

## 3. Exact scope, including iterations and the other unit arrow

The calculation used only that H(β1) is invertible; any equivalence
chosen to identify H(F) with H(E)[-1] gives the same derived conclusion.
It applies to ANY enhanced exact functor on this source with that
property. If H(E)=0, then H(F)=0 and H=0. Otherwise H(W) is
decomposable by (2.2).

For every p≥1, H^p still sends β1 to an isomorphism. If H^p W were
a shift of W, H^p would be nonzero, and (2.2), applied to H^p,
would give the same contradiction. Thus the actual kernel (1.1),
and every kernel making β1 invertible, has no positive shifted period
on this W. No K0 hypothesis is needed for this particular statement.

The other unit chart has an even shorter exact result. If H(β2)
is invertible, identify H(F)=X[-1], call H(β1)=r, and use the same
eight cells. Cancel E1→F2,1 first. The middle h2 creates the induced
maps -r h2 and -h1 h2 out of E2. Then cancel E2→F2,2, whose target
has no other incoming map, so these induced maps disappear. Finally
cancel the remaining external identity F3→F1,2. The two surviving
cells are F1,1=X and F0=X[-1], with zero connecting map:

    H(W)≅X⊕X[-1].                                       (3.1)

Hence this chart and all its positive iterates are excluded too.
The cancellation explicitly retains the intermediate products before
they disappear; no assumption that those products vanish is required.

This completes one materially different finite kernel test on the new
witness. A general zero-K0 return on W remains open: both β-images
must now be noninvertible. The full stretched coefficient, its
negative map h, and the opposite-endpoint ordinary arrow pattern are
preserved for such a future construction. No ordinary GSC candidate
or periodic witness has been produced here.

## Canonical implications

Any ambient return making either beta arrow invertible excludes every
shifted period on W. The [formal coefficient theorem](2026-10-10-061217-stretched-coefficient-is-formal-square-zero.md)
separately closes all returns through thick(W), including noninvertible
beta images. A remaining ambient construction must escape that category
and keep both beta images noninvertible.
