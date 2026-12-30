Date: 2026-07-19T10:06:38+09:00
Agent: codex
Type: synthesis

# Systematic notation audit and recommendations for the representation-directed manuscript

## Scope and conclusion

This is an editorial audit of the notation in
`representation-directed-graded-op-categorical-proof.tex`.  It does not
change the proof or assess its mathematical correctness.

The main conclusion is that the manuscript should not give a separate name to
the ambient module category and should not introduce a ground-set symbol
`\Omega`.  In the representation-theoretic parts, the standard and clearest
notation is simply

```tex
\mod\Lambda, \qquad \ind\Lambda=\{X_1,\ldots,X_N\}.
```

Here `\ind\Lambda` should be declared once to mean a fixed representative set
of indecomposable objects of `\mod\Lambda`, and `X_1,\ldots,X_N` should be
declared to be a Hom-compatible ordering of that set.  There is no gain from
writing `\mathcal M=\mod\Lambda`, `\mathcal C=\mod\Lambda`, or
`\Omega=\ind(\mod\Lambda)`.

The present notation accumulated during a proof-audit phase and now has three
systematic problems:

1. Several symbols name familiar objects which are shorter and more
   recognizable in their standard notation (`\mathcal C` for `\mod A` and
   `\Omega` for `\ind A`).
2. Some letters have several unrelated roles (`A,B,C,Q,D,E,T,\sigma`).
3. A few important maps are shown only through opaque names (`\kappa_D`),
   while several temporary objects receive names which are used only in one
   paragraph (`T_D,\Gamma_D,e_i,D(u)`).

I recommend a notation pass before further detailed proofreading.  It should
be a controlled replacement, not an attempt to invent new notation for every
phrase.

## Literature practice checked

The recommendation is consistent across the sources most directly relevant
to this manuscript.

- Enomoto, *Rigid modules and ICE-closed subcategories*, writes
  `\mod\Lambda` directly, uses calligraphic letters for actual subcategories,
  and uses `\add`, `\Fac`, and `\Sub` in their usual senses
  (`references/items/papers/enomoto-rigid-modules-and-ice-closed/source/main.tex:319-419`).
- Enomoto--Sakai, *ICE-closed subcategories and wide tau-tilting modules*,
  similarly writes `\mod\Lambda` and `\proj\Lambda` directly and abbreviates
  collections of subcategories as `\tors\Lambda`, `\torf\Lambda`, and
  `\ice\Lambda` rather than naming the ambient category
  (`references/items/papers/enomoto-sakai-ice-closed-wide-tau-tilting/source/main.tex:936-940`).
  It writes the trace as `\tr_U(M)`
  (`references/items/papers/enomoto-sakai-ice-closed-wide-tau-tilting/source/main.tex:1227-1237`).
- Enomoto, *Classifications of exact structures and CM-finite algebras*, uses
  `K_0(\mathcal E)` for the Grothendieck group of an exact category and
  `\ind\mathcal E` for the indecomposable isomorphism classes; it does not
  insert a separate ground-set letter
  (`references/items/papers/enomoto-classifications-of-exact-structures-and-cm-finite-algebras/source/main.tex:1286-1300`).
- Iyama, *Rejective subcategories of artin algebras and orders*, uses
  calligraphic letters for an abstract category and its subcategories, writes
  ideal factors as `\mathcal C/[\mathcal C']`, and uses the standard right
  adjoint/counit language.  Its `\theta` notation for the middle term of a
  right Auslander--Reiten mesh also supports retaining that symbol when it is
  used consistently.
- Oppermann--Reiten--Thomas, *Quotient closed subcategories of quiver
  representations*, writes `\mod kQ` directly and calls a genuine
  quotient-closed subcategory `\mathcal A`; it does not name the ambient
  module category or its indecomposable ground set
  (`references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex:264-293`).
- Armstrong, *The Sorting Order on a Coxeter Group*, uses `\omega` for the
  fixed sorting word, `\omega`-`\operatorname{sort}` for the lexicographically
  first reduced subword, and `I(\alpha)` for the position set of a subword
  (`references/items/papers/armstrong-the-sorting-order-on-a-coxeter-group/source/sorting_JCTA.tex:66,316-336,478`).
- Campanini--Fedele--Yildirim, *Lattices of pretorsion classes*, writes
  `\mod A` directly and denotes the pretorsion and pretorsion-free lattices
  by `\mathcal L_t(A)` and `\mathcal L_{tf}(A)`.  Those symbols are available,
  but they are not sufficiently universal to force their use here, and they
  hide the quotient/submodule distinction which this paper wants to display.

