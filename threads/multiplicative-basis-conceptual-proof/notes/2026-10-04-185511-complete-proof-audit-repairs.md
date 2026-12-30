# Complete repair arguments for the conceptual multiplicative-basis paper

Date: 2026-10-04T18:55:11+09:00
Agent: Codex (GPT-6)
Evidence status: proved/agent

These replacements concern the TeX sources at `b72bcb5b6`. The sources were
unchanged at the start and final source check of this work. The frozen reading copy has SHA-256
`12916153ac50eeabcb803e6549b554af84a61b499bef76bd63ba9248782d221d`.
The [original audit](2026-10-04-171640-full-paper-proof-audit.md) and
[corrected dispositions](2026-10-04-180119-audit-of-the-full-paper-proof-audit.md)
identify the findings. Each section below supplies proposed text, placement,
and a proof check. The manuscript itself is unchanged.

All mathematical deductions have status **proved/agent**, not owner-checked.
The assumed starting material is the frozen manuscript, including its
stated lemmas and definitions. The text uses the paper's right modules, left-to-right path composition,
categorical grading, and standing algebraically closed field. Statements
explicitly made over another coefficient ring retain that scope. New lemma
labels in the code blocks are proposed labels; insert each lemma once at its
specified location. Cross-references between these repairs refer to those
lemmas after insertion. Standard background used includes idempotent lifting,
projective covers, almost split sequences, and elementary cellular topology;
the needed versions are also explained in the proofs.

## 1. PA5-1 — return partnership and a shared vertex of length two

**Status:** repaired.

**Placement:** `primitive-ray-equations.tex`, replace the first paragraph of
the proof of `primitive-cyclic-corners`(3), lines 226–232. The first paragraph
below establishes the intermediate assertion used subsequently.

```latex
We first record the comparison of two partners of a vertex $a$ of
primitive local weight. Let $u:a\to b$ and $v:a\to c$ be the generating
rays, with primitive reverses $\bar u,\bar v$, and suppose $b\ne c$.
Part (2), specifically its chain assertion, permits us to interchange
the two rays and write $v=ut$. Put $h=\bar v u$. Then
\[
 ht=\bar v v=q_c,\qquad
 u(th)=v\bar v u=q_a u\ne0.
\]
All three local generators have the same character, say $\xi$.
Consequently $th$ is a nonzero local ray of character $\xi$, and hence
$th=q_b$. Both $t$ and $h$ are generating. Indeed, a proper endpoint
factor in either would, on using $th=q_b$ or $ht=q_c$, leave a local
ray of weight $(1-j)\xi$ for some $j\geq1$. For $j>1$ this has negative
degree; for $j=1$ it is an identity factored through the distinct other
vertex. Both are impossible. Associativity now gives
\[
 q_b t=tq_c,\qquad q_c h=hq_b.
\]
If either $N_b\geq3$ or $N_c\geq3$, both displayed actions are nonzero:
use $q_b^2=tq_ch$ or $q_c^2=hq_bt$. Thus $b$ and $c$ are mutual return
partners whenever at least one has local length at least three.

The reverse is generating by the same endpoint-factor argument.
If $b\in V_a\setminus\{a\}$ and $N_a\geq3$, its reverse satisfies
$q_b\bar u=\bar u q_a\ne0$, since
$u\bar u q_a=q_a^2\ne0$. Thus $a\in V_b$.
If also $N_b\geq3$, the comparison just proved, applied at $a$, shows
$V_a\subseteq V_b$; applying it at $b$ gives the reverse inclusion.
Therefore $V_a=V_b$ in this case.

Now let $N_x,N_{x'}\geq3$ and let $v\in V_x\cap V_{x'}$.
Its local character equals those of $x$ and $x'$ and is primitive.
If $N_v\geq3$, the preceding equality gives
$V_x=V_v=V_{x'}$. If $N_v=2$, the reverses from $v$ to $x$ and $x'$
have nonzero first actions by the preceding square calculation.
The chain assertion of (2) applies at $v$ even though $N_v=2$.
The comparison of its two partners therefore makes $x,x'$ mutual
partners. Since both have local length at least three, again
$V_x=V_{x'}$. This proves the disjoint-or-equal assertion.
```

**Proof check:** the Nakayama conclusion in (2) is never applied at a vertex
of length two; only its explicitly stated chain assertion is used there.
The comparison needs a nonzero square at one of its two targets, and that
condition is checked each time. The final factorization paragraph of (3)
can remain after this replacement.

## 2. PA6-1 — products with a local input

**Status:** repaired.

**Placement:** `integral-partial-lifts.tex:326–338`, replace Case 1 through
the derivation of `local-ring-relativity`. Use the primitive-action lemma
provided in section 13 below.

```latex
\noindent\textbf{1. Products with a local input.}
Identity inputs give zero defect by normalization. Consider a nonidentity
local input $b=q_x^j$ on the left. If the output $bs$ is nonzero and
unshiftable, neither substitution survives by
Lemma~\ref{lem:successor-substitutions}, so its equation is $0=0$.

Suppose first that $x$ is supporting. If $bs$ is shiftable, the product
table makes $b$ two-sided and $s$ either two-sided or left-sided.
In the two-sided case the equation is a defining relation of $W_\chi$.
In the left-sided case write $s=q_x^e f$ with $f$ generating. The
primitive-action lemma makes its Hom cyclic at $x$. The surviving
successor ensures that all the local classes in the following formula
exist, and the assignment gives
\[
 d_{bs}=(j+e)[q_x]+d_f=d_b+d_s.
\]
Here $d_b=j[q_x]$ follows by successive two-sided local products.
These are exactly the two possible shiftable-output equations. In
particular, a right-sided $s$ has $q_xs=0$ and cannot give a nonzero
product with $b$.

Suppose next that $x$ is not supporting. If $A_0(x,y)$ is generated at
$x$, it has no shiftable ray: a weight difference $\chi$ between two
layers would be $a\ell(q_x)$ with $a\geq1$, and primitivity would force
$a=1$ and $\ell(q_x)=\chi$. Otherwise it is generated only at $y$.
If it has shiftable rays, the same layer argument gives
$\ell(q_y)=\chi$. Choose its generating ray $f$. A nonzero action
$q_xf=fq_y^a$ has $a\geq2$, since $x$ is not supporting.
The opposite form of Lemma~\ref{lem:unequal-endpoint-action} says that
$q_xf$ is in the endpoint socle. Hence every nonzero $q_x^js$ is
unshiftable and $q_x^js^+=0$. Also $b$ itself is unshiftable.
Thus all local-input equations hold in this case as well. The argument
for a local input on the right is its opposite.

A zero product with a local input has no surviving substitution by
Corollary~\ref{cor:active-zero-pairs}. We have therefore proved
$\mu(b,r)=\mu(r,b)=0$ for every local $b$, where $\mu=d\delta$.
Expanding $d\mu=0$ on $(b,r,s)$, $(r,s,b)$ and $(r,b,s)$ respectively
now gives
\[
 \mu(br,s)=b\mu(r,s),\qquad
 \mu(r,sb)=\mu(r,s)b,\qquad
 \mu(rb,s)=\mu(r,bs).
\]
```

**Proof check:** the nonsupporting case does not assume that a nonzero local
action is a first action. The exponent is first shown to be at least two,
then the endpoint-socle lemma is applied. The zero-output and
unshiftable-output cases are separate.

## 3. PA6-2 — independence of one-sided path coefficients

**Status:** repaired.

**Placement:** `integral-partial-lifts.tex:180–200`, replace the proof of
`one-sided-path-coefficients`.

```latex
We argue by induction on the categorical degree of the generating
left-sided ray $r$. Along any path for $r$, its nonzero left action
propagates to every prefix. The first arrow which is not two-sided is
therefore left-sided. It exists, since a product of two-sided factors
with shiftable output is two-sided. Every prefix after that arrow is
left-sided. Indeed, if such a prefix were two-sided, the remaining
suffix would be left-sided by the product table; its product with the
prefix is shiftable. Lemma~\ref{lem:two-sided-factor-paths} would then
make every path of the prefix two-sided, a contradiction.

First suppose that a path for $r$ starts with a left-sided arrow $a$.
All paths for $r$ are interlaced by
Proposition~\ref{prop:controlled-contours}. A replacement changing its
first arrow replaces a proper prefix. That prefix is generating by
Lemma~\ref{lem:generating-paths}, is left-sided by the preceding
paragraph, and has smaller degree. Induction says that all its paths
start with the same arrow $a$. Replacements away from the first arrow
leave it unchanged. Thus every path for $r$ starts with $a$.

For a general path, let $p$ be its two-sided prefix and $a$ its first
left-sided arrow. Consider one interlacing replacement. A replaced
segment after $a$ has no effect on $[p]+X_a$. A segment containing $a$
is left-sided: its left action survives, and if it were two-sided,
the remaining suffix would be left-sided and
Lemma~\ref{lem:two-sided-factor-paths} would exclude its path through
$a$. If that suffix is empty, the product table already makes the
segment left-sided. The segment is generating and has smaller degree,
since the replacement has a nonidentity outside context. Apply the
induction hypothesis to it. If $p_0$ precedes the segment and $p_1$
is its two-sided prefix, their concatenation has nonzero two-sided
value, and
$[p_0p_1]=[p_0]+[p_1]$ in $W_\chi$. Thus the coefficient of the full
path is unchanged.

Finally a replaced segment wholly inside $p$ is two-sided. The part
of the full path after that segment is left-sided, by the product
table applied after the preceding two-sided prefix. Their product is
shiftable, so Lemma~\ref{lem:two-sided-factor-paths} makes every path
of the segment two-sided. All their coefficient sums equal its single
class in $W_\chi$. This proves independence under every interlacing.
Empty two-sided prefixes have class zero throughout. The right-sided
assertion follows by passing to the opposite category. Concatenating
paths gives the displayed one-sided product equations.
```

**Proof check:** induction is on strictly smaller positive categorical
degree, not path length in the ordinary quiver. Replacements spanning the
whole path are excluded by the definition of interlacing. All classes used
in `W_χ` are values of two-sided products.

## 4. PA6-3 — the inverse map from T to G_χ

**Status:** repaired.

**Placement:** `integral-partial-lifts.tex:401–407`, replace the sentences
constructing the reverse map and asserting that the maps are inverse.
The nondeep boundary-arrow lemma in section 24 supplies the stated result
needed for the return rows.

