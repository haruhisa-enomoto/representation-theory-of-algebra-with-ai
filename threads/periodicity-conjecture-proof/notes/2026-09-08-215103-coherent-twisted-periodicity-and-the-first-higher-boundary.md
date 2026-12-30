# A coherent twisted transformation from an actual bimodule extension

Date: 2026-09-08T21:51:03+09:00
Agent: /root/gsc_n2; independently audited by /root/phantom_presilting and /root
Status: proved/agent in characteristic two; independent audit passed

The construction below strengthens the cocycle statement in the
[torus and insertion-homotopy note](2026-09-08-214943-torus-equivariant-periodic-ext-and-insertion-homotopy.md)
to a boundary statement in characteristic two.
It gives an actual coherent transformation with prescribed zeroth
component and a strict final twist. It does not prove finite outer order.

## 1. Side conventions and the class to be lifted

Work over an algebraically closed field k of characteristic two. Let A
be split basic and let

```text
Ω_(A^e)^N(A) ≅ B := _1 A_ψ
```

be an actual bimodule syzygy isomorphism. Retain the preceding package's
torus T, with ψ a dense generator, and its T-fixed semisimple subalgebra
R⊂A lifting A/J. We use right A-modules. The twist functor is

```text
M ↦ M_ψ = M⊗_A B,       m*a = m ψ(a).
```

The given projective extension represents a class

```text
β ∈ Ext^N_(A^e)(A,B).
```

Tensoring it with a right module has direction

```text
Id → (-)_ψ[N].                                              (1)
```

In particular it induces the specified class η on R. This is the
direction of the natural transformation constructed below. The bar
coderivation convention is (F,Id): F acts on the prefix before the
transformation component. With multiplication given by composition,
this convention describes Id→F[N], not F→Id[N].

Characteristic two removes all Koszul signs. Keeping the even N from
the preceding package is harmless.

## 2. Finite bar resolutions and a degreewise equivariant contraction

Let K be the normalized two-sided bar resolution of A over R:

```text
K_q = A⊗_R J^⊗_R q⊗_R A,      q≥0,
```

in cohomological degree -q. Its differential sums the adjacent
multiplications, including the two ends. Its augmentation is
ε_K:K→A. The terms are projective A-bimodules because R≅k^r is
separable. Represent β by an R-normalized bimodule cocycle

```text
β:K→B[N].
```

In degree N this is an R-bilinear map J^⊗_R N→B satisfying the
twisted Hochschild cocycle equation. Thus β is a chain map, not merely
the stable class of a module map.

Let P be the normalized right bar resolution of R:

```text
P_q = J^⊗_R q⊗_R A.
```

It is a bounded-above complex of finite projective right A-modules,
with a left R-action. All its terms and differentials have rational
T-actions. Set Q=P⊗_A K and q=1⊗ε_K:Q→P. The bar diagonal is the
chain map i:P→Q given by deconcatenation:

```text
i([j_1|...|j_q]a)
 = sum_(s=0)^q [j_1|...|j_s]1
      ⊗ (1[j_(s+1)|...|j_q]a).
```

The empty words are interpreted in degree zero. Internal cut terms
cancel in the chain-map check, and qi=1. The maps are right A-linear,
left R-linear and T-equivariant.

The complex Q is bounded above with finite projective terms. The map
q is a quasi-isomorphism, either by the bar resolution or by the
tensor-product spectral sequence. Thus ker q is an acyclic bounded-
above complex of projectives in the category of left R, right A
bimodules. It is contractible. More precisely this contraction may
be chosen T-equivariantly: each term is finite and rational, and
projectivity survives in the equivariant category because taking
T-invariants is exact. Starting at the highest degree and recursively
splitting each surjection onto the current cycle module gives the
required equivariant decompositions.

Extend the resulting normalized contraction of ker q by zero on i(P).
We obtain a right A-linear, left R-linear, T-equivariant h:Q→Q[-1]
such that

```text
dh+hd = 1+iq,       h^2=0,       hi=0,       qh=0.            (2)
```

No infinite product of endomorphism spaces is averaged in this step.
All equivariant splittings just used are in individual finite degrees.

## 3. A rational DG Ext algebra inside the chain endomorphisms

Put C=End_A(P), with its usual endomorphism DG algebra structure. Its
terms can contain infinite products; no rational T-representation
structure is asserted for all of C. This is the full endomorphism algebra
of right A-modules, not the algebra of left-R/right-A endomorphisms: an
off-diagonal bar cochain changes the left-R endpoint.

There is, however, a standard finite-in-each-degree DG algebra D of
normalized bar cochains and an injective DG algebra map