Thus the owner's objection to `\mathcal M` (or the present `\mathcal C`) and
`\Omega` is supported by the literature rather than being merely a personal
preference.

## Rules for the notation pass

I suggest applying the following rules throughout.

1. **Do not name standard ambient objects.**  Write `\mod\Lambda`,
   `\ind\Lambda`, and `K_0(\mod\Lambda)` directly.
2. **Name a construction only if it is mathematically new and recurring.**
   A symbol is justified if it occurs in a main statement, is used across
   sections, or is one of two maps being compared.  An object used in one
   proof paragraph should normally be defined locally and then allowed to
   disappear.
3. **Use one glyph for one role.**  In particular, do not use `Q` at once for
   a quiver, a Coxeter word, the quotient-closed polynomial, and
   quotient-lattice operations.
4. **Prefer semantic expressions to arbitrary category letters.**  For
   example, `\add X_{D^c}` tells the reader what the subcategory is, whereas
   `\mathcal B_D` has to be memorized.
5. **Do not replace precise notation by prose.**  Important recurring objects
   such as the occurrence coefficients and the two linear update operators
   should have notation.  The aim is to remove redundant names, not to make
   definitions verbal.
6. **Use literature notation where it identifies a known construction.**
   In particular, use Armstrong's `\omega` and `\omega`-sorting notation,
   and use `\operatorname{tr}` for trace.

## Recommended coherent notation

### Ambient algebra, indecomposables, and subsets

Use `\Lambda` for the arbitrary algebra.  Reserve `A,B,C` for neither
categories nor the running examples.  Write

```tex
\ind\Lambda=\{X_1,\ldots,X_N\}, \qquad [N]=\{1,\ldots,N\},
```

where the list is explicitly declared Hom-compatible.  For `I\subseteq[N]`,
put

```tex
X_I:=\bigoplus_{i\in I}X_i,
```

with `X_\varnothing=0`, and let `I^c=[N]\setminus I`.  Then the additive
subcategory obtained by omitting the positions in `D` is simply

```tex
\add X_{D^c}.
```

This should replace `\mathcal B_D`.  It is both shorter conceptually and more
transparent: the reader sees immediately that `D` is the omitted set.

The actual ideal factor is new, recurrent, and worth naming.  I suggest

```tex
\mathcal F_D:=(\mod\Lambda)/[\add X_{D^c}],
\qquad q_D:\mod\Lambda\longrightarrow\mathcal F_D.
```

Here `\mathcal F` is mnemonic for *factor*.  Unlike a name for the ambient
module category, this abbreviation saves a genuinely long new expression and
is used in several different arguments.  The factor has indecomposable
objects `X_i`, `i\in D`, with their images under `q_D` understood.

For the running examples use descriptive subscripts, for example

```tex
\Lambda_{\mathrm{fork}},\qquad
\Lambda_{\mathrm{rad}},\qquad
\Lambda_{\mathrm{bd}},
```

and similarly `Q_{\mathrm{fork}}`, `Q_{\mathrm{rad}}`, and
`Q_{\mathrm{bd}}` for their ordinary quivers.  This removes the present
collision between the algebra `C` and the ambient category `\mathcal C`, as
well as the unnatural order `A,C,B` of the examples.

### Collections of closed subcategories

The collections themselves need names because they occur in the conjecture,
main theorem, polynomials, and lattice statements.  To match the owner's
existing notation `\tors\Lambda`, `\torf\Lambda`, and `\ice\Lambda`, use
lower-case operator names

```tex
\qcl\Lambda
\quad\text{and}\quad
\scl\Lambda
```

for the quotient-closed and submodule-closed additive subcategories,
respectively.  These are paper-specific abbreviations and must be defined
once.  They are preferable here to `\mathcal L_t(\Lambda)` and
`\mathcal L_{tf}(\Lambda)`, because the latter refer to pretorsion
terminology and do not visibly state which closure operation is used.

Keep `R_Q(\Lambda;q)` and `R_S(\Lambda;q)`.  These are the stated rank
polynomials of the conjecture, and changing them gives little benefit.  In a
sum over closed subcategories, use a neutral subcategory letter such as
`\mathcal U`, not `\mathcal E`, if `\mathcal E` is reserved for exact
categories later.

For the closure operator on subsets of `[N]`, do not reuse `\qcl` as though it
were the same kind of object as the lattice.  Write, for example,