```latex
Let $\alpha:G_\chi\to T$ send $[r]$ to the coefficient $d_r$ just
constructed. Define the reverse map on the generators of the free
extension of $W_\chi$ by
\[
 \beta([u])=[u]\quad(u\text{ two-sided}),\qquad
 \beta(X_a)=[a],\qquad \beta(Y_b)=[b].
\]
The map on $W_\chi$ is well defined because its relations are
two-sided nonzero-product equations in $G_\chi$. A nonlocal ordinary
arrow is generating: a proper endpoint factor would factor it into
two nonidentity rays.

The product equations themselves give the following identities in
$G_\chi$. For a generating left-sided ray with path $paw$, where $p$
is its two-sided prefix and $a$ its first left-sided arrow,
\[
 [r]=[p]+[a].
\]
Indeed the product $pa$ uses the $(\mathsf B,\mathsf L)$ row when
$p$ is nonempty, and appending $w$ uses the
$(\mathsf L,*)$ row, which contributes no suffix coefficient.
The right-sided formula is $[s]=[b]+[p']$. Successive local
$(\mathsf B,\mathsf L)$ products also give
\[
 [\widehat q_x^j r]=j[\widehat q_x]+[r],
 \qquad [s\widehat q_z^j]=[s]+j[\widehat q_z]
\]
whenever the displayed rays are shiftable.

For a generating crown row, its two-sided ray $f$ has a path starting
with $a$ and ending with $b$. Cut after $a$. The remaining ray is
right-sided by the product table, and the preceding formulas give
$[f]=[a]+[b]$. For a nondeep return $el=\widehat q_x^2$,
Lemma~\ref{lem:nondeep-boundary-arrows} gives paths of $e,l$ beginning
at $a$ and ending at $b$ with no two-sided prefix or suffix.
Consequently
\[
 [a]+[b]=[e]+[l]=[\widehat q_x^2]=2[\widehat q_x].
\]
The last equality is an actual two-sided equation, since
$\widehat q_x^3\ne0$. Thus all defining rows of $T$ vanish under
$\beta$, so $\beta:T\to G_\chi$ is well defined.

The displayed expansions show that $\beta\alpha$ fixes every
shiftable-ray generator of $G_\chi$. Conversely $\alpha\beta$ fixes
$W_\chi$, each $X_a$ and each $Y_b$, by the coefficient assignment
on two-sided rays and ordinary one-sided arrows. Hence the two maps
are inverse.
```

**Proof check:** a trivial kernel of a map is not substituted for an inverse.
Both composites are checked on the actual presentations, including return
rows with coefficient two.

## 5. PA4-2 — periodic circles and the residual characters

**Status:** repaired.

**Placement:** add the following lemma after `mesh-walk-free` in
`scalar-normalization.tex`. Add the second lemma in
`weights-and-parameters.tex` immediately before
`primitive-parameter-characters`, then replace lines 222–240 of that
proposition's proof by the third block.

```latex
\begin{lemma}
\label{lem:periodic-core-generators}
In the connected mesh-walk complex $K$, the core circles of the
periodic components containing arrows, joined to a basepoint by paths,
represent distinct members of a free basis of $\pi_1(K)$, up to
orientation and conjugacy.
\end{lemma}
\begin{proof}
Keep the subcomplexes of the periodic components. Along a finite mate
chain, eliminate an end quiver edge and its incident triangle, and
continue. Each eliminated edge is free at that step; no edge or
triangle of a periodic subcomplex is removed. What remains outside
the periodic subcomplexes is one-dimensional. Nonperiodic translation
orbits give paths. A periodic subcomplex is a mapping torus of a tree
automorphism, by Proposition~\ref{prop:periodic-tree-model}; contraction
of the tree to a fixed vertex or edge midpoint retracts it to its core
circle. Isolated periodic translation orbits also give circles.

Thus $K$ is homotopy equivalent to a graph obtained from disjoint
circles and contractible pieces by attaching intervals. In making
these replacements, an attachment point is joined to its image by its
retraction path, so the attached intervals are retained. Subdivide
at all attachment points. From each of the specified circles delete
one edge; their remaining edges form a forest, which extends to a
spanning tree of the connected graph. The deleted edges give distinct
free generators. Changing joining paths only conjugates their based
loops, and reversing a circle reverses its generator.
\end{proof}
```

```latex
\begin{lemma}
\label{lem:deck-weight-character}
Let $X$ be the objects of $\mathcal L$ and $I_X$ the augmentation
subgroup of $\Z^{(X)}$. There is a natural identification
$W(P)=(I_X)_G$. Under it the class
$t_g=[e_{g\widetilde x}-e_{\widetilde x}]$ is independent of
$\widetilde x$ and additive in $g$. For chosen orbit representatives,
these classes identify $G_{\rm ab}$ with the second direct summand
of $W(P)=\Z^{n-1}\oplus G_{\rm ab}$. A closed mesh walk whose
lift joins $Z$ to $gZ$ has character $-t_g$ in $L=W(P)$.
\end{lemma}
\begin{proof}
Present $U$ by morphism lines of $\mathcal L$ and their nonzero
products. Send $[r:x\to y]$ to $e_y-e_x$; connectivity makes this
map onto $I_X$. Apply the last assertion of
Proposition~\ref{prop:integral-ray-weights} to the universal
$U$-valued weight. It gives values $b_x\in U$ with
$[r]=b_y-b_x$. The map $e_y-e_x\mapsto b_y-b_x$ is a left inverse,
so $U=I_X$. Each ray line lies in a unique deck degree, by its
one-dimensional categorical corner. Thus ray lines and nonzero
products downstairs are exactly deck orbits of their lifts, giving
$W(P)=U_G$.

In this coinvariant group, translating $e_y-e_x$ shows that
$[e_{gy}-e_y]=[e_{gx}-e_x]$. It follows also that
$t_{gh}=t_g+t_h$. Choose orbit representatives $x_v$, with base
$x_0$, and put $z_v=[e_{x_v}-e_{x_0}]$. Every difference is
expressed using $z_v,t_g$. Conversely send the object $gx_v$ to
$e_v+[g]\in\Z^{n-1}\oplus G_{\rm ab}$, with $e_0=0$, and take
differences. This respects coinvariants and is inverse to the
preceding expression, proving the asserted direct summand.

For an integer ray weight $h$, its object values satisfy
$b_{gx}-b_x=h(t_g)$. Assign value $-b_x$ to the projective object
$P_x$ of $\widetilde\C$. Choose values at the remaining orbit
representatives and extend by
$\zeta_{gZ}=\zeta_Z-h(t_g)$. Differences give a mesh-weight lift
of $h$: on $P_y\to P_x$ they equal $b_y-b_x$ as required by the
opposite convention. The weight of the closed walk is therefore
$-h(t_g)$. Any other lift differs by object values by
Lemma~\ref{lem:integer-weight-lifting}, and has the same weight on
a closed walk. The finite free group $W(P)$ is its integer double
dual, so equality on all $h$ proves the character identity.
\end{proof}
```

```latex
The finite ray presentation and Proposition~\ref{prop:integral-ray-weights}
make $W(P)$ free of finite rank, so evaluation identifies it with $L$.
Use the deck classes $t_g$ of Lemma~\ref{lem:deck-weight-character}.
In a residual component use the rooted model
$\Z\Delta/\langle\tau^{s_i}\rho\rangle$ of
Proposition~\ref{prop:residual-correction-spaces}(2), with the root
fixed by $\rho$. The endpoints of the retained path have equal tree
depth. Along a path, outward steps leave the repetition coordinate
unchanged and inward steps increase it by one. Thus $p_i$, of length
$2s_i+2$, increases it by $s_i+1$, whereas $t_{v_i}$ increases it by
one. The closed walk $p_it_{v_i}^{-1}$ winds once around the component:
its lift changes repetition coordinate by $s_i$, so its endpoint is
one generator translate, up to inversion. Its character is exactly
$w(p_i)-\nu_{v_i}=\chi_i$. Therefore $\chi_i$ is the corresponding
signed element $t_{g_i}$ of $G_{\rm ab}$.
Lemma~\ref{lem:periodic-core-generators} makes the distinct $g_i$
members of a free basis of $G$. Their signed images form part of an
integer basis of $G_{\rm ab}$, and hence of $W(P)=L$.
```

**Proof check:** the attachment intervals are not discarded in the topology
argument. The character equality is tested on every integer ray weight,
which determines the element of the double dual. Conjugacy of the joining
paths disappears in abelianization.

## 6. PA7-1 — global dimension under the finite filtration

**Status:** repaired.

**Placement:** `deformation-refinements.tex:35–40`, replace the passage
“This bound passes through the finite filtration” through the conclusion
about simple modules by the following argument.

```latex
Here is the filtered argument for this bound. The ideal $F^1\Gamma$
is nilpotent and $\Gamma/F^1\Gamma=\prod_i k$, so the simple
$\Gamma$-modules are the degree-zero simples of $\gr\Gamma$.
Lift the primitive idempotents, and give each projective $e_i\Gamma$
its induced filtration. For a finite filtered module $X$, choose a
graded projective cover $\bar P\to\gr X$. Express $\bar P$ as a sum
of shifts of $e_i\gr\Gamma$, and lift the images of its homogeneous
generators, in their idempotent components, to $X$. This gives a
filtered map $P\to X$ with the chosen associated graded map.

It is a strict surjection. Indeed, for $x\in F^dX$, graded
surjectivity supplies $p_d\in F^dP$ whose image differs from $x$
by an element of $F^{d+1}X$. Repeat in the next degree. The finite
filtration makes the process terminate and gives a preimage in
$F^dP$. Give $K=\ker(P\to X)$ the induced filtration. If a leading
class of $p\in F^dP$ lies in the graded kernel, its image is in
$F^{d+1}X$. Strictness supplies a preimage in $F^{d+1}P$; subtracting
it gives an element of $K$ with the same leading class. Thus
\[
 0\longrightarrow\gr K\longrightarrow\gr P
       \longrightarrow\gr X\longrightarrow0
\]
is exact.

Apply this construction twice starting with a simple module. Its
second kernel has associated grading equal to the second graded
syzygy, which is projective because $\operatorname{gl.dim}\gr\Gamma
\leq2$. A finitely generated graded projective over this positively
graded algebra is a sum of shifted primitive projectives: lift its
graded top to a graded projective cover; projectivity splits the
cover, and minimality makes its kernel zero. Lift these homogeneous
generators to the second filtered kernel. The resulting map from a
sum of shifted $e_i\Gamma$ has associated grading an isomorphism.
A filtered map between finite filtrations with isomorphic associated
grading is an isomorphism, by the same degree induction for
surjectivity and the least nonzero degree for injectivity.
The second kernel is therefore projective. Every simple
$\Gamma$-module has projective dimension at most two, and composition
series give $\operatorname{gl.dim}\Gamma\leq2$.
```