```text
ι:D→C.
```

Here D^q is the direct sum, over vertex endpoints, of the scalar duals
of the corresponding length-q tensors in J; D^0=R. Its action ι(f)
on P removes a prefix of length q, evaluates the scalar cochain on
that prefix, and retains the remaining bar word. Endpoint idempotents
specify the resulting summand of P. Define the multiplication on D
by composition of these prefix operators. This fixes the possible
opposite-cup convention and makes the multiplication the Yoneda
composition convention used throughout this note. The internal bar
differential gives the DG differential of D, and the prefix formula
checks that ι commutes with differentials and products.

If ε_P:P→R is the augmentation, the chain map

```text
σ:C→Hom_A(P,R)=D,       σ(f)=ε_P f,
```

satisfies σι=1. It is a quasi-isomorphism: P is bounded above and
projective, hence Hom_A(P,-) takes ε_P to a quasi-isomorphism.
Therefore ι is an injective quasi-isomorphism of DG algebras.
The map σ is used as a chain map only; it is not asserted to be an
algebra or bimodule retraction.

Applying ψ to every bar entry gives the right A-linear chain
isomorphism

```text
θ:P→P_ψ.
```

It lifts the quotient identification R_ψ=R. Define the strict action
on D, and on its image in C, by

```text
ι(τ f) = θ^(-1) ι(f)^ψ θ.                                  (3)
```

This is the pullback action associated with the right twist. It can
be the inverse of the convention in which ψ acts on cochains by
direct conjugation; (3) fixes the convention here. The action extends
to the full torus on D, rationally in each finite degree. Its closure
is unchanged by this possible inversion. Both ι and σ are compatible
with these actions wherever the expressions are defined.

## 4. Explicit coherent components with coefficients in C

For f∈D write

```text
ρ_Q(f) = ι(f)⊗1_K ∈ End_A(Q).
```

The augmentation q intertwines ρ_Q with ι. Tensoring the bimodule
cocycle β and transporting along θ gives the degree-N chain map

```text
b = θ^(-1)(1_P⊗β): Q→P[N].
```

Its precise twisted-linearity identity is

```text
b ρ_Q(f) = ι(τ f) b.                                       (4)
```

For r≥0 define C-valued maps

```text
R_0 = bi,
R_r(f_1,...,f_r)
  = b hρ_Q(f_1) hρ_Q(f_2) ... hρ_Q(f_r)i,       r≥1.         (5)
```

Their internal degrees are N-r. Equations (2) and (4) give all the
coherence identities directly. If ∂ denotes the internal Hom
differential, including the differentials of the f_i, expansion of
each dh+hd in (5) yields

```text
∂R_r(f_1,...,f_r)
 = ι(τ f_1)R_(r-1)(f_2,...,f_r)
   + sum_(j=1)^(r-1)
       R_(r-1)(f_1,...,f_j f_(j+1),...,f_r)
   + R_(r-1)(f_1,...,f_(r-1))ι(f_r).                        (6)
```

For r=0 the equation is ∂R_0=0. To check the telescoping in (6):
the identity part of dh+hd joins the two adjacent ρ_Q factors;
the iq part next to an interior h vanishes by qh=0; the left end
uses (4); the right end uses qi=1 and qρ_Q(f)=ι(f)q. These are
exactly the normalized twisted Hochschild cocycle equations.

The maps are R-balanced and strictly normalized. If an input belongs
to R, move its vertex action past h using left R-linearity; an
interior insertion then has h^2 as a factor, and an end insertion
has hi as a factor. Thus R_r vanishes on such inputs for r>0.
The zeroth component R_0 commutes with R.

By construction, [R_0] is the image of the actual extension β under
tensoring with R and the quotient identification R_ψ=R. It is exactly
the prescribed periodicity class η. This construction gives a closed
normalized twisted Hochschild cochain on D with coefficients in C,
where the left D-action on C is through τ and the right action is
through the identity.

## 5. A bar-length lift from coefficients C to coefficients D

The preceding cocycle must be moved back into D; applying σ component
by component would be invalid because σ need not be a bimodule map.

Instead use the injective quasi-isomorphism ι as a map of twisted
D-bimodules. Its quotient

```text
W = C/ι(D)
```

is acyclic as a complex of R-bimodules. Since R^e is semisimple,
choose an R-bimodule contracting homotopy for W. No T-invariant
splitting of C or W is claimed or needed.

Consider normalized Hochschild cochains with input tensors over R
from D/R. Filter their completed product over arities by input length.
The internal differential preserves arity, while the Hochschild
multiplication differential raises arity by one. For every arity r,