```tex
\operatorname{cl}_{\mathrm q}(I)
```

for the least quotient-closed position set containing `I`.  Once a lattice is
fixed, its operations should simply be `\wedge`, `\vee`, and `\lessdot`.
The current `\wedge_Q`, `\vee_Q`, and `\lessdot_Q` are ambiguous because `Q`
already denotes quivers and Coxeter words.

### Abstract categories and functor categories

In statements that really hold for arbitrary additive categories, use

```tex
\mathcal U\hookrightarrow\mathcal A
```

for a full subcategory of an ambient category.  This is local abstract
notation, not a new name for `\mod\Lambda`.  `\mathcal U` signals
“subcategory” better than the present `\mathcal B`, while `\mathcal A` is a
standard ambient additive-category letter.  Reserve `\mathcal E` for an exact
category and `\mathcal T` for a tau-category only when those structures are
actually used.

The notation `\mod\mathcal A` for finitely presented contravariant functors
on `\mathcal A` is standard and should remain.  It must be defined once so
that the two meanings of `\mod`—modules over an algebra and category
modules—are explicit.

The following notation is standard or sufficiently transparent and should
remain:

- `\add`, `\Fac`, `\Sub`, `\ind`, `\proj`;
- `[M]_\oplus` for the class in `K_0^\oplus`;
- `\mathbf P_X=\mathcal A(-,X)` and its simple top `\mathbf S_X` (or the
  corresponding unbolded symbols, provided one choice is used consistently);
- `c_{\mathcal A}` for the Cartan map and
  `\chi_{\mathcal A}=c_{\mathcal A}^{-1}` for the Euler map;
- `\operatorname{res}` for restriction of functors;
- `r` for a right adjoint and `\varepsilon` for its counit;
- `q_D` for the ideal-quotient functor and `q_D^*` for precomposition;
- `\mathbb D=\Hom_k(-,k)` for vector-space duality.

Replace the current trace `t_{\mathcal B}(M)` by the standard

```tex
\operatorname{tr}_{\mathcal U}(M)
```

or `\tr_U(M)` when the subcategory is `\add U`.

The temporary additive generator `T_D`, algebra `\Gamma_D`, and primitive
idempotents `e_i` are used only to justify that the ideal factor is
Krull--Schmidt/equivalent to a projective category.  If that standard
argument is shortened, these symbols should disappear.  If the argument is
retained, they should remain local to that paragraph and should not enter the
global notation.

### Grothendieck groups and canonical operators

Keep exactly the present distinction

```tex
K_0^\oplus(\mathcal A) \qquad\text{and}\qquad K_0(\mathcal E).
```

The first is the Grothendieck group for the split exact structure; the second
is the Grothendieck group for the stated exact structure.  There is no reason
to reintroduce `G_0`.  Although `G_0` is standard in some algebraic-geometric
or projective-versus-all-modules conventions, it is not needed in this exact
category presentation and would force the reader to remember an unnecessary
typographical distinction.

Keep `\Phi_D`.  It is the central new restriction--defect isomorphism, occurs
throughout the proof, and has no standard inherited name.  Its source and
target should be written using the transparent retained subcategory:

```tex
\Phi_D:K_0^\oplus(\mod\Lambda)
 \longrightarrow
 K_0^\oplus(\add X_{D^c})
 \oplus\bigoplus_{d\in D}\mathbb Z[\mathbf S_{X_d}].
```

By contrast, `\kappa_D` hides a familiar composite and is not mnemonic.
Rename it

```tex
\chi_D^{\mathrm{amb}}
 :=K_0^\oplus(q_D)\,\chi_{\mod\Lambda}\,K_0(q_D^*).
```

Then the factor theorem has the immediately readable form

```tex
\chi_D^{\mathrm{amb}}=\chi_{\mathcal F_D}.
```

This directly expresses that the ambiently induced Euler operator agrees
with the intrinsic Euler operator of the factor.  It also answers the
owner's earlier concern that a matrix-like symbol was being displayed
without the underlying canonical operation.

Use one symbol for the Auslander--Reiten middle term.  The current manuscript
uses both `\theta X` and `\Theta X`.  Iyama's notation supports `\theta X`;
use it uniformly, including in the abstract right-mesh class.  The symbols
`\phi_X` for the mesh class and `\lambda` for a positive right-additive
function are harmless local notation.  Since `\phi_X` appears only in its
definition and criterion, it need not be promoted to the introduction or a
global notation list.

### Auslander--Reiten and Coxeter notation