**Proof check:** strictness is proved, not assumed for arbitrary filtered
maps. The filtration on each kernel is induced. No identification of an
ordinary radical filtration with an arbitrarily split filtration is used.

## 7. PA7-2 — polynomial lifts, free Hom modules, and specialization

**Status:** repaired.

**Placement:** `deformation-refinements.tex:321–352`, replace the proof of
`polynomial-mesh-comparison`. Use the square-zero comparison in section 16
and the relative splitting construction in section 8.

```latex
Put $K=k[t_i:i\in I]$. Lift a basis of the integer ray weights to
mesh weights. This gives the normalized modules simultaneous weight
gradings extending their ray weights. All cochain spaces below are
finite-dimensional in each relevant internal degree and weight.
For each bar differential choose a $k$-linear right inverse on its
image; for each mesh derivative choose a complement to its image
with the prescribed retained representatives. Make these choices
separately in each degree and weight and extend them by tensoring
with $K$.

Keep the underlying modules $M_i\otimes_k K$ and their vertex
actions fixed. Suppose a module action has been constructed in
internal degrees below $q>0$. Its degree-$q$ associativity defect is
a cocycle in the original module bar complex tensored with $K$:
the cocycle equation follows by expanding on three inputs and using
the lower-degree action equations. The positive $\Ext^2$ vanishing
and the chosen right inverse remove it. Similarly, after lifting a
homogeneous map of degree $r\geq0$ through correction degrees less
than $q$, its next linearity defect is a one-cocycle of degree $r+q$.
The positive $\Ext^1$ vanishing removes it with the chosen right
inverse. All resulting entries are polynomials. The internal degrees
of the underlying vector spaces are bounded, so actions and maps
admit only finitely many degree-raising corrections. This proves
termination without completion or division by a parameter.

Choose a homogeneous $k$-basis $f_1,\ldots,f_h$ of each original Hom
space and let $\widetilde f_j$ be its polynomial lifts. These are a $K$-basis of
the corresponding lifted Hom module. To prove spanning, take the
least-degree component of a nonzero module map. It is an
$A_0\otimes K$-map. Kernels of the original $k$-linear Hom equations
commute with extension to $K$, so it is a $K$-combination of the
$f_j$ of that degree; negative degrees give zero. Subtract that
combination of the $\widetilde f_j$ and continue in increasing degree. The
finite degree range terminates this procedure. For independence,
the least degree occurring in a relation among the $\widetilde f_j$ gives a
relation among the corresponding $f_j$, whose coefficients vanish.
Repeat to obtain the zero relation. Thus the full lifted Hom category
$\mathcal M$ has $\gr\mathcal M=\C\otimes K$.

Lift the arrows using these bases. In each path degree $q\geq3$,
decompose their current mesh errors into the image of the original
derivative and the span of the retained $p_i$ of that degree.
The chosen splitting removes the image part by an arrow correction
of degree $q-1$. Substitution in an earlier retained word of degree
$d\geq3$ first changes degree $q+d-2>q$, and two arrow corrections
in a quadratic relation first contribute in degree $2q-2>q$.
The procedure is therefore triangular and finite. It produces
polynomials $F_i(t)$ in the mesh relations. At $t=0$ choose the
original actions and arrows throughout, so $F_i(0)=0$.

Let $\mathcal B$ be that mesh presentation with a path cutoff above
the top degree of $\C$. Its arrow map to $\mathcal M$ is surjective
by degree induction. Leading relations give surjections
\[
 \C\otimes K\longrightarrow\gr\mathcal B
      \longrightarrow\gr\mathcal M=\C\otimes K
\]
whose composite fixes every arrow and object, hence is the identity.
Both maps are isomorphisms. Their finite filtrations then make
$\mathcal B\to\mathcal M$ an isomorphism as well.

Each specialization $K\to k$ preserves the lifted actions and maps.
The same leading-term argument shows that the specialized $\widetilde f_j$
are a basis of the full Hom space of the specialized modules.
Thus specialization does not lose fullness. The actions have
associated grading $M_i$, so uniqueness of selected lifts and
Corollary~\ref{cor:positive-deformation-completeness} give every
indecomposable in each fibre.

Give $t_i$ total weight $-\chi_i$, or equivalently coefficient weight
$\chi_i$. The weightwise choices above make $F_j$ homogeneous of
coefficient weight $\chi_j$. The characters form part of an integer
basis by Proposition~\ref{prop:primitive-parameter-characters}.
Lemma~\ref{lem:nonresonant-polynomials} therefore gives $F_j=a_jt_j$.
Specializing $t_j=\varepsilon$, all other parameters zero and
$\varepsilon^2=0$, identifies $a_j[p_j]$ with
$\Psi[\mu_j]$. This is nonzero by the injective Hochschild comparison.
Hence $a_j\ne0$.
```

**Proof check:** freeness concerns these specific Hom modules and follows
from their leading bases. No general assertion about projective modules over
a polynomial ring is used. The same finite construction is checked after
specialization, rather than assuming base change commutes with every Hom.

## 8. PA3-1 — a general split semisimple degree-zero part

**Status:** repaired.

**Placement:** `positive-deformations.tex:193`, replace “Put S=Λ₀. Use
S-relative bar cochains” by this block before the displayed relative bar
resolution. At lines 156–159, say “lift a complete orthogonal set and split
each Peirce component, as justified in the proof below.”

```latex
Put $S=\Lambda_0$ and $J=F^1B$. The ideal $J$ is nilpotent and
$B/J=S$. We first lift $S$ as a subalgebra. Idempotents lift through
a nilpotent ideal: for a square-zero kernel and a lift $a$ with
$d=a^2-a$, the element $a+(1-2a)d$ is idempotent; iterate through
successive powers of the ideal. Lifting one idempotent and then
working in its complementary corner gives a complete orthogonal
system lifting the diagonal matrix units of all the blocks of $S$.

For one matrix block let these idempotents be $p_1,\ldots,p_n$.
Choose $u_i\in p_iBp_1$ and $v_i\in p_1Bp_i$ lifting its matrix
units $E_{i1},E_{1i}$, with $u_1=v_1=p_1$. The element $v_iu_i$
is a unit of $p_1Bp_1$; replace $v_i$ by $(v_iu_i)^{-1}v_i$.
Then $v_iu_i=p_1$. The idempotent $p_i-u_iv_i$ lies in $J$ and is
zero, since a nilpotent ideal contains no nonzero idempotent.
Consequently $u_iv_i=p_i$, and the elements $u_iv_j$ satisfy the
matrix-unit identities. Different blocks multiply to zero by
orthogonality. They give a unital section $S\hookrightarrow B$.

The algebra $S\otimes_k S^{\rm op}$ is a product of matrix algebras.
Every short exact sequence of $S$-bimodules therefore splits. Split
the filtration of $B$ as $S$-bimodules, using the chosen section in
degree zero, to identify it with $\Lambda$ as a filtered vector
space with its prescribed leading identification. Multiplication
has form $\mu_0+\sum_{q>0}\mu_q$, where every $\mu_q$ is
$S$-relative and vanishes when an algebra input belongs to $S$.

Likewise an arbitrary filtered module lift can be split as a right
$S$-module, since $S$ is semisimple. This identifies its associated
grading with the prescribed module and makes all its higher action
terms vanish on $S$. Thus both the construction and the comparison
of arbitrary filtered lifts take place in the normalized relative
bar complex. Its algebra inputs are in $\Lambda/S$, and tensor
products and maps are taken over $S$.
```

**Proof check:** no perfect-field hypothesis is needed: the degree-zero
algebra is split semisimple. The square-zero idempotent formula is valid in
characteristic two as well. The lift is unital and treats matrix blocks, not
only a product of fields.

## 9. PA8-7 — odd quotients of even type A

**Status:** repaired.

**Placement:** `periodic-mesh-calculations.tex:484–500`, replace the
rotation-and-arm paragraph and its concluding equations.

```latex
In these coordinates every mesh coefficient is one. A correction to
an arrow gives a relation between a row path and its one-arrow
rotation, with opposite classes: the two occurrences in the mesh
derivative have coefficient $+1$. Rotation changes repetition
coordinates as prescribed by translation but does not change the
cyclic list of levels $i\in\{1,\ldots,n\}$.

We reduce such a cyclic list by the sum of its levels, counted once
at each of the $d$ positions. If a level greater than one occurs,
choose a maximal level $i+1$. There is no level-preserving arrow
there, so its two neighbouring steps are $a_i,b_i$. Rotate the row
if necessary to put this pair away from the cut. For $i>1$, the
mesh at level $i$ replaces $a_i b_i$ by $-b_{i-1}a_{i-1}$, with
the unique composable repetition indices. This lowers the sum by
two. For $i=1$, the root mesh replaces $a_1b_1$ by
$-\varepsilon\varepsilon$, lowering it by one. These are relations
between paths with the same endpoints. A zero path gives zero class;
otherwise repetition terminates because the sum is an integer at
least $d$. The remaining path uses only $\varepsilon$ arrows.
Thus degree-$d$ row classes are spanned by $e_j$, the class of the
word $\varepsilon^d$ starting at $(1,j)$.

The congruence $d\equiv2\pmod r$ makes the path of $d-1$
consecutive $\varepsilon$ arrows starting at $(1,j)$ parallel to
$\varepsilon_j:(1,j)\to(1,j+1)$. Correct this arrow by that path.
It occurs in the root meshes containing
$\varepsilon_{j-1}\varepsilon_j$ and
$\varepsilon_j\varepsilon_{j+1}$. The derivative column gives
\[
 e_{j-1}+e_j=0\qquad(j\bmod r).
\]
This also holds when the two entries are in the same row. Since $r$
is odd, going around the cycle gives $e_j=-e_j$. Every class is
therefore zero when two is invertible. If $n=1$, the root relation
already makes all paths containing two consecutive $\varepsilon$
arrows zero.
```

**Proof check:** the reduction decreases a specified integer invariant.
Neither the trace lemma for rooted models nor a numerical sweep is used.
The corrected arrow is not called a loop unless the period is one.

## 10. PA9-1 — integral mesh cokernels over Z/4

**Status:** repaired.

**Placement:** `characteristic-two-mesh-calculations.tex:351–397`, replace
the proof of `integral-mesh-cokernels`. Replace its undefined `C₂` by
`\mathcal C^{(2)}` in the statement. The following proof states the integral
versions of the required rewriting assertions explicitly.