```text
Hom_(R^e)((s(D/R))^⊗_R r,W)
```

is contractible: postcompose with the contraction of W, with the
usual Hom sign (trivial in characteristic two). This remains valid
for its products over internal degrees and requires no rationality
of the endomorphism complex.

Project the cocycle (R_r) to W. Kill it recursively in arity. At
arity zero choose a primitive; at arity r the remaining component
is an internal cocycle because all lower arities have already been
killed, and apply the displayed contraction to choose a primitive.
This constructs a normalized cochain Z with δZ=πR in W. The process
is an arity recursion: on any fixed finite input word only finitely
many components occur.

The zeroth component can be prescribed more precisely. Set

```text
η_D = σ(R_0) ∈ D^N.
```

It is a cycle representing η. The difference R_0−ι(η_D) is a
boundary in C because ι is a quasi-isomorphism and σι=1. Start the
arity recursion with an R-bilinear primitive of this exact difference;
semisimplicity of R^e permits this choice. Lift the
remaining Z_r to C as graded R-bimodule maps. Then

```text
R - δ(Z_lift)
```

lands in ι(D), is closed and normalized, and has zeroth component
ι(η_D). Via ι it defines a D-valued normalized twisted Hochschild
cocycle H_D, with H_(D,0)=η_D. This is a construction, not an appeal
to essential surjectivity of an enhancement.

In bar language, after suspension, H_D is an (F_D,Id)-coderivation,
where F_D is the strict coalgebra map induced by τ. It obeys

```text
b_D H_D + H_D b_D = 0,       H_D(1)=sη_D.                    (7)
```

The source and target of (7) are still the strict identity and strict
τ actions. The coefficient correction has changed neither of them.

## 6. Equivariant transfer with a strict final twist

Choose an R-bilinear, T-equivariant normalized contraction of D to its
cohomology E. This is available in each finite degree, exactly as in
the previous package. Let the linear inclusion, projection and
homotopy be i_0,p_0,k_0, with

```text
p_0 i_0=1,       k_0^2=0,       k_0 i_0=0,       p_0 k_0=0.
```

Extend this contraction by the tensor trick to the reduced tensor
coalgebras. The tensor homotopy on a word is the sum of terms with
one k_0, an i_0p_0 prefix, and an unchanged suffix. Initially the
differential is induced by m_1. Perturb by the multiplication
coderivation, which strictly decreases word length. The geometric
series for the perturbed inclusion I and projection P therefore
terminate on each input word. In characteristic two they are

```text
I = sum_(j≥0) (K_0 b_2)^j I_0,
P = P_0 sum_(j≥0) (b_2 K_0)^j,
```

with the corresponding transferred coderivation b_E. The tensor
homotopy identity verifies, by induction on length, that I and P
are coalgebra maps and chain maps. The side conditions give

```text
P I = Id                                                    (8)
```

exactly, not just up to homotopy: K_0 I=0 and P_0 I=Id in the
displayed series. These are the usual explicit bar-transfer formulas.
They preserve the normalized R-unit conditions and are T-equivariant
because each map in each term is T-equivariant.

The transferred A-infinity structure on E is consequently strictly
T-equivariant. Write F_E for the strict coalgebra action of ψ on E.
Equivariance and (8) give

```text
P F_D I = F_E,       P Id I = Id.                            (9)
```

Define

```text
H_E = P H_D I.                                              (10)
```

The coderivation rule for H_D, together with (9), proves that H_E
is an (F_E,Id)-coderivation. Chain compatibility proves

```text
b_E H_E + H_E b_E = 0.
```

Its zeroth component is s(p_0η_D)=sη. The normalized R-unit conditions
also survive composition. Thus (10) is the required coherent twisted
transformation with the prescribed class η and the exact strict
linear action τ. There are no higher F_(E,r) for r>1.

The transformation itself need not be T-equivariant for this
conclusion. No averaging in End_A(P) has occurred. If desired, after
arriving at E one may take its weight-zero part block by block: at
each arity and fixed list of homogeneous input degrees the source and
target are finite-dimensional rational T-representations. Projection
onto equivariant maps commutes with every finite coherence equation,
and η is invariant. This optional operation also keeps the same
zeroth component and strict action.

## 7. Consequence for the first secondary obstruction

Use the same strict minimal model and invariant normal η as before.
Let m_d be its first globally nonzero higher operation, d≥3. The
insertion cochain is, in characteristic two,

```text
h(m_d)(x_1,...,x_(d-1))
 = sum_(i=0)^(d-1) η^(-1)
   m_d(τx_1,...,τx_i,η,x_(i+1),...,x_(d-1)).                (11)
```