Keep `\Delta` for the orbit graph and use `\Delta_\Lambda` only where several
algebras are simultaneously present.  The vertices can simply be described
as the tau-orbits in `\ind\Lambda`; introduce `\mathcal O_i` only in a local
argument that repeatedly refers to a specific orbit.

Replace the current Auslander--Reiten word `\mathcal R` and the generic word
`Q` by Armstrong-compatible notation:

```tex
\omega_\Lambda=s_{i_1}\cdots s_{i_N},
\qquad w_\Lambda=\langle\omega_\Lambda\rangle.
```

Use `\omega` for an arbitrary Coxeter word.  This frees `Q` for ordinary
quivers and preserves the visible connection with Armstrong's sorting
theory.  The selected-segment word `Q_D` should accordingly become
`\omega_D`; keep `\Delta_D` for its graph and `\pi_D` for the natural map
from a selected segment to its original tau-orbit.  The hatted graph, map,
and element in the reducedness proof are justified but strictly local:
`\widehat\Delta_D`, `\widehat\pi_D`, and `\widehat w_D` should not be used
outside that proof.

For the word Euler operator, keep the genuinely useful data but make the
names semantic:

```tex
p_\omega(q) = \text{the preceding occurrence of the label at }q,
```

and replace the opaque `\mathcal I_Q(q)` by, for example,

```tex
\operatorname{mid}_\omega(q),
```

the set of last neighboring occurrences in the relevant interval.  Then
write the occurrence Euler operator as `\chi_\omega`.  The free bases
`\{\sigma_q\}` and `\{x_q\}` are local to the definition and may remain;
their identifications with `[\mathbf S_{X_q}]` and `[X_q]_\oplus` immediately
explain their roles.  Do not later reuse `\sigma` for a swap of two positions;
call that transposition `s` or describe it without a name.

The root notation `\alpha_i` for simple roots, `\beta_q` for inversion roots,
and `w_q` for prefix products is standard and should remain.

### Sorting notation

The current `\operatorname{left}_Q(u)` is nonstandard and can be mistaken for
a left descent set.  Armstrong already supplies the relevant name.  For a
word `\omega`, write

```tex
\operatorname{sort}_\omega(u)
```

for the lexicographically first reduced subword representing `u`, and define

```tex
I_\omega(u):=I(\operatorname{sort}_\omega(u))
```

for its position set.  If a self-contained construction through all reduced
position sets is retained, `\operatorname{RedPos}_\omega(u)` may be used
locally inside that definition, but it need not become the principal
notation of the theorem.

The right-hand support is a dual construction, not a second Armstrong term.
Define it once by reversal:

```tex
I_\omega^{\mathrm R}(u)
 :=\{m+1-d\mid
 d\in I_{\omega^{\mathrm{rev}}}(u^{-1})\}.
```

This replaces both `\operatorname{right}_Q(u)` and the fixed-word macros
`\leftsupp`, `\rightsupp`.  The two classifications then read

```tex
\qcl\Lambda
 =\{\add X_{I_{\omega_\Lambda}(u)^c}\mid u\leq w_\Lambda\},

\scl\Lambda
 =\{\add X_{(I_{\omega_\Lambda}^{\mathrm R}(u))^c}
      \mid u\leq w_\Lambda\}.
```

Use Armstrong's `\leq_\omega` for sorting order and ordinary `\leq` (called
Bruhat order in the sentence) for Bruhat order.  This is clearer and closer
to the source than introducing `\preccurlyeq_\mathcal R`.  Keep
`\operatorname{int}_\omega` for the largest sorted set contained in a given
position set; “interior” is standard antimatroid/convex-geometry language and
the operator is genuinely used in the lattice formulas.

Delete the temporary alias

```tex
D(u):=\leftsupp(u).
```

The canonical notation `I_\omega(u)` is already short enough.

The current symbol

```tex
D_{\geq a}:=\{a\}\cup(D\cap\{a+1,\ldots,m\})
```

is actively misleading: standard reading suggests that it equals
`D\cap\{a,\ldots,m\}`, whereas the definition forcibly adjoins `a` even when
`a\notin D`.  Define only the ordinary tail

```tex
D_{>a}:=D\cap\{a+1,\ldots,m\}
```

if it is needed repeatedly, and write `\{a\}\cup D_{>a}` in the recognition
criterion.  The forced adjunction is then visible at every use.

Keep the occurrence coefficient

```tex
\mu_D^\omega(a,x).
```

It is a new, important, recursively defined integer and is used in both the
categorical and Coxeter arguments.  Its superscript should change from `Q`
to `\omega`, but the symbol itself is justified.