```latex
Put $\mathcal O=\Z/4$. We first justify the integral path reductions.
The literal-path presentation of the derivative cokernel has two
kinds of relations: contextual mesh relations, and the columns of
the mesh derivative. In a finite mate chain, eliminate the end row
against its incident column, whose coefficient is a unit, and
continue. This removes all nonperiodic rows. A contextual relation
projects to the same contextual relation on the retained quiver,
or to zero if it passes through a deleted vertex. Thus periodic
localization holds over $\mathcal O$, without assuming that the
intermediate quotient Hom modules are free.

On a rooted periodic component let $N_v=s|v|$ be the translation
period of a tree-vertex orbit $v$. For a parent-child edge orbit
$u\to v$, label its arrows $a_j:u_j\to v_j$ and
$b_j:v_j\to u_{j+1}$, with parent indices modulo $N_u$ and child
indices modulo $N_v$. Here $N_u$ divides $N_v$. If $\eta$ scales
rows, $\mu$ scales arrows, and $t_{u,j},t_{v,j}$ are the prescribed
unit ratios of old and desired coefficients, the gauge equations are
\[
 \mu_{a,j}\mu_{b,j-1}=t_{v,j}\eta_{v,j},\qquad
 \mu_{a,j-1}\mu_{b,j-1}=t_{u,j}\eta_{u,j\bmod N_u}.
\]
Their ratio determines $\mu_{a,j}/\mu_{a,j-1}$. This recurrence
closes exactly when the product of these ratios is one. Equivalently,
choose row-scale products so that
$\prod\eta_v=c_{uv}(\prod\eta_u)^{N_v/N_u}$; realize a prescribed
product by setting one factor equal to it and the others to one.
Here $c_{uv}=\prod_j(t_{u,j}/t_{v,j})$ is a unit. Choose the root
product first, then the child products down the orbit tree. Choose
one $\mu_a$, solve the ratio recurrence, and obtain each $\mu_b$
from the first equation, using only division by units. In the odd
even-$A$ case keep every $\varepsilon$ scale one and choose the
root row scales to normalize its $\varepsilon\varepsilon$ terms.
The arm recurrence has step two, which visits every residue of
the odd period; its product condition chooses each successive
vertex's row-scale product in exactly the same way.
Consequently the signed rooted presentations, and the all-one odd
presentations, are available over $\mathcal O$.

For a signed rooted presentation the coefficients of the two
incidences of an arrow-correction column are opposite. Its relation
is therefore
\[
 [wa]=[(\tau a)w],\qquad [uv]=[v\theta(u)]
\]
after lifting a cut to the tree, with
$\theta=\rho^{(1-d/2)/s}$. There is no minus sign in the second
identity: in a column $\alpha[wa]-\alpha[(\tau a)w]=0$,
$\alpha$ is a unit, so cancellation gives equality. Repeating
one-arrow rotation $d$ times identifies the repetition translates;
cutting after several arrows proves the identity for an arbitrary
initial segment $u$. More explicitly, a lifted degree-$d$ row
starts at $(x,j-1)$ and ends at $(\rho^l x,j-sl)$ for some integer
$l$. The equal endpoint depths force equally many inward and outward
steps. Its repetition increase is therefore $d/2=1-sl$. This
gives $d$ even, $s\mid(d/2-1)$, and the stated $\theta$.
Contextual meshes lift term by term with these endpoints. This proves the
surjection from the corresponding twisted trace module onto the
integral derivative cokernel.

The star and arm reductions also hold over $\mathcal O$: replacing
an outward backtrack by an inward one decreases the sum of depths
until a return is a word in the central arm returns. The central
mesh gives their signed sum zero. For an arm of length $L$, let
$a_j:v_{j-1}\to v_j$ and $b_j:v_j\to v_{j-1}$. Successively
replace $b_ja_j$ at the internal arm vertices by
$\pm a_{j+1}b_{j+1}$. This rewrites $(a_1b_1)^q$ as
$\pm a_1\cdots a_qb_q\cdots b_1$ for $q\leq L$, and makes
the next power zero using $b_La_L=0$ at the leaf. This proves
the arm nilpotence relation integrally. In a trace on a pointwise fixed arm,
rotate to a vertex of minimum depth and replace the inward
backtrack by the outward one. The depth sum increases and is
bounded for a fixed path length, so the class eventually reaches
the zero leaf backtrack. Hence positive powers on a fixed arm
have zero trace. All coefficients in these replacements are
$1$ or $-1$; no division by a nonunit occurs.

We next identify reductions before restricting to the retained
cases. Proposition~\ref{prop:fixed-integral-companion} identifies
the reductions of the source, target and derivative matrix with
those for $\mathcal C^{(2)}$. Right exactness of tensor product gives
\[
 \operatorname{coker}D_m(E_4)\otimes_{\mathcal O}\F_2
   \cong\operatorname{coker}D_m(\mathcal C^{(2)}).
\]
Field extension similarly gives
\[
 \operatorname{coker}D_m(\mathcal C^{(2)})\otimes_{\F_2}k
   \cong\operatorname{coker}D_m(\C).
\]
These identifications respect periodic components, internal degrees
and simultaneous weights. All the modules are finitely generated.
A cokernel with zero reduction satisfies $Q=2Q=4Q=0$.
Only the retained components and degrees in the characteristic-two
calculation need be considered.

For type $D$, the relations $x^2=y^2=0$ leave alternating words
$A_j,B_j$. In ordinary trace an odd word of length at least three
rotates to a square, and the one-letter classes vanish along their
fixed arms. For even $j$, rotation identifies $[A_j]=[B_j]$.
For the short-arm interchange, even words rotate to squares;
in odd degree the twist interchanges $A_j,B_j$ and acts trivially
on its twisted trace. Again their classes are equal. In either
case the fixed long-arm power gives
\[
 0=[(-x-y)^j]=(-1)^j([A_j]+[B_j])=\pm2[A_j].
\]
Thus every possible retained type-$D$ trace quotient is killed by
two. The three-cycle case has no retained degree in the reduction.

The retained reflected $E_6$ degree is word degree five. In its
return algebra, $x^3=y^3=(x+y)^2=0$ gives
\[
 y^2=-yx-xy-x^2,\qquad yxy=xyx,\qquad
 yx^2y=-xyx^2-x^2yx.
\]
The second follows on substituting the first into $y^3=0$; comparing
$(yxy)y$ with $yx(y^2)$ gives the third. These identities reduce
the total number of occurrences of $y$: between successive $y$'s,
a gap of zero, one or two $x$'s is removed by one of the three
identities, whereas a longer gap is zero by $x^3=0$. Thus $x^i$
and $x^iyx^j$, $0\leq i,j\leq2$, span.
Word degree five is consequently spanned by $W=x^2yx^2$.
The sign-free twisted cut, with $\theta(x)=y$, gives
\[
 [W]=[(xyx^2)y]=-[x^2yx^2]=-[W],
\]
where the third identity and $x^3=0$ give the middle equality.
Hence this trace quotient is killed by two.

For $E_7,E_8$, Lemma~\ref{lem:e78-traces}(1) is already stated
over every commutative coefficient ring, so it applies to
$\mathcal O$ exactly as stated. Its spanning classes are annihilated
by two, three or five. Three and five are units in $\mathcal O$;
therefore the whole positive trace quotient is killed by two.
This includes all retained degrees in the exceptional table.

Each retained derivative cokernel is thus killed by two. Its
reduction has dimension one by the definition of $I$ and the two
base-change identifications. It is therefore $\mathcal O/(2)$.
All other degree and weight components vanish by their zero
reduction. The surviving degree is $d_i$ and its weight is
$\chi_i$, which proves the displayed decomposition.
```

**Proof check:** the exceptional integral lemma already has the correct ring
scope; no generalization of it is needed. The tree classification is applied
to the reduction, and is not asserted over a general ring. The sign in the
twisted cut is fixed before the order-two conclusion. The two base changes
use actual derivative presentations, not a claim that cohomology always
commutes with reduction.

## 11. PA9-2 — line recurrences and folding for every rank

**Status:** repaired.

**Placement:** `characteristic-two-mesh-calculations.tex:148–183`, replace
the recurrence and folding calculation. Keep the final application of
`preprojective-lower-bound`.

```latex
For a line with adjacency matrix $A$, put $V_{-1}=0$, $V_0=I$ and
$V_{d+1}=AV_d-V_{d-1}$. On the integer line define
\[
 c_d(r)=\begin{cases}1,&|r|\leq d,\quad r\equiv d\pmod2,\\
 0,&\text{otherwise},\end{cases}\qquad c_{-1}=0.
\]
The identity
$c_{d+1}(r)=c_d(r-1)+c_d(r+1)-c_{d-1}(r)$ follows by checking
the two endpoints $r=\pm(d+1)$ and the interior of the parity
interval. For the line on $1,\ldots,M$ the reflected expression
\[
 (V_d)_{ij}=\sum_{h\in\Z}
 \bigl(c_d(i-j+2h(M+1))-c_d(i+j+2h(M+1))\bigr)
\]
has the same recurrence and initial value. At the boundary $i=0$
its terms cancel by $c_d(r)=c_d(-r)$; at $i=M+1$ they cancel after
shifting $h$. It is therefore the required matrix. For
$0\leq d\leq M-1$ the first sum has only its $h=0$ term, and the
second has only the possible terms $h=0,-1$. They remove respectively
$d\geq i+j$ and $d\geq2M+2-i-j$. The remaining parity interval is
exactly
\[
 |i-j|\leq d\leq\min(i+j-2,2M-i-j),\qquad
 d\equiv i-j\pmod2.
\]
This proves the claimed formula and $V_{M-1}$ is reflection.

Now set $M=2N+1$ and relabel the line vertices by $-N,\ldots,N$,
subtracting $N+1$ from the preceding indices. Work over $\mathbb Q$ for
the matrix calculation. In the reflection-invariant subspace use
$f_0=e_0$, $f_r=e_r+e_{-r}$ for $r\geq1$. Line adjacency sends
$f_0$ to $f_1$, $f_1$ to $2f_0+f_2$, and $f_r$ to
$f_{r-1}+f_{r+1}$ thereafter, omitting the term beyond $N$.
For $D_n$, use $g_0=e_a+e_b$ and $g_r=e_r$ on the subspace with
equal short-leaf coordinates. Its adjacency sends $g_0$ to $2g_1$,
$g_1$ to $g_0+g_2$, and $g_r$ to $g_{r-1}+g_{r+1}$ thereafter.
These two restricted adjacency matrices are transposes. Their
recurrence polynomials are consequently transposes as well.

The symmetries $(V_d)_{rt}=(V_d)_{tr}=(V_d)_{-r,-t}$ give
\[
 (U_d)_{rt}=(V_d)_{r,t}+(V_d)_{r,-t},\qquad
 (U_d)_{ar}=(U_d)_{br}=(V_d)_{0,r}\quad(r,t\geq1).
\]
On $e_a-e_b$ adjacency is zero, so the recurrence is
$u_{-1}=0,u_0=1,u_{d+1}=-u_{d-1}$: it is zero for odd $d$ and
$(-1)^q$ for $d=2q$. The invariant coefficient at the two leaves
is $(V_d)_{00}$, which is zero for odd $d$ and one for even
$0\leq d\leq2N$. Decomposing
$e_a=(g_0+(e_a-e_b))/2$ and
$e_b=(g_0-(e_a-e_b))/2$ gives the short-leaf block
\[
 \frac12\begin{pmatrix}1+(-1)^q&1-(-1)^q\\
 1-(-1)^q&1+(-1)^q\end{pmatrix}
 \quad(d=2q),
\]
and zero for odd $d$. All resulting entries are integers, so these
are identities of integer recurrence matrices, independent of the
field of the preprojective algebra. The line formula makes
$U_0,\ldots,U_{2N}$ nonnegative. At degree $2N$ the line matrix is
reflection: the long-spine block is the identity, the off-diagonal
leaf-spine blocks vanish, and the short leaves are fixed when $N$
is even and interchanged when $N$ is odd. Hence $U_{2N}$ is the
permutation matrix of $\nu$.
```