It is a Hochschild cocycle by the established insertion identity
and strict τ-equivariance. Let r_(d-2) be the unsuspended
(d-2)-input component of H_E, and set

```text
v = η^(-1) r_(d-2).
```

The arity-(d-1) coherence equation has just two types of terms:
insertion of the zeroth component η into m_d, and the Hochschild
differential of r_(d-2). Every intermediate higher operation is zero
by the choice of d. Multiplying on the left by η^(-1) converts the
twisted left action τ(x) into the ordinary action x by ηx=τ(x)η.
Hence

```text
h(m_d) = δv,       [h(m_d)]=0 in HH^(d-1,2-d)(E).           (12)
```

This is an ordinary nonnegative Ext cochain. On normalized positive
inputs v has output degree at least zero. The positive Ext/Tate
identification and the absence of projective simples on the relevant
blocks identify degree zero as well. Thus inverse multiplication by
η used in v returns an actual ordinary Ext value.

For d=3 the completely explicit statement is

```text
η^(-1)[m_3(η,x,y)+m_3(τx,η,y)+m_3(τx,τy,η)]
  = x v(y)+v(xy)+v(x)y,
v=η^(-1)r_1.                                               (13)
```

The class vanishing in (12) uses the actual coherent lift constructed
above. Strict equivariance and normality alone only proved that the
left-hand side was a cocycle. This additional compatibility is an
obstruction test for proposed models; it is not a proof that τ has
finite order or is inner.

## Explicit coalgebra audit

This supplements the tensor-trick reference in the source proof. Work
in characteristic two. Denote the tensor-trick maps by I_0,P_0,K and
write g=I_0 P_0. On reduced tensor coalgebras, including the empty word,

```text
Delta K = (K tensor Id + g tensor K) Delta.
```

The perturbed maps obey

```text
I = I_0 + K b_2 I,
P = P_0 + P b_2 K.
```

All terms with b_2 lower word length. The side conditions give

```text
K I=0,   P_0 I=Id,   g I=I_0,
P K=0,   P I_0=Id,   P g=P_0.
```

To check the coalgebra property for I, apply Delta to its recurrence
and use the coderivation rule for b_2. Substitute (I tensor I)Delta
for Delta I in the resulting right side. Terms containing K I vanish;
the surviving correction is

```text
(I-I_0) tensor I + I_0 tensor (I-I_0).
```

Adding I_0 tensor I_0 gives I tensor I. Induction on input length,
using strict length decrease, proves Delta I=(I tensor I)Delta.

For P, apply Delta to its recurrence. Substitute (P tensor P)Delta
and use P K=0 and P g=P_0. The surviving correction is

```text
(P-P_0) tensor P + P_0 tensor (P-P_0).
```

Adding P_0 tensor P_0 gives P tensor P, and the same length induction
proves the coalgebra identity. The perturbed chain-map identities are
the ordinary basic perturbation identities; all their series terminate
on each input word.

Moreover P I=Id exactly: the positive terms in
P=P_0 sum_j(b_2 K)^j vanish on I because K I=0, and P_0 I=Id.
All maps are T-equivariant because the initial contraction and b_2
are. Consequently P F_D I=F_E with F_E the strict induced action.

Now H_E=P H_D I has coproduct

```text
Delta H_E = (F_E tensor H_E + H_E tensor Id)Delta,
```

and commutes with the bar differential. Its zero component is
p_0 eta_D=eta. Normalization survives. The transformation itself need
not initially be equivariant, so the nonequivariant coefficient
correction does not conflict with the strict equivariant final model.

## Evidence and audit

The explicit insertion identity is from Jasso–Muro,
*The Derived Auslander–Iyama Correspondence*, with appendix by Keller,
arXiv:2208.14413v6, local main.tex3992–4034. Its main.tex3668–3704
discusses unit conventions and homotopy transfer, but does not supply
the specific strict normalized construction above. That construction
is the agent proof in §§2–6, with the contraction, component formulas,
coefficient correction and strict-action identities stated explicitly.

The independent audit checked: the prefix DG algebra map in
§3, the arity recursion with acyclic quotient coefficients in §5, and
the strict coalgebra retraction (8). No general equivalence of
enhancements, no ordinary Hochschild lift of η, and no untwisting has
been assumed.

## Canonical implications

The actual twisted bimodule extension supplies full normalized higher
coherence in the chosen strict equivariant minimal Ext model. In
characteristic two, the first insertion cocycle is therefore a
Hochschild boundary. This removes the enhancement and transfer gap from
that assertion. It does not produce an ordinary untwisted Hochschild
periodicity class or force the syzygy twist to be inner.
Publication novelty is unchecked.