In the comparison of the two coordinate evolutions, notation is preferable
to repeated prose.  Replace the non-mnemonic update maps `T_t` and `P_t` by

```tex
R_t \quad\text{(reflection update)},
\qquad
E_t \quad\text{(occurrence--Euler update)}.
```

The local error coefficient `c_e` is clear and may remain.  “First sequence”
and “second sequence” should not be the only way the reader can identify
these maps.

## Symbol-by-symbol disposition

The table below covers the recurring named notation and the nontrivial local
notation; ordinary dummy indices and standard arrows are omitted.

| Current notation | Assessment | Recommendation |
|---|---|---|
| `A` (general algebra) | Standard in isolation, but collides with example `A` and abstract `\mathcal A` | Use `\Lambda` |
| example algebras `A,C,B` | Nonsemantic and presented out of alphabetic order | Use descriptive `\Lambda_{\mathrm{fork}},\Lambda_{\mathrm{rad}},\Lambda_{\mathrm{bd}}` |
| `\mathcal C=\mod A` | Redundant; collides with example `C` | Delete; always write `\mod\Lambda` |
| proposed `\mathcal M=\mod\Lambda` | Avoids one collision but remains redundant and nonstandard in this setting | Do not introduce |
| `\Omega=\ind(\mod A)` | Redundant ground-set name | Delete; define `\ind\Lambda` as a representative set |
| `N=|\Omega|` | Necessary size/rank parameter | Keep as `N=|\ind\Lambda|` |
| `X_1<\cdots<X_N` | Useful, but `<` can suggest an intrinsic order | Say “choose a Hom-compatible ordering `X_1,\ldots,X_N`”; use indices for order |
| `D\subseteq[N]` | Central and coherent as omitted positions | Keep |
| `\mathcal B_D` | Arbitrary letter, collision with example `B`, hides complement | Replace by `\add X_{D^c}` |
| `\mathcal C_D` | Worth naming, but its letter inherits the ambient-category collision | Replace by `\mathcal F_D=(\mod\Lambda)/[\add X_{D^c}]` |
| `\mathsf{QCl}(A),\mathsf{SCl}(A)` | Clear but typographically unlike the owner's `\tors,\ice` notation | Use defined operators `\qcl\Lambda,\scl\Lambda` |
| `R_Q,R_S` | Main conjectural invariants | Keep |
| `\mathcal A,\mathcal B` in abstract propositions | Conventional, but `\mathcal B` has no semantic role | Prefer `\mathcal U\subseteq\mathcal A` |
| `K_0^\oplus,K_0` | Clear split/exact distinction | Keep; do not use `G_0` |
| `[M]_\oplus` | Clear | Keep |
| `\mathbf P_X,\mathbf S_X` | Standard enough once defined | Keep consistently, with boldface optional |
| `c_{\mathcal A},\chi_{\mathcal A}` | Canonical Cartan map and inverse | Keep |
| `\operatorname{res}_D` | Standard | Keep, or omit the subscript when source/target determine it |
| `\Phi_D` | New central operator | Keep |
| `r_D,\varepsilon_M` | Standard adjoint/counit notation | Keep |
| `t_{\mathcal B}(M)` | Nonstandard trace notation | Use `\operatorname{tr}_{\mathcal U}(M)` |
| `q_D,q_D^*` | Standard quotient and precomposition notation | Keep |
| `T_D,\Gamma_D,e_i` | Only support one standard local argument | Remove with the shortened argument, or keep strictly local |
| `\kappa_D` | Opaque name for a canonical Euler composite | Use `\chi_D^{\mathrm{amb}}` |
| `\Delta` | Natural graph notation | Keep |
| `\mathcal O_i` | Useful only when individual tau-orbits recur | Keep local, not global |
| `\mathcal R` | Internal-looking and differs from Armstrong | Use `\omega_\Lambda` |
| generic Coxeter word `Q` | Collides with ordinary quivers and quotient notation | Use `\omega` |
| `w_A` | Natural element but tied to old algebra letter | Use `w_\Lambda` |
| `Q_D` | Selected-segment word, again colliding with quivers | Use `\omega_D` |
| `\Delta_D,\pi_D` | Necessary graph and natural projection | Keep |
| `p(q)` | Clear previous-occurrence function | Use `p_\omega(q)` when more than one word is present |
| `\mathcal I_Q(q)` | Important but opaque | Use `\operatorname{mid}_\omega(q)` |
| `\chi_Q` | Natural Euler notation, wrong word letter | Use `\chi_\omega` |
| `\sigma_q,x_q` | Local abstract bases | Keep locally; do not reuse `\sigma` for a swap |
| `\theta X,\Theta X` | Literature-supported idea but inconsistent capitalization | Use `\theta X` uniformly |
| `\phi_X,\lambda` | Clear local mesh class and additive function | Keep local |
| `\operatorname{RedPos}_Q(u)` | Precise scaffolding, not literature's principal name | Use only inside the self-contained sorting definition, with superscript `\omega` |
| `\operatorname{left}_Q(u),\leftsupp(u)` | Nonstandard and potentially confused with descents | Use `I_\omega(u)=I(\operatorname{sort}_\omega(u))` |
| `\operatorname{right}_Q(u),\rightsupp(u)` | Locally invented dual notation | Use `I_\omega^{\mathrm R}(u)` defined by reversal |
| `D_{\geq a}` | Misleading because it forcibly adjoins `a` | Write `\{a\}\cup D_{>a}` |
| `\mu_D^Q(a,x)` | New and load-bearing | Keep as `\mu_D^\omega(a,x)` |
| update maps `T_t,P_t` | Non-mnemonic and collide with generators/projectives | Use `R_t,E_t` |
| `c_e` | Clear local correction coefficient | Keep local |
| `D(u)` | Temporary alias for an already named canonical set | Delete |
| `\preccurlyeq_{\mathcal R}` | Visually distinct but not Armstrong's notation | Use `\leq_\omega` |
| `\operatorname{int}_{\mathcal R}` | Useful standard interior operation | Keep as `\operatorname{int}_\omega` |
| `\operatorname{qcl}_A(I)` | Confuses a closure map with the collection of closed subcategories | Use `\operatorname{cl}_{\mathrm q}(I)` |
| `\wedge_Q,\vee_Q,\lessdot_Q` | `Q` is overloaded | Use unsubscripted lattice symbols after fixing the lattice |
| `\mathbb D` | Standard duality notation | Keep |
| `\rho` for an approximation morphism | Standard local map letter | Keep local |
| `\alpha_i,\beta_q` | Standard simple and inversion roots | Keep |
| stacked numerical module labels | Clear and consistent with the owner's papers | Keep |