**Proof check:** the reflected sum satisfies both boundary conditions and
the initial values, so uniqueness of the recurrence proves it for all
ranks. Division by two occurs only in a rational matrix calculation whose
result is integral; it is not division in the coefficient field of the
preprojective algebra.

## 12. PA10-1 — the cubic quotient and its new character

**Status:** repaired.

**Placement:** `local-ray-restrictions.tex:695–731`, replace Step 4 up to
“This excludes j=1,” retaining the concluding factorization for `j=2`.

```latex
\noindent\textbf{Step 4: Excluding endpoint layer one.}
Suppose $j=1$ and put
$\mathfrak a=(q_v^3:\ell(q_v)=\chi)$.
We first identify this ideal. If $u q_v^3 w\ne0$, choose generating
rays in the Homs containing $u,w$. If both Homs were generated only
at $v$, Lemma~\ref{lem:opposite-controls}(1) would make one of
their second $q_v$-actions zero, a contradiction. Thus at least one
Hom is generated at its outside endpoint, say $x$ for the first
Hom. Its generator $f$ satisfies $f q_v=q_x^a f\ne0$ for some
$a\geq1$. Weights give $\chi=a\ell(q_x)$, so primitivity forces
$a=1$ and $\ell(q_x)=\chi$. Since the Hom is cyclic at $x$, the
identity $u q_v=q_xu$ holds for every ray $u$ in it. Therefore
$u q_v^3w=q_x^3uw$. The other case transfers to the right endpoint.
Identity or local outside factors already give that transfer.
Consequently $\mathfrak a$ consists exactly of the endpoint layers
of index at least three in Homs controlled by the character $\chi$.
The reverse inclusion follows directly from its generators. In
particular it is homogeneous and spanned by rays.

Let $A'=A_0/\mathfrak a$ and denote retained rays by primes when
necessary. The generating rays $r,s,f,g$ have endpoint layer zero;
the local generators $q_x,q_z$ and the first actions on these rays
have layer one; and $q_x^2f=fq_z^2$ has layer two. The local squares
also survive, since their products with $f$ or $g$ are nonzero.
None belongs to $\mathfrak a$. Thus all complementary-path data
and the successor of $rs=q_xf=fq_z$ survive. Each endpoint chain
is truncated, so these generating rays remain generating.
The displayed table is the ray table of $A'$: its homogeneous
products have the sum of input degrees, whereas every
middle-radical insertion has strictly larger degree.

Steps 1--3 have already supplied a nondeep endpoint return and hence
a nonzero cube of character $\chi$. Thus $\mathfrak a\ne0$ and
$\dim A'<\dim A$. The quotient is basic and representation-finite.
Apply the smaller-dimensional induction to its connected factors.
It identifies its ray table with that of $(A')_0$. Both $A'$ and,
by scalar normalization, $(A')_0$ are the linearization of this
same table. The resulting isomorphism preserves its ray labels.
Transport the categorical grading and normalized ray basis of
$(A')_0$ to $A'$. This verifies Setting~\ref{set:projective-companion}
for the quotient with its own categorical grading.

Let $H'_{\Z}$ be its integer ray-weight group and
$L'=\operatorname{Hom}(H'_{\Z},\Z)$. Old weights restrict to the
surviving table, giving a dual map $\varphi:L'\to L$ with
$\varphi(\ell'(u'))=\ell(u)$ for every retained ray.
Set $\chi'=\ell'(q'_x)$. The surviving equality
$q'_xf'=f'q'_z$ gives $\ell'(q'_z)=\chi'$.
We have $\varphi(\chi')=\chi$, so $\chi'$ is primitive: a proper
integer divisibility in $L'$ would give one in $L$.
It is positive because $q'_x$ is a nonzero radical ray in the new
categorical grading.

The source action on $r'$ and target action on $s'$ survive.
Their opposite actions of character $\chi'$ are zero. Indeed a
nonzero such action would be by the retained actual local generator
at $y$; applying $\varphi$ to its character would give old character
$\chi$, whose action was zero because $r,s$ were one-sided.
Thus $r',s'$ still have types $\mathsf L,\mathsf R$. The rays
$f',g'$ still satisfy the primitive reverse equations, and their
first actions survive. They give the same complementary paths.
In particular $y$ remains outside the return corner of $x$: a
return partner there would have the unique generating ray to $y$
two-sided, whereas $r'$ is left-sided.

Every vertex supporting $\chi'$ has a retained actual local
generator $q'_v$ with $\varphi(\ell'(q'_v))=\chi$. Its old generator
therefore had character $\chi$, so its cube was among the generators
of $\mathfrak a$. All supporting local rings in $A'$ have length
at most three. On the other hand, the verified data allow Steps
1--3 to be applied in $A'$, with its new character $\chi'$. They
force a supporting endpoint ring of length four. This contradiction
excludes $j=1$.
```

**Proof check:** the dual map is used only in its stated direction; its
injectivity is not assumed. Positivity is checked in the transported
categorical grading. The cube argument covers all vertices supporting the
new character, including vertices other than `x,z`.

## 13. PA10-2 — generation at a primitive-character endpoint

**Status:** repaired.

**Placement:** first add the following lemma in
`primitive-ray-equations.tex`, after the paragraph establishing uniqueness
of a successor and before the example. It is also used in PA6-1 and PA6-4.
Then use the three insertions below at the indicated Appendix C sites.

```latex
\begin{lemma}
\label{lem:primitive-action-generation}
Let $f:x\to y$ be generating and let $\ell(q_x)=\chi$ be primitive.
If $q_xf\ne0$, then $A_0(x,y)=R_xf$. If this Hom is also cyclic at
$y$, then $\ell(q_y)=\chi$ and $q_xf=fq_y\ne0$.
The opposite assertions hold for a nonzero action at the target.
\end{lemma}
\begin{proof}
If the Hom is cyclic at $y$, its homogeneous layers give
$q_xf=fq_y^a$ for an integer $a\geq1$. The weight identity
$\chi=a\ell(q_y)$ forces $a=1$. Iterating $q_xf=fq_y$ shows
$fR_y=R_xf$. If it is not cyclic at $y$, the endpoint-chain lemma
already makes it cyclic at $x$. For the second assertion, start
with $R_xf$ and cyclicity at $y$; the preceding argument applies
again. Passing to the opposite algebra proves the dual statements.
\end{proof}
```

At `local-ray-restrictions.tex:391–393`, replace the sentence invoking the
cyclic-corner lemma for the reverse `l`:

```latex
We have $f(lf)=q_b^mf\ne0$, so $lf\ne0$. Also $lq_b\ne0$,
since $f(lq_b)=q_b^{m+1}\ne0$. If the Hom of $l$ were cyclic at
both endpoints, Lemma~\ref{lem:primitive-action-generation} would
give $q_yl=lq_b\ne0$ and $\ell(q_y)=\chi$.
Lemma~\ref{lem:primitive-cyclic-corners}(1), applied to $l$ with
its generating reverse $f$, would give $lf=q_y$, $fl=q_b$.
Together with $q_bf\ne0$ these equations put $y$ in $S_b$,
contrary to the one-sidedness of $f$.
```

At lines 442–446, replace the opening generation and two-sidedness
justifications in `nondeep-two-object-return`:

```latex
The equality $el=q_b^a$ with $q_b^{a+1}\ne0$ implies
$q_be\ne0$ and $lq_b\ne0$. Both Homs are generated at $b$ by
Lemma~\ref{lem:primitive-action-generation} and its opposite.
If the Hom of $e$ were cyclic at both ends, that lemma would make
$e$ two-sided, and Lemma~\ref{lem:primitive-cyclic-corners}(1)
would put $y$ in $S_b$. If instead the Hom of $l$ were cyclic at
both ends, we would have $q_yl=lq_b\ne0$ with
$\ell(q_y)=\chi$. Then
$eq_yl=elq_b=q_b^{a+1}\ne0$, so $eq_y\ne0$.
Its weight and the endpoint chain give $eq_y=q_be$; hence $e$
would be cyclic at both ends as well, with the same contradiction.
Thus both Homs are generated only at $b$.
```

At lines 534–545, after the first product `f(al)=q_b²`, and also when
the later product `fv=q_b²` is used, insert:

```latex
The ray $f$ is generating and two-sided. By
Lemma~\ref{lem:primitive-action-generation} its Hom is cyclic at
both endpoints. The displayed reverse product is nonzero, and
$\ell(q_b)=\chi$ is primitive. Thus
Lemma~\ref{lem:primitive-cyclic-corners}(1) supplies a generating
reverse $h$ with $fh=q_b$, $hf=q_c$. Since $q_bf\ne0$, this is
exactly the condition $c\in S_b$.
```

**Proof check:** the auxiliary lemma proves endpoint generation from the
actual cyclic alternative and primitivity. It does not identify cyclicity
with a merely nonzero radical action without that argument. Each use of the
primitive-reverse lemma supplies its nonzero reverse-product hypothesis.

## 14. PA10-6 — omitted comparisons in the faithful supports

**Status:** repaired.

**Placement:** the following are separate local insertions in
`local-ray-restrictions.tex`; each replaces an implicit check, not the
already displayed tree or crown.

After lines 119–123, where the two first arrows occur:

