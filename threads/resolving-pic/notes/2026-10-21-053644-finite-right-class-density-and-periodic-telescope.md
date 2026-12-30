# Finite right-class density and the periodic restriction gap

Date: 2026-10-21T05:36:44+09:00
Agent: /root/tensor_goodness; integrated by /root
Status: `proved/agent`, using the Krause–Solberg results identified below.
Not independently audited or owner-checked.

The finite-to-all-modules theorem is an input from claim 34 and the
[Krause–Solberg source match](2026-10-21-053353-krause-solberg-large-pairs-and-finite-tests.md). It is not rechecked here. The purpose is
to isolate what is needed to bring an all-modules periodic pair back to
finite modules, and to exhibit explicitly why the usual periodic pair
does not retain it.

## A criterion over arbitrary Artin algebras

Let G be an arbitrary Artin algebra and (L,R) a complete hereditary
cotorsion pair in Mod G. Write L_f=L intersect mod G and
R_f=R intersect mod G. Suppose that the core is Add D for a finite
G-module D. Here Add permits arbitrary sums and summands; add permits
finite sums and summands. Write lim F for the class of all filtered
colimits of objects of a finite-module subcategory F, with colimits taken
in Mod G.

**Proposition.** The condition

    R = lim R_f                                             (1)

implies that (L_f,R_f) is a complete hereditary cotorsion pair in mod G,
with core add D. If R is closed under filtered colimits, then (1) is
also necessary for completeness of the restricted pair.

Thus, for a right class closed under filtered colimits, finite
completeness is equivalent to finite right-class density (1).

**Proof.** Assume (1). Krause–Solberg, Corollary 2.5, applied to R_f,
gives a complete hereditary finite pair (C,R_f), and says that its
all-modules left class is lim C. The all-modules right class is R, so
uniqueness of the left orthogonal implies L=lim C. A finite module in
lim C is a summand of an object of C: apply their Lemma 1.1 to its
identity map. Hence L_f=C. The finite core is

    (L intersect R) intersect mod G = Add D intersect mod G = add D.

For the last equality, the inclusion of a finite summand into an
arbitrary sum of copies of D factors through a finite subsum, and the
retraction restricts to that subsum.

Conversely suppose the restricted pair (L_f,R_f) is complete hereditary
and R is closed under filtered colimits. Krause–Solberg, Theorem 2.4,
gives

    lim R_f = (L_f)^perp

in Mod G. Since L_f is contained in L, we have
R=L^perp contained in (L_f)^perp=lim R_f. Closure of R under filtered
colimits gives the reverse inclusion. This proves (1). QED.

The closure hypothesis is part of the converse. Completeness of the
finite restriction alone does not identify an arbitrary large pair with
the large pair induced from its finite restriction.

This proposition applies in the full Artin scope to the periodic
extension G=A tensor_R Lambda_R from claim 16. A finite G-module is
exactly a two-periodic complex with finite A-module components. Therefore
an all-modules pair with core the contractible complexes on Add T and
with (1) supplies exactly the missing finite pair, with contractible
add T core. Conversely the extension of any successful finite pair has
these properties by Krause–Solberg. This is an exact reformulation of
the required ascent, not a proof of ascent.

## A finite filtration generator is equivalent to density

The construction was proposed by /root and completed by
/root/tensor_goodness; it has not been independently audited.

Let (L,R) be any complete hereditary cotorsion pair in Mod G for an
Artin algebra G. The finite-core assumption is unnecessary for the
following characterization. Put R_f=R intersect mod G. Then the following
are equivalent:

1. R=lim R_f.
2. R=filt(Add W) for some finite W in R.

No preliminary closure of R under filtered colimits is assumed. Either
condition implies that closure, and that the pair is induced from its
finite restriction. Consequently, under the finite-core hypothesis of
the proposition above, either condition gives the desired finite pair
with the same additive core.

**Proof of 1 implies 2.** The proposition and Krause–Solberg Corollary
2.5 give a finite pair (C,R_f). Let G/rad G->Y be a finite special
R_f-preenvelope. Their Theorem 2.4 gives
lim R_f=filt(Add Y). Take W=Y.