## Resulting main-statement notation

With these choices, the core of the main theorem can be displayed without an
ambient-category name, a ground-set name, or a retained-subcategory name:

```tex
\ind\Lambda=\{X_1,\ldots,X_N\},
\qquad
\omega_\Lambda=s_{i_1}\cdots s_{i_N},
\qquad
w_\Lambda=\langle\omega_\Lambda\rangle,

\qcl\Lambda
 =\{\add X_{I_{\omega_\Lambda}(u)^c}\mid u\leq w_\Lambda\},

\scl\Lambda
 =\{\add X_{(I_{\omega_\Lambda}^{\mathrm R}(u))^c}
      \mid u\leq w_\Lambda\}.
```

The central categorical construction becomes

```tex
\Phi_D:K_0^\oplus(\mod\Lambda)
 \xrightarrow{\sim}
 K_0^\oplus(\add X_{D^c})
 \oplus\bigoplus_{d\in D}\mathbb Z[\mathbf S_{X_d}],
```

and the factor comparison becomes

```tex
\mathcal F_D=(\mod\Lambda)/[\add X_{D^c}],
\qquad
\chi_D^{\mathrm{amb}}=\chi_{\mathcal F_D}.
```

This is the smallest coherent system I see: familiar categories retain their
familiar names, only genuinely new recurring constructions receive symbols,
and each of the three central mechanisms—restriction defect, ideal factor,
and Coxeter sorting—is visible in the notation itself.

## Suggested order of implementation

If the owner approves this scheme, the safest rewrite order is:

1. rename the general and example algebras and eliminate `\mathcal C` and
   `\Omega`;
2. introduce `X_I` and replace `\mathcal B_D` by `\add X_{D^c}`;
3. rename the ideal factor and ambient Euler map;
4. replace the generic/fixed Coxeter-word notation and sorting supports;
5. normalize the abstract-category, trace, mesh, and temporary proof notation;
6. compile and inspect every theorem statement and every commutative diagram
   before doing any stylistic compression.

This order keeps each intermediate source state mechanically checkable and
avoids combining a global symbol migration with substantive proof editing.

## Proposed ledger changes

None.  This is an editorial notation audit and does not alter any mathematical
claim or evidence status.