```latex
The support points $a_1,a_2$ are incomparable. An equality
$a_1h=a_2$ or $a_2h=a_1$ with $h$ nonidentity would factor an
ordinary arrow. An identity factor would identify the arrows,
contrary to their belonging to the two different divisor chains.
```

After lines 244–248, in the injective-support crown on
`q_z, α; αq_z, βq_z`:

```latex
There is also no comparison from an upper point to a lower point.
For $\alpha q_z\leq q_z$, $\alpha q_z\leq\alpha$, or
$\beta q_z\leq q_z$, the required left factor has respectively
degree $-\deg_J\alpha$, $-\deg_J q_z$, or $-\deg_J\beta$.
The remaining possibility $h\beta q_z=\alpha$ factors the ordinary
arrow $\alpha$ through the nonidentity local ray $q_z$.
```

At lines 348–350, specify the parameter in the strengthened star assertion:

```latex
Here $q$ is the actual radical generator of $R_c$.
```

At lines 371–372, following the stated comparison `Q_i<Y_j`:

```latex
If $i>j$, an equality $q_b^i h=q_b^j f$ would require a ray in
$A_0(b,y)$ of weight $\ell(f)-(i-j)\chi$. But this Hom is generated
at $b$, and its rays have weights $\ell(f)+a\chi$ for $a\geq0$.
Thus no such comparison exists.
```

After lines 537–547, in the projective-support crown on
`e,q_b e; q_b³,q_b f`:

```latex
For completeness, an upper point cannot lie below a lower point.
An equality $q_b^3h=q_b^t e$ with $t=0$ or $1$ would require a ray
below the generating layer of $A_0(b,y)=R_be$. An equality
$(q_bf)h=e$ would make $e$ proper. Finally
$(q_bf)h=q_be\ne0$ implies $fh=e$: both have the weight of the
unique generating ray $e$, and their products by $q_b$ agree
nontrivially. This is the factorization through $f$ already excluded
by its nonzero reverse product. These exhaust upper-to-lower
comparisons.
```

At lines 338–343, replace the announcement of an unused application of
`representation-transfer` by:

```latex
We use the faithful supports of Definition~\ref{def:faithful-support}.
The finite homogeneous categories are representation-finite by
Lemma~\ref{lem:homogeneous-projection}. Their corners remain so by
Lemma~\ref{lem:endpoint-chains}(1), and their quotients remain so by
fully faithful inflation. These facts apply in particular to the
incidence categories of the faithful supports used below.
```

**Proof check:** all four upper-to-lower possibilities are listed for each
crown. Positivity is used only where the required degree is explicitly
negative; the remaining cases use ordinariness or endpoint generation.

## 15. PA2-2 — the deck-graded category and its finite stages

**Status:** repaired.

**Placement:** insert the first block after
`scalar-normalization.tex:138–143`, the second before its exhaustion
paragraph at lines 318–335, and the last at lines 352–353.

```latex
The category $\mathcal L$ is precisely the graded covering category
for this deck grading. Send $g\widetilde x$ to $(x,g)$; the deck
action is free and the chosen $\widetilde x$ meet all its orbits.
Applying $g^{-1}$ gives
\[
 \mathcal L(g\widetilde x,h\widetilde y)
 =\mathcal L(\widetilde x,g^{-1}h\widetilde y)
 =A_0(x,y)_{g^{-1}h}.
\]
For a subsequent degree $h^{-1}l$ the product degree is
$(g^{-1}h)(h^{-1}l)=g^{-1}l$, so these identifications preserve
composition. Lemma~\ref{lem:homogeneous-projection} therefore applies
to every finite full subcategory of $\mathcal L$.
```

```latex
Here are the finiteness details for the exhaustion. The cover is
connected and locally finite, hence has countably many vertices.
The directed graph of nonidentity morphism lines is locally finite,
and its integer height strictly increases on every edge. The
convex hull of a finite set is finite: an oriented path between two
of its vertices has at most the difference of their heights in
edges, and finite branching leaves finitely many such paths.
The union of these paths is convex, since concatenating paths
through two of its vertices gives a path between original endpoints.

Enumerate the vertices and successively take finite convex hulls
containing the next vertex. Between two such hulls, refine the
inclusion one object at a time. If a missing vertex lies below the
current set, choose a maximal such missing vertex. No omitted
vertex lies between it and a current vertex, so adding it preserves
convexity and adds a source. If none lies below but some lie above,
choose a minimal one above, adding a sink. If neither occurs, add
a vertex incomparable with the current set. The intermediate sets
are therefore finite and convex. Their full categories are directed
by height, thin by Lemma~\ref{lem:lifted-projective-evaluation}, and
representation-finite by Lemma~\ref{lem:homogeneous-projection} and
the covering identification above. Thus every source or sink
extension satisfies the exact hypotheses of
Lemma~\ref{lem:source-basis-extension}.
```

```latex
For a fixed finite set $S$ of objects, restriction is fully faithful
on $\mathcal L$-modules supported in $S$. A map on their restrictions
extends by zero at the other objects; naturality for a morphism
with an endpoint outside $S$ is the equality $0=0$.
The restriction therefore preserves endomorphism rings,
indecomposability and isomorphism classes. The full category on
$S$ is representation-finite by the preceding covering argument,
so only finitely many indecomposable classes supported in $S$ occur.
```

**Proof check:** support restriction is not asserted essentially surjective.
The height bound controls paths between specified endpoints even when a
composite vanishes; it does not require the graph of nonidentity morphisms
to have globally bounded path length.

## 16. PA4-1 — square-zero lifts and the linear map Ψ

**Status:** repaired.

**Placement:** replace the final square-zero remark of
`positive-deformations.tex` by the auxiliary lemma below. Then replace the
proof of `hochschild-mesh-restriction` in
`weights-and-parameters.tex:277–312` by the second block. The ring `R` in
the lemma is a coefficient ring, not an endpoint local ring.

```latex
\begin{lemma}
\label{lem:square-zero-selected-lifts}
Let $R$ be a field or $\Z/4$, let $B$ be a finite free graded
$R$-algebra concentrated in nonnegative degrees with $B_0=S=R^n$,
and let $M_i$ be finite graded
$B$-modules free over $R$. Suppose their graded Hom modules are
free over $R$, vanish in negative degrees, and
\[
 \Ext^2_B(M_i,M_i)_q=0,\qquad
 \Ext^1_B(M_i,M_j)_t=0\quad(q,t>0).
\]
For a normalized relative cocycle $\mu$ of degree $q>0$, the algebra
$B_\mu=(B\otimes_R R[\varepsilon]/(\varepsilon^2),m+\varepsilon\mu)$
has free graded selected module lifts, with $\deg\varepsilon=-q$.
Within these graded lifts they are unique up to a graded isomorphism
reducing to the identity. Every homogeneous original map lifts;
the lifted Hom modules are free over $R[\varepsilon]/(\varepsilon^2)$
with any lifted original homogeneous basis as basis. All choices
may respect additional split weight gradings.
\end{lemma}
\begin{proof}
Use the relative module bar complex. Its terms are projective
$B$-modules: the vertex components of $B$ and $M_i$ are projective
over $R$, and extension from $S$ sends these projectives to
projective $B$-modules. Write a lifted action as
$ma+\varepsilon\nu_i(m,a)$. Its equation is
\[
 \nu_i(ma,b)-\nu_i(m,ab)+\nu_i(m,a)b=m\mu(a,b).
\]
The right side is a bar two-cocycle because $d\mu=0$.
The degree-$q$ $\Ext^2$ vanishing supplies $\nu_i$.
There are no further equations, since $\varepsilon^2=0$.
The difference of two solutions is a bar one-cocycle of degree $q$;
the $\Ext^1$ vanishing makes it the coboundary of a degree-$q$
coordinate change. This gives the asserted uniqueness.

For a degree-$r$ map $f:M_i\to M_j$, write its lift as
$f+\varepsilon g$. Its equation is
\[
 g(ma)-g(m)a=\nu_j(f(m),a)-f(\nu_i(m,a)).
\]
The right side is a one-cocycle of degree $r+q$, by the two action
equations and the $B$-linearity of $f$. Since $r\geq0$, the
$\Ext^1$ vanishing supplies $g$.

Let $F_1,\ldots,F_h$ lift a basis $f_1,\ldots,f_h$ of an original
Hom module. For any lifted module map, subtract the combination of
$F_j$ prescribed by its reduction. The difference is a matrix
$\varepsilon H$. Its linearity says that the reduction of $H$ is
an original module map, hence another combination of the $f_j$.
This proves spanning. In a relation among the $F_j$, reduction
first gives zero constant coefficients. The remaining relation
is $\varepsilon\sum_j b_jF_j=0$. In the ambient matrix module this
is equivalent to $\sum_j b_jf_j=0$, so all $b_j=0$. This proves
freeness even when $R=\Z/4$.
Assign $\varepsilon$ internal degree $-q$ and the opposite of the
cocycle's additional weight. All differentials preserve these
gradings. A solution can be replaced by its required homogeneous
component, proving the last assertion. Actual regular projectives
may be used at projective labels.
\end{proof}
```

```latex
Represent a homogeneous class by a normalized relative cocycle
$\mu$. Apply Lemma~\ref{lem:square-zero-selected-lifts} with $R=k$,
$B=A_0$ and the normalized modules, using
Lemma~\ref{lem:positive-ext-vanishing}. Choose the actual projectives
at their labels and lift the arrows to the selected Hom category.
Give $\varepsilon$ degree $-q$. The mesh errors are
$\varepsilon z_v$ with $z_v\in\C_{q+2}(\tau v,v)$.
Changing the arrow lifts by $\varepsilon f_a$ changes their tuple
by $D_{q+1}f$.

An identification of two choices of module lifts reducing to the
identity transports the arrows and does not change their leading
mesh-error tuple. Replacing $\mu$ by a coboundary-equivalent cocycle
transports along the corresponding algebra isomorphism
$1+\varepsilon h$, which fixes the vertex algebra. Thus the class
$[z]$ depends only on $[\mu]$ and defines $\Psi$.
It is linear: the first-order action equations and arrow-lifting
equations are linear in their corrections and in $\mu$. For two
cocycles choose solutions separately and add the corrections;
these solve the equations for their sum. In a product of lifted
arrows the term containing two corrections is zero. Its error
tuple is consequently the sum of the two tuples. Multiplying all
corrections by a scalar proves scalar compatibility. Choice
independence makes these identities identities on cohomology.

If $\Psi[\mu]=0$, change the arrows to remove the errors. They give
a functor from $\C\otimes k[\varepsilon]/(\varepsilon^2)$ to the
selected Hom category reducing to the identity. On each Hom it is
surjective by nilpotent Nakayama. The target Hom is free by the
lemma, so the kernel is a direct summand. Its reduction is zero,
and nilpotent Nakayama makes the kernel zero. The functor is an
isomorphism. On the actual projective corner it trivializes the
algebra deformation with leading identity, so $[\mu]=0$.
The linear map $\Psi$ is therefore injective.

Lift a basis of the integer ray weights to mesh weights using
Lemma~\ref{lem:integer-weight-lifting}. These give simultaneous
gradings on the selected modules. If $\mu$ has character $\chi$,
give $\varepsilon$ weight $-\chi$ and choose the homogeneous
solutions in the lemma. Then $z_v$ has weight $\chi$ relative
to its row. An object shift changes the row and its correction
equally. Thus $\Psi$ preserves the claimed weights.
Proposition~\ref{prop:residual-correction-spaces} and the distinct
characters $\chi_i$ now give the asserted decomposition and the
one-dimensionality of every nonzero summand.
```