**Proof of 2 implies 1.** Put F=filt(add W), where filt includes direct
summands. Since R is extension- and summand-closed, F is contained in
R_f. Krause–Solberg Lemmas 1.2 and 1.3 give

    R=filt(Add W)=filt(lim add W) contained in lim F.

If N is finite and lies in R, its identity factors through a finite
object of F by Lemma 1.1. Therefore N is a summand of an object of F,
so N belongs to F. We obtain R_f=F and R contained in lim R_f.

For each finite G-module M, choose a large left R-approximation
u:M->R_M; completeness permits it to be a special monomorphism.
Since R_M belongs to lim R_f, Lemma 1.1 factors u as

    M --v--> F_M --w--> R_M,      F_M in R_f.

Every map M->R' with R' in R_f factors through u, hence through v.
Thus v is a finite left R_f-approximation. It is even monic because
wv=u is monic, although this observation is not needed for covariance
finiteness. The class R_f is coresolving, as the intersection of a
coresolving class with finite modules. Corollary 2.5 therefore gives a
complete hereditary finite pair (C,R_f).

Let G/rad G->Y be a finite special R_f-preenvelope. Theorem 2.4 gives

    lim R_f=filt(Add Y).

We already know Y belongs to R_f=F=filt(add W). Choose one finite
W-filtration of which Y is a summand. Arbitrarily many copies of this
same filtration still have its fixed finite length, now with factors
in Add W. Taking summands shows Add Y is contained in filt(Add W)=R.
Since R is extension- and summand-closed, filt(Add Y) is contained in R.
This proves lim R_f contained in R and completes the argument. QED.

The fixed-filtration-length point in the last paragraph is deliberate:
the proof does not assume that an arbitrary coproduct of objects with
unbounded filtration lengths belongs to filt(Add W).

For periodic ascent this yields an equivalent large-category existence
target: a complete hereditary pair with the required contractible Add T
core and a right class filt(Add W) for some single finite periodic W.
The original acyclic example shows that its standard right class does
not have such a W; it does not refute existence of another pair.

## The standard right class is closed under filtered colimits

Let (Ahat,Bhat) be the all-modules extension of the finite pair (C,V).
For the standard periodic pair whose right class is

    Psi(Bhat) = {acyclic two-periodic complexes with cycles in Bhat},

the needed closure under filtered colimits holds. Filtered colimits of
modules are exact, so cycles and homology commute with them; Bhat itself
is closed under filtered colimits by the Krause–Solberg theorem cited above. Consequently the proposition says that finite restriction of
this standard pair succeeds exactly when

    Psi(Bhat) = lim(Psi(Bhat) intersect finite complexes).   (2)

The right-hand side in (2) is a filtered-colimit class in the module
category of the periodic extension. It is not a statement solely about
the two components or solely about the two cycle modules.

For reference, Holm–Jorgensen, arXiv:1902.02387v2, Theorem B, gives the
standard hereditary pairs. The set-generated pair with right class
Psi(Bhat) is complete by the more precise completeness theorem in the
same paper, local source lines 1703–1726. No pure-quotient hypothesis is
needed for this one of the two pairs. The other induced pair has an
additional completeness hypothesis in that source. None of these
statements establishes (2).

## An explicit acyclic object which has no finite acyclic density

Let k be any field and A=k[epsilon]/(epsilon^2). Work in all two-periodic
A-complexes, with indices in Z/2 and differential d_i:X_i->X_(i-1).
Write S_i(M) for a stalk and D_i(M) for a disk. Let Ac denote all acyclic
two-periodic complexes.

The two finite stalks S_0(A), S_1(A) generate a complete hereditary
cotorsion pair

    (L,Ac).                                                (3)

Indeed, the disk presentations give

    Ext^1(S_i(A),X) = H_(i-1)(X),

up to the fixed harmless disk index. Thus Ac is their right orthogonal.
The set-generated cotorsion-pair theorem gives completeness; the right
class is coresolving, hence the pair is hereditary. It is the usual
periodic dg-projective pair in this case.

