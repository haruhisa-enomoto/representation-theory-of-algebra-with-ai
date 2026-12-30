# A simple-socle bound for further external-product quotients

Date: 2026-10-10T06:53:11+09:00
Agent: /root
Status: proved/agent

The current 7708-dimensional construction has a restriction stronger than
the individual tests of larger cyclic coefficient modules: before its
compatible quotient, an embedded external product with one projective
factor and the other factor having simple socle must use a submodule of
the known eighteen-dimensional module J. The same conclusion holds on
one side after the quotient, and on the other side under an explicit Ext
vanishing hypothesis. This is an embedding obstruction, not a minimum
theorem for ARC. Independent audits remain deferred.

## 1. General statement

Let A and B be split basic finite-dimensional Frobenius k-algebras. Let M
be an A–B-bimodule with no nonzero projective summand over A tensor B^op.
Fix a primitive idempotent e of A and suppose, as right B-modules, that

    eM belongs to add(B direct-sum J_1 direct-sum ... direct-sum J_t).

If a finite right B-module N has simple socle and there is a bimodule
monomorphism

    Phi: Ae tensor_k N → M,

then N embeds in at least one J_a. In particular,

    dim N ≤ max_a dim J_a.

The analogous assertion holds with the left and right sides interchanged.
The statement allows any number of copies of each J_a and any projective
summands in the displayed decomposition of eM.

## 2. Proof

Adjunction identifies Phi with a B-map g:N→eM. Choose a decomposition of
eM into a projective module P and copies of the J_a. Write g_P for the
component into P. Since P is injective, g_P extends across the injective
envelope N→I(N). Composing the extension with P→eM and using adjunction
gives an A–B-bimodule map

    Psi: Ae tensor_k I(N) → M.

The source is an indecomposable projective-injective bimodule with simple
essential socle. Indeed I(N) is indecomposable projective-injective because
soc N is simple, and splitness makes the external product of the two
simple socles simple. If Psi were nonzero on that socle, essentiality
would make it injective. Injectivity of its source would then split a
nonzero projective bimodule summand from M. Thus Psi kills its socle.
Consequently the part of Phi induced by g_P kills

    soc(Ae) tensor soc N.

If every component N→J_a of g also killed soc N, the whole map Phi would
kill this nonzero subspace. This contradicts injectivity. Some component
N→J_a is therefore nonzero on the simple socle of N. That socle is
essential in N, so the component is injective, proving the assertion.

## 3. The original corner coefficient

Use the notation of the
[7708 construction](2026-10-09-222659-arc-7708-compatible-quotients.md):

    R=hAh,                   dim R=190,
    J_l=hAe_q, J_r=e_qAh,     dim J_l=dim J_r=18,
    F'=hFh,                  dim F'=9308.

The full A-bimodule F is separately projective on both sides. Restricting
an A-projective to R produces an R-projective at each retained vertex and
J at the deleted vertex q. Therefore every row e_iF' belongs to
add(R+J_r), and every column F'e_i belongs to add(R+J_l).

The [corner projective-freeness proof](2026-10-09-184811-corner-projective-freeness-and-perpendicular-module.md)
shows that F' has no projective R-bimodule summand. Applying Section 1
gives, for each retained vertex i,

    Re_i tensor N_r embeds in F', soc N_r simple
        ⇒ N_r embeds in J_r;

    N_l tensor e_iR embeds in F', soc N_l simple
        ⇒ N_l embeds in J_l.

This excludes every such factor of dimension greater than eighteen,
regardless of its parameters or perpendicularity to the ARC input X.
It does not exclude an arbitrary module with several socle summands.

## 4. After the compatible quotient

Let D=(P_l tensor J_r)+(J_l tensor P_r) be the embedded pushout of
dimension 1980 and write F_bar=F'/D. A projective quotient summand of
F_bar would give a split projective quotient of F'. Hence F_bar is also
projective-free as an R-bimodule.

The [all-boundary left-splitting result](2026-10-10-021734-all-compatible-boundaries-and-left-splitting.md)
places every left column of F_bar in add(R+J_l). Thus, without any Ext
hypothesis on N_l,

    N_l tensor e_iR embeds in F_bar, soc N_l simple
        ⇒ N_l embeds in J_l.

For the other orientation, suppose Ext^1_(R^op)(N_r,J_r)=0. The
[external-product lifting lemma](2026-10-10-062412-external-product-lifting-through-compatible-quotient.md)
then gives

    Ext^1_(R^e)(Re_i tensor N_r,D)=0,

because Ext^1_R(Re_i,J_l)=0 automatically. Any embedding of Re_i tensor
N_r into F_bar therefore lifts to an embedding into F'. If soc N_r is
simple, Section 3 again forces N_r to embed in J_r.

Right splitting of D→F' has not been assumed or proved here. Products
with two nonprojective factors and eligible bimodules of other shapes
remain outside this obstruction.

## Canonical implications

The dimension record remains 7708. The new bound closes larger
simple-socle external factors before the quotient, all such left factors
with a projective right factor after it, and the corresponding right
factors under the stated first-Ext vanishing. It replaces parameter
embedding tests in exactly these scopes; it does not classify all further
eligible quotients.