**Proof check:** the ring-general lemma assumes free original Hom modules,
which hold in both intended applications. The positive degree of the map
obstruction is `r+q>0`. Additivity is proved before using the zero-fibre
argument to claim injectivity. No division by `ε` inside the coefficient
ring is used; coefficients are compared in a free matrix module.

## 17. PA6-8 — well-definedness and linearity of Ψ₄

**Status:** repaired.

**Placement:** `integral-deformations.tex:121–143`. Replace its first
basis-lifting explanation by the first paragraph below, and insert the
remaining paragraphs after the construction of the mesh-error tuple, before
the zero-fibre argument. The rest of its presentation and coefficient
compatibility proof remains.

```latex
Apply Lemma~\ref{lem:square-zero-selected-lifts} with $R=\mathcal O$,
$B=A_4$ and $M_i=M_i^{(4)}$. Proposition~\ref{prop:fixed-integral-companion}
supplies the free Hom modules and the required positive Ext vanishings.
Thus the module lifts, arrow lifts and their Hom bases exist over
$\mathcal O[\varepsilon]/(\varepsilon^2)$ with the asserted
freeness. Use actual regular projectives at their labels.

If $\mu$ is changed by a coboundary, transport along its algebra
isomorphism $1+\varepsilon h$. This preserves the leading identity
and the vertex algebra and identifies the resulting constructions.
An isomorphism between two selected module lifts reducing to the
identity has the same effect. The remaining choice of arrow lifts
changes the tuple by $D_{q+1}f$. Hence its cokernel class is a
well-defined function on $\HH^2(A_4)_q$.

It is $\mathcal O$-linear. Given corrections for two cocycles,
their sums satisfy the first-order action and arrow equations for
the sum cocycle. Products of two corrections contain
$\varepsilon^2$ and vanish, so the mesh-error tuples add.
Multiplication of the corrections by any element of $\mathcal O$
similarly multiplies the tuple. Choice-independence proves these
identities on cohomology. The zero-fibre argument below therefore
proves injectivity of this linear map.
```

**Proof check:** coboundary invariance and linearity have separate proofs.
No right inverse to an arbitrary surjection of `Z/4`-modules is assumed.
Coefficient-inclusion compatibility continues to be checked by twice-lifts,
as in the original text.

## 18. PA1-6 — coefficients and independence of almost split sequences

**Status:** repaired.

**Placement:** insert the first block in `graded-category.tex` after the
definition of `k(Γ_A)` at lines 156–167. Insert the second after
`mesh-walk-free` in `scalar-normalization.tex`, with a forward reference
from the first block if desired.

```latex
The presentation is also independent of the chosen almost split
sequences. An isomorphism of two such sequences induces scalars
$\xi,\eta\in k^*$ at their indecomposable end terms. On the middle
term, its diagonal components induce scalars $\lambda_a\in k^*$;
the summands are distinct by Lemma~\ref{lem:square-free}.
Off-diagonal components are radical, so their composites with the
radical sequence maps vanish modulo $J^2$. Thus the displayed
irreducible coefficients change to
\[
 u'_a=\lambda_a u_a\xi^{-1},\qquad
 v'_a=\eta v_a\lambda_a^{-1},\qquad
 c'_{Y,a}=\eta\xi^{-1}c_{Y,a}.
\]
Only the entire relation is rescaled. Together with arrow-base
changes, this proves the asserted independence.
```

```latex
\begin{lemma}
\label{lem:unit-mesh-coefficients}
Every nonzero coefficient system on $\Gamma_A$ can be changed to
coefficients one by rescaling arrows and entire mesh relations.
This holds in every characteristic.
\end{lemma}
\begin{proof}
Work on one connected component. Regard its coefficients as a
multiplicative cellular two-cochain on $K$, assigning $c_{X,a}$
to the triangle with boundary $(\sigma a)a t_X^{-1}$.
An assignment $\phi$ to all edges of $K$ is a one-cochain, with
\[
 (\delta\phi)(X,a)=\phi(\sigma a)\phi(a)/\phi(t_X).
\]
Rescale the path arrow $a$ by $\phi(a)$ and divide the whole mesh
relation at $X$ by $\phi(t_X)$. These operations change its
coefficient to $c_{X,a}(\delta\phi)(X,a)$; the second operation
does not change its relation ideal. There are no three-cells, and
Lemma~\ref{lem:mesh-walk-free} makes $K$ homotopy equivalent to a
graph. Thus its cellular $H^2(K;k^*)$ is zero, so every two-cochain
is a coboundary. Choose $\delta\phi=c^{-1}$ to obtain coefficients
one. The resulting isomorphism fixes objects. In particular the
coefficient-bearing definition of standardness agrees with the
unit-coefficient mesh convention.
\end{proof}
```

**Proof check:** the graph homotopy type supplies vanishing with the abelian
coefficient group `k*`; it is not an assertion that the field is a vector
space of coefficients in this argument. Only the original finite-type
quiver is used, so there is no appeal to the standardness being proved.

## 19. PA7-5 — why kQ is basic

**Status:** repaired.

**Placement:** `main-theorems.tex:87–89`, before applying the preceding
conclusions to `A=kQ`.

```latex
First $kQ$ is basic. Its identity vectors are a complete orthogonal
set of primitive idempotents by Definition~\ref{def:finite-ray-category}.
If two distinct ones $e_x,e_y$ gave isomorphic projectives, there
would be corner elements $f\in e_x(kQ)e_y$, $g\in e_y(kQ)e_x$
with $fg=e_x$ and $gf=e_y$. Conjugation by these inverse elements
identifies the local rings and their radicals. Thus the
middle-radical insertion space $M(f,g)$ is contained in
$\rad(e_x(kQ)e_x)$, and similarly for $M(g,f)$. The ray products
are consequently $[f][g]=[e_x]$ and $[g][f]=[e_y]$.
The required identification $Q\cong\ray(kQ)$ turns these into an
isomorphism between the objects $x,y$ of $Q$, contrary to
skeletality. The primitive projectives are therefore pairwise
nonisomorphic, proving basicness.
```

**Proof check:** `f,g` are arbitrary corner elements; they are not assumed
to be basis elements. Passing to their rays is the step that produces
inverse morphisms in `Q`.

## 20. PA1-2 — the cokernel of the right mesh map

**Status:** repaired.

**Placement:** add this lemma after `graded-realization` in
`graded-category.tex`, and cite it for the simple-top term of the mesh
resolution in the proof of `projective-evaluation` at lines 431–446.

```latex
\begin{lemma}
\label{lem:mesh-simple-tops}
For a nonprojective label $X$, its right mesh map in $\C$ has image
the radical of the representable $\C(-,X)$. Its cokernel is the
simple functor $\C_0(-,X)$. The same conclusion holds for the
boundary map at a projective label.
\end{lemma}
\begin{proof}
Let $p:E_X\to X$ be the original minimal right almost split map,
using $\rad X\to X$ for a projective label. Factorization through
$p$ gives $p\operatorname{Hom}(W,E_X)=J(W,X)$. More generally,
write a map in $J^{n+1}(W,X)$ as a sum of composites with a last
radical factor. Factor that last factor through $p$; its preceding
$n$ radical factors put the resulting map to $E_X$ in $J^n$.
The reverse inclusion follows because $p$ is radical. Hence
\[
 pJ^n(W,E_X)=J^{n+1}(W,X)\qquad(n\geq0).
\]
Passing to initial forms says exactly that the image of the right
mesh map is every positive-degree component of $\C(W,X)$.
The positive-degree ideal is nilpotent and the degree-zero category
has only the identity fields, so this ideal is the categorical
radical. Its quotient in the representable is the indicated simple.
The exactness at preceding terms is
Proposition~\ref{prop:graded-realization}.
\end{proof}
```

**Proof check:** the image statement is proved in every degree, including
the boundary degree zero. Exactness in the middle alone is not used as a
substitute for identifying the cokernel.

## 21. PA3-3 — evaluated meshes are the graded almost split sequences

**Status:** repaired.

**Placement:** `positive-deformations.tex:113–120`, before displaying the
degree-zero shifted sequence.

```latex
At a nonprojective label $i$, Lemma~\ref{lem:mesh-simple-tops} and
Proposition~\ref{prop:graded-realization} give the exact
representable mesh ending in its simple top. Evaluate at the
projective idempotent $e$. This is an exact functor, and that simple
top is killed by $e$, since its label is not projective. We obtain
a short exact sequence with terms $M_{\tau i}$, the middle mesh
summands, and $M_i$, and both maps have degree one.
The right map is right almost split: under the fully faithful
equivalence $\add\C\simeq\modu A_0$, the image on each Hom is its
radical by Lemma~\ref{lem:mesh-simple-tops}, so every non-retraction
to $M_i$ factors through it. It is minimal because its components
are the independent irreducible maps into $i$; an endomorphism of
the middle term fixing that map is the identity modulo its radical
and hence invertible. Thus this is the almost split sequence with
the stated labels. Shifting its terms to make its maps degree zero
gives
\[
 0\longrightarrow M_{\tau i}\langle2\rangle\longrightarrow
 \bigoplus_{Y\to i}M_Y\langle1\rangle\longrightarrow M_i
 \longrightarrow0.
\]
```

**Proof check:** evaluation kills the correct simple, and exactness of
evaluation is used. The shift differences are `2−1=1` and `1−0=1`, in the
paper's convention.

## 22. PA4-3 — restriction of mesh weights to ray weights

**Status:** repaired.

**Placement:** `weights-and-parameters.tex:152–154`, after the sentence
assigning the sum of arrow weights to a projective path.