Its core is precisely the contractible complexes on Add A. To see this,
disks D_i(M) belong to Ac for arbitrary M. The disk adjunction then
implies that an object of L has projective A-module components. If X
also lies in Ac, the canonical degreewise split sequence involving the
contractible cone of its identity splits because the shifted X still
lies in Ac and Ext^1(L,Ac)=0. Equivalently its identity is null-homotopic.
Thus X is contractible. Conversely contractible complexes on projective
A-modules are projective objects in the periodic module category, and
belong to L intersect Ac.

Define a two-periodic complex Q with one free A-generator e_n for every
integer n>=0, placed in degree n modulo 2:

    Q_0 = direct sum over m>=0 of A e_(2m),
    Q_1 = direct sum over m>=0 of A e_(2m+1),
    d(e_0)=0,      d(e_n)=epsilon e_(n-1) for n>=1.

Let p:Q->S_0(k) send e_0 to 1 and all other cells to zero. This is an
epimorphism of complexes. Its homology is

    H_0(Q)=k,      H_1(Q)=0,

and p induces the stated H_0 isomorphism. Let K=ker p. Explicitly,

    K_0 = epsilon A e_0 + direct sum over m>=1 of A e_(2m),
    K_1 = direct sum over m>=0 of A e_(2m+1).

Thus K is acyclic. The cell filtration of Q has factors S_(n mod 2)(A),
so Q belongs to L. Hence

    0 -> K -> Q -> S_0(k) -> 0                             (4)

is a large special L-precover of the finite stalk.

We now show directly that

    K is not a filtered colimit of finite acyclic complexes. (5)

First, every morphism h:Z->Q from a finite acyclic complex Z is
null-homotopic. Since Z has finite components, h uses only finitely many
cells e_0,...,e_N. Write h_j:Z_(j mod 2)->A for its coefficient in cell
e_j. The chain-map equations are

    h_j d_Z = epsilon h_(j+1),      h_(N+1)=0.

At the highest cell, h_N d_Z=0. Acyclicity of Z says that h_N vanishes
on the kernel of the outgoing differential, so h_N factors through
that outgoing differential. The module A is injective over itself.
Extend the resulting map from the image of that differential to all
of the opposite component of Z, obtaining a map s_N to A. Use s_N as
the cell-e_N component of a homotopy. Subtracting d_Q s+s d_Z kills
h_N and changes only cell N-1, by a multiple of epsilon s_N.
Descending induction kills every cell. At cell zero there is no lower
cell because d_Q(e_0)=0. This gives the required finite homotopy.

Now define

    f:S_0(k)->K,       f(1)=epsilon e_0.

The composite f:S_0(k)->Q is not null-homotopic. Any A-linear map
k->Q_1 lands in the annihilator of epsilon, which is epsilon Q_1.
The differential of Q vanishes on epsilon Q_1. Since the differential
of the stalk is zero, every possible homotopy produces the zero map,
whereas f is nonzero.

If f factored through a finite acyclic Z, its composite into Q would
be null-homotopic by the preceding paragraph. This is impossible.
Krause–Solberg Lemma 1.1 characterizes a filtered-colimit class by
factorization of every map from a finitely presented module through
one of its finite objects. The finite stalk S_0(k) and f violate that
criterion, proving (5).

Consequently

    Ac != lim(Ac intersect finite complexes).

In particular, the complete hereditary big pair (3), although generated
by two finite modules and having the required finite additive core,
does not restrict to a complete finite pair.

## Finite cells explain why finite presentability does not suffice

Let Q^[n] be the finite subcomplex on e_0,...,e_n and let
K^[n]=ker(Q^[n]->S_0(k)). Each Q^[n] belongs to L and already maps
surjectively onto the finite target. Nevertheless

    H_(n mod 2)(K^[n]) = k,
    H_(1-n mod 2)(K^[n]) = 0.

The surviving class is epsilon e_n, also for n=0. The next cell kills
it because d(e_(n+1))=epsilon e_n, but introduces the next surviving
class epsilon e_(n+1). Thus every transition map on these homology
groups is zero, and their filtered colimit is zero, although no finite
stage has acyclic kernel.

This distinguishes the two relevant finite statements. A finite target
can be covered using finitely many cells. Specialness of that cover asks
for vanishing of a kernel obstruction, and that vanishing can occur
only in the filtered colimit. Even a finite set of finitely presented
orthogonality tests does not make vanishing descend to one finite stage.

The old finite parity obstruction is consistent with this explicit
description: a finite degreewise-projective Q' with H_0(Q')=k and
H_1(Q')=0 would have odd Euler length, although both components have
even length. The direct non-density proof above is stronger information
about a specified large object K and a specified finite map into it.

## The finite Add-filtration description is also lost

The Krause–Solberg extension of a finite pair has a particularly strong
description: each class is filt(Add W) for a suitable finite module W,
where filt permits finite filtrations and direct summands. This cannot
hold for Ac in the example, with any finite acyclic W.

Indeed, their Lemmas 1.2 and 1.3 give

    filt(Add W) = filt(lim add W) contained in lim(filt(add W)).

Finite filtrations and summands of finite acyclic complexes are finite
acyclic complexes. Thus filt(Add W) is contained in
lim(Ac intersect finite complexes), which does not contain K. Therefore
there is no finite acyclic W with Ac=filt(Add W).

This is a genuine loss under the standard periodic lift. At the base,
the pair is simply (Proj A,Mod A), induced from (proj A,mod A), with
core Add A and ordinary resolution bound zero on its finite left class.
The right base class even consists of sums of the two finite module
types A and k, by the elementary decomposition of a vector space with
a square-zero endomorphism. Yet the periodic acyclic class has neither
finite right-class density nor a finite Add-filtration generator.

## Scope of the conclusion

This does not rule out the desired Frobenius goodness ascent. For this
example the periodic tensor core is the regular extended algebra and
is good through its projective pair. The result identifies what is
missing from the standard lift and gives a precise property a different
large pair must retain: finite right-class density, equivalently a finite Add-filtration
generator for the right class.

Existence of such a different pair for every good T remains open. The
density criterion is a reformulation of finite restriction, not a new
counting inequality or a resolution of PIC.

## Sources and provenance

Henning Krause and Oyvind Solberg, *Applications of cotorsion pairs*,
J. London Math. Soc. (2) 68 (2003), 631–650,
DOI 10.1112/S0024610703004757.
Local text:
`references/derived/text/krause-solberg-applications-cotorsion-pairs-2003.txt`.
The lead supplied and visually checked the relevant source match;
no independent audit was requested or performed here.

* Definition 2.1, printed p.635, includes completeness and orthogonality
  in all positive Ext degrees.
* Theorem 2.4 and Corollary 2.5, printed pp.637–638, give the extension
  and restriction criterion used above; local text approximately
  lines 412–498.
* Lemmas 1.1–1.3, printed p.633, give finite-map factorization and
  finite-filtration compatibility with filtered colimits.

Henrik Holm and Peter Jorgensen, *Model categories of quiver
representations*, arXiv:1902.02387v2, primary source
<https://arxiv.org/abs/1902.02387v2>.
Local TeX: `references/items/arxiv/1902.02387v2/source/arxiv-source.tex`.
Theorem B at lines 991–1007; the separate set-generation completeness
statement and proof are at lines 1703–1726. These support the standard
large periodic construction, not finite completeness.

The explicit cells, acyclic kernel, nonfactorization map, homotopy
elimination, and finite-filtration obstruction above are the constructing
agent's argument. No computation or data/ output was used.

## Canonical implications

Finite right-class density is equivalent to a right class generated by
finite filtrations in Add of one finite module, with summands allowed.
For large pairs whose right class is closed under filtered colimits,
these are also equivalent to completeness of the finite restriction. This
gives a precise finite-restriction condition for the Frobenius-extension
ascent of claim 16. The standard periodic pair can fail that condition
even with a finite generating set and the required core; its right class
also loses every finite Add-filtration generator. Existence of a different
successful pair, and resolving PIC, remain open.