```latex
Every mesh relation is homogeneous for this weight, since its
two-arrow terms have common weight $\nu_v$. The path quotient
$\C$ therefore has this weight grading, compatible with its
categorical grading. By Lemma~\ref{lem:ray-degree}, a projective
corner in each categorical degree has dimension at most one.
Every nonzero homogeneous ray line is consequently contained in
one weight component. All paths representing that line have its
weight. Proposition~\ref{prop:projective-ray-product}(2) now makes
these weights additive on nonzero ray products. This proves that
restriction is a well-defined homomorphism to $H_{\Z}$.
```

**Proof check:** a ray line need not be introduced as a single chosen path.
Its one-dimensional graded corner is what makes the weight independent of
path representatives.

## 23. PA4-4 — additive source extension and coinvariants

**Status:** repaired.

**Placement:** replace the first paragraph of the proof of
`integral-ray-weights`, `weights-and-parameters.tex:67–79`, by the first
block. In the statement of `poset-weights`, specify that additive weights
may take values in any abelian group, as its existing proof establishes. Insert the second before “Hence W(P) is the quotient of I_X” at
lines 90–91. Keep the subsequent explicit coinvariant calculation.

```latex
Define $U(T)$ by the nonzero-product presentation on morphism lines.
For a source $s$, put $T'=T\setminus\{s\}$ and form the incidence
category $R$ by quotienting $T'$ by the annihilator of
$\rad T(s,-)$ and discarding its zero-support objects, as in
the source-extension construction. This is indeed an incidence
category: choose a basis of each nonzero one-dimensional space
$\rad T(s,y)$ and normalize every surviving morphism to act by one.
Composites then act by one; thinness and directedness identify the
nonzero Hom relation with a partial order. As a quotient of $T'$,
$R$ is representation-finite. Give each surviving old
morphism the weight of its symbol in $U(T')$. These weights are
additive in $R$, because every nonzero product in $R$ is the
corresponding nonzero product in $T'$. Lemma~\ref{lem:poset-weights}
gives object values $u_y\in U(T')$, normalized to zero at one
root $y_D$ in each connected component $D$ of $R$.

The new nonzero-product relations are exactly
$[sy]+[b_{yz}]=[sz]$. They have the universal solutions
$[sy]=c_D+u_y$. Explicitly, send old generators to themselves and
$[sy]$ to $(u_y,e_D)$ in $U(T')\oplus\Z^{\pi_0(R)}$.
Its inverse sends the old group identically to $U(T)$ and $e_D$
to $[sy_D]$. These maps respect all relations and are inverse.
Thus
\[
 U(T)\cong U(T')\oplus\Z^{\pi_0(R)},
\]
preserving the old generators. The sink assertion follows by
opposites. Along the verified exhaustion, each extension is a
direct sum with a free group, so its union $U(\mathcal L)$ is free.
```

```latex
Each homogeneous ray line of $A_0$ lies in one deck degree: the
deck grading is compatible with categorical degree and the latter
projective corner is at most one-dimensional. Starting at a fixed
lift of its source, this line therefore has a unique lifted
morphism line. Nonzero products lift to precisely the nonzero
products of these lines. Consequently the generators of $W(P)$
are the deck orbits of the generators of $U(\mathcal L)$, and
its relations are precisely the deck orbits of the product
relations. Passing to coinvariants of this presentation proves
$W(P)=U(\mathcal L)_G=(I_X)_G$.
```

**Proof check:** the kernel components are those of the annihilator
quotient `R`, as corrected in PA2-1. The argument works with universal
abelian-group values and does not infer an integral conclusion merely from
a multiplicative statement over `k*`.

## 24. PA6-4 — why a first two-sided arrow has a primitive reverse

**Status:** repaired.

**Placement:** replace `integral-partial-lifts.tex:259–272`, from
“Consider next a local nondeep return” through “say a,b,” by the following
lemma. Follow it by “For such a return, write its first and last arrows as
$a,b$. Its coefficient equation is” and retain equation
`nondeep-coefficient-row` and the subsequent row analysis.

```latex
\begin{lemma}
\label{lem:nondeep-boundary-arrows}
For a nondeep return $el=\widehat q_x^2$ with
$\widehat q_x^3\ne0$, where $e,l$ are generating of types
$\mathsf L,\mathsf R$, every ordinary path of $e$ begins with the
same left-sided arrow, and every ordinary path of $l$ ends with
the same right-sided arrow.
\end{lemma}
\begin{proof}
The first arrow of a path of $e$ has a surviving source action,
so it is left-sided or two-sided.
Suppose a path of $e$ begins with a two-sided ordinary arrow
$u:x\to v$, and write $e=uc$. Since $e$ is generating,
Lemma~\ref{lem:generating-paths} makes $u,c$ generating and
excludes $x=v$. The surviving left action on $e$ survives on
$u$. Lemma~\ref{lem:primitive-action-generation} makes the Hom
of $u$ cyclic at both endpoints. Its reverse product
$u(cl)=\widehat q_x^2$ is nonzero and its local character is the
primitive $\chi$. Lemma~\ref{lem:primitive-cyclic-corners}(1)
therefore gives a generating reverse $g$ with
$ug=\widehat q_x$, $gu=\widehat q_v$.
Since
$u(cl)=u(\widehat q_vg)\ne0$, the ray weights and the endpoint
chain give $cl=\widehat q_vg$. Its successor survives because
\[
 u(\widehat q_v^2g)=\widehat q_x^3\ne0.
\]
The product table applied to $e=uc$ makes $c$ left-sided;
$l$ is right-sided by hypothesis. Thus $cl$ is a product of
generating left- and right-sided rays with proper shiftable output
of endpoint layer one. This contradicts
Proposition~\ref{prop:proper-ray-products}(3).
Thus every path begins left-sided.
Lemma~\ref{lem:one-sided-path-coefficients} makes the arrow
independent of the path: the coefficient formula for a path
beginning with $a$ is $X_a$, in the free extension with independent
$X_a$ symbols. Equality of these formulas forces the same $a$.
Passing to the opposite algebra proves the assertion for $l$.
\end{proof}
```

**Proof check:** cyclicity follows from the two endpoint actions and the
primitive-action lemma. The reverse product supplies its separate
nonvanishing hypothesis. The output has layer one because `g` is generating.
The first-arrow uniqueness is used before imposing any crown rows, so the
`X_a` are still independent. The full argument is contained in the stated
lemma, which PA6-3 can cite.

## 25. PA6-7 — the first non-two-sided arrow and its suffix

**Status:** repaired.

**Placement:** `integral-partial-lifts.tex:150–153`, replace the unexplained
cut in the proof of `two-sided-factor-paths` by the following paragraph.

```latex
Read the path of $b$ until its first arrow which is not two-sided.
The nonzero source action on $b$ survives on every prefix. Along
the preceding two-sided arrows it transfers to the source of this
arrow, so that arrow has a nonzero left action and must be
left-sided. The value $u$ of the prefix through it is left-sided:
its source action survives, whereas its target action is zero.
The remaining suffix $v$ is nonidentity, since $b$ is two-sided.
The product $uv=b$ has a surviving successor and two-sided output.
The product table then forces $v$ to be right-sided. This proves
the required factorization of types $\mathsf L,\mathsf R$.
```

**Proof check:** the source action is transferred through each preceding
two-sided arrow before the first other arrow is typed. The suffix is
nonidentity because a left-sided prefix cannot itself equal the two-sided
output. Its type then follows from the complete product table.

## 26. PA5-3 — the successor product table

**Status:** repaired.

**Placement:** `primitive-ray-equations.tex:109–122`, replace the proof of
`successor-substitutions` by the following full check.

```latex
Let $rs=t\ne0$. If $t$ is left-sided, then
$\widehat q_xrs\ne0$, so $r$ is shiftable with a surviving left
action. It is therefore left-sided or two-sided. If $r$ is
left-sided, a successor of $s$ is obtained at its source or its
target. In the first case $rs^+=r\widehat q_ys=0$; in the second
$rs^+=rs\widehat q_z=0$. Thus only $r^+s=t^+$ survives, giving
$d_t=d_r$. If $r$ is two-sided, the transferred middle action
$r\widehat q_ys=\widehat q_xrs$ is nonzero. Hence $s$ has a
left action. It cannot be two-sided, since that would give
$rs\widehat q_z=r\widehat q_ys\ne0$. Thus $s$ is left-sided
and both substitutions survive, giving $d_t=d_r+d_s$.
Opposite multiplication proves the two right-sided cases.

If $t$ is two-sided, $r$ has a left action and $s$ a right action.
Their candidate types are therefore
$(\mathsf L,\mathsf R)$, $(\mathsf L,\mathsf B)$,
$(\mathsf B,\mathsf R)$ and $(\mathsf B,\mathsf B)$.
The second gives
$t\widehat q_z=r\widehat q_ys=0$; the third gives
$\widehat q_xt=r\widehat q_ys=0$. Both are impossible.
In each of the other two cases both substitutions equal $t^+$,
so $d_t=d_r+d_s$. Finally, for unshiftable $t$, any nonzero
successor substitution would be a ray with its endpoints and
weight $\ell(t)+\chi$, contradicting unshiftability. This proves
every row and the unshiftable-output assertion.
```

**Proof check:** all four type pairs with two surviving outside actions
are considered. The coefficient of each surviving substitution is one in
the fixed normalized ray basis, including in characteristic two.

## Dispositions and integration boundary

All 26 findings treated here are **repaired** at proved/agent. No theorem
statement needs weakening, and no obstruction was found in these requested
steps. Auxiliary lemmas expose the precise facts reused between proofs.
The kernel-count correction and the other literal errors already described
in the audit assessment remain separate revision items; this note does not
claim to have edited or validated a revised manuscript.

The required insertion order is the manuscript order. In particular insert
the primitive-action lemma before its local applications, the simple-top
lemma before the Ext argument, the square-zero lifting lemma before either
comparison, and the nondeep boundary-arrow lemma before the coefficient
rows and the map $T\to G_\chi$. The proposed labels are unique to this
repair package. No external research notes or numerical checks are needed
inside the supplied proofs.

## Verification

All 26 requested finding IDs occur once as individual sections. All 41
LaTeX blocks compile together using the frozen manuscript preamble. Every
reference names an existing manuscript label or one of the seven proposed
auxiliary lemmas; no proposed label duplicates an existing one. This syntax
check is separate from the mathematical proof checks above. The TeX diff
against `b72bcb5b6` is empty.

## Canonical implications

The audit's requested mathematical repair arguments now have a single
proof source with exact insertion instructions. Their evidence status is
proved/agent. This note leaves the manuscript, `WRITING-STATE.md`, and
`HANDOFF.md` unchanged. No algebra computation or `data/` output was produced.
