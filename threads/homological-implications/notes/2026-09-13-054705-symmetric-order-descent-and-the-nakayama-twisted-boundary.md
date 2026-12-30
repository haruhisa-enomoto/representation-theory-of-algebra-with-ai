# Symmetric-order descent and the Nakayama-twisted boundary

Date: 2026-09-13T05:47:05+09:00
Agent: /root
Status: proved/agent

The proof has been checked by its author, not independently or by the
owner. The literature inputs below are source-matched. No novelty or
resolution of the universal conjecture is asserted.

## 1. The noncommutative descent theorem

Let R be a commutative regular local ring of dimension d>=2. An
R-order here means an associative unital R-algebra Lambda, finite
free as an R-module, with R acting centrally. Call it symmetric if

    Hom_R(Lambda,R) is isomorphic to Lambda as a Lambda-bimodule.

**Projectivity criterion.** Suppose Lambda is symmetric and L is a
finite Lambda-module which is free over R. If L_p is projective
over Lambda_p for every prime p of R of height at most one, and

    Ext_Lambda^i(L,L)=0 for 1<=i<=d-1,                 (1)

then L is projective over Lambda.

Consequently ARC holds for Lambda if it holds for Lambda_p at
every prime p of R of height at most one. Here ARC for an order
tests all finitely generated modules, not only R-free modules.

**Deformation consequence.** Let k be any field,
R=k[[t_1,...,t_d]], and Lambda a symmetric R-order. For each prime
p put Lambda(p)=Lambda tensor_R kappa(p). If every Lambda(p) with
ht(p)<=1 satisfies Tachikawa II, then

    A=Lambda/(t_1,...,t_d)Lambda

satisfies Tachikawa II. The fibres and A are finite-dimensional
symmetric algebras over their respective fields. A and Lambda need
not be commutative or local as noncommutative rings.

This is an implication with a substantive fibre hypothesis, not a
construction of such a family for every symmetric algebra.
Without the fibre hypothesis, if M were a nonprojective
self-orthogonal A-module, some fibre Lambda(p) with ht(p)<=1 would
have a nonprojective self-orthogonal module of dimension dim_k M
over kappa(p).

## 2. A minimal nonprojective prime detects self-Ext

Write underline Hom for maps modulo those factoring through finite
projective modules. The stable endomorphism module

    E=underline End_Lambda(L)

is finite over R and commutes with central localization. One can
present it as the cokernel of the evaluation map from maps through
a finite free Lambda-module, or as the cokernel of

    Hom_Lambda(L,Lambda) tensor_Lambda L -> End_Lambda(L).

The identity of L_p vanishes in E_p exactly when L_p is projective.
Thus the nonprojective locus NP(L) is the closed set Supp_R E.

Suppose L is not projective and take a minimal prime p of this
nonempty support. By the codimension-one hypothesis, h=ht(p)>=2.
Replace R,Lambda,L by their localizations at p. Now R has dimension
h, L is free over R, and L is projective on the punctured spectrum.
In particular E is a nonzero module of finite length. The other
stable Hom groups involving L and Cohen--Macaulay modules likewise
have finite length whenever the other variable is fixed.

Iyama--Wemyss's Auslander--Reiten duality for an individual module
with small nonprojective locus applies. The whole order is not
assumed to have an isolated singularity. Together with the formula
tau=Omega^(2-h) for a symmetric order, it gives

    E is isomorphic to
    D_0 Ext_Lambda^1(L,tau L)
      = D_0 Ext_Lambda^(h-1)(L,L),                  (2)

where D_0=Ext_R^h(-,R) is Matlis duality on finite-length modules.
The identification in (2) takes place in the stable category of
Cohen--Macaulay Lambda-modules, whose suspension is Omega^(-1).
Its positive morphisms agree with ordinary Ext.

For clarity, the cited duality first gives the finite-length part
of each side. Here all of Ext^1(L,tau L) has finite length: L is
projective at every nonmaximal prime. Thus no finite-length-part
qualification is lost in (2).

Since E is nonzero, Ext_Lambda^(h-1)(L,L) is nonzero. This
contradicts (1), as 1<=h-1<=d-1. It proves the criterion.

Equivalently, a self-orthogonal R-free module over a symmetric
R-order cannot have a nonempty nonprojective locus all of whose
components have codimension at least two.

To obtain the assertion about ARC for all finite Lambda-modules,
let X satisfy its full vanishing hypothesis. Coinduction and the
symmetrizing bimodule isomorphism give

    Ext_Lambda^i(X,Lambda)=Ext_R^i(X,R).

All positive groups on the right vanish. Since R is regular,
finite R-projective dimension and the dual of a minimal resolution
force X to be R-free. The height-at-most-one ARC assumptions make
X_p projective there. The criterion just proved applies to X.

## 3. Lifting the proposed finite-dimensional counterexample

Assume the fibre hypothesis of section 1. Let M be a finite
A-module with Ext_A^i(M,M)=0 for all i>0.

The sequence t_1,...,t_d is central and Lambda-regular.
Auslander--Ding--Solberg's lifting proposition applies to the
module-finite algebra Lambda over the complete local base R.
It gives a finite Lambda-module L such that

    A tensor_Lambda L is isomorphic to M,
    Tor_i^Lambda(A,L)=0 for all i>0.                (3)

Only Ext_A^2(M,M)=0 is needed for this existence statement.
The source explicitly permits noncommutative Lambda.

Since Lambda is R-free, derived associativity identifies

    A tensor_Lambda^L L = k tensor_R^L L.

Equation (3) therefore makes Tor_1^R(k,L)=0. A finite module over
the regular local ring R with this property is free: a minimal
R-free resolution has zero first term. Thus L is R-free.

Every central parameter is regular on the corresponding quotient
of L. In a Lambda-free resolution of L all syzygies are R-free,
because each of the short exact sequences splits over R.
Consequently its reductions along the successive parameters remain
projective resolutions.

Suppose x is the next parameter, C the corresponding intermediate
algebra and N the intermediate lifted module. Reduction of a
projective resolution gives

    Ext_C^i(N,N/xN)
      = Ext_(C/xC)^i(N/xN,N/xN).

If the latter groups vanish for every i>0, the coefficient sequence
0->N --x--> N -> N/xN->0 shows that x acts surjectively on
Ext_C^i(N,N) for every i>0. These Ext modules are finite over
the local base. Nakayama's lemma makes them zero. Starting at M
and ascending the parameters proves

    Ext_Lambda^i(L,L)=0 for every i>0.              (4)

There is no assumption that a generic projective module specializes
to a projective module. The argument lifts the actual hypothetical
self-orthogonal module before examining any fibre.

## 4. Projectivity at primes of height zero and one

Equation (4) localizes. At a height-zero prime p of R,
Lambda_p=Lambda(p); the fibre hypothesis makes L_p projective.

At a height-one prime p, R_p is a DVR. Write pi for a uniformizer.
It is regular on both Lambda_p and L_p. Reduction of a resolution
and the coefficient sequence for multiplication by pi give

    Ext_Lambda(p)^i(L_p/pi L_p,L_p/pi L_p)=0
    for every i>0.

The fibre hypothesis makes L_p/pi L_p projective over Lambda(p).
This implies that L_p is projective over Lambda_p. Here is a
justification which does not assume idempotent lifting over an
uncompleted DVR. Complete R_p and tensor Lambda_p and L_p with
that completion. Idempotents lift over the resulting complete
semilocal algebra, so the projective residual module lifts to a
finite projective module P. Lift its residual isomorphism to a map
P->L_hat. The map is onto by Nakayama's lemma. Its kernel has zero
reduction modulo pi, because L_hat is pi-torsion-free, and hence
vanishes by Nakayama again. Thus L_hat is projective.

Projectivity descends from this central faithfully flat completion.
Explicitly, take a finite free cover of L_p. The obstruction to
splitting it is the cokernel of the induced map to End(L_p), a
finite R_p-module; it becomes zero after completion and is therefore
zero before completion.

We have verified the height-at-most-one hypothesis of section 2.
That criterion and (4) imply L is projective. Its reduction M is
therefore projective over A, proving the deformation consequence.

Without assuming anything about the fibres, a nonprojective M in
section 3 has a nonprojective lift L, since projective modules have
projective reductions. By section 2, NP(L) contains a prime p of
height at most one. The same reduction calculation shows that the
fibre L tensor_R kappa(p) is self-orthogonal; the projectivity-lifting
argument above shows it is nonprojective. Its dimension is the
R-rank of L, namely dim_k M. This proves the precise transport
assertion, and rules out counterexamples confined solely to a
codimension-at-least-two subset of a symmetric formal family.

The fibre hypothesis can also be verified after an algebraic closure
of each residue field, since finite-dimensional self-Ext commutes
with field extension and projectivity descends faithfully flatly.

## 5. What changes for a Frobenius order

For comparison, suppose instead that Lambda is an R-Frobenius
order: its R-dual omega=Hom_R(Lambda,R) is a twisted regular
bimodule, not necessarily the untwisted one. Write nu for the
Nakayama autoequivalence on R-free modules. It can be expressed as
Hom_R(Hom_Lambda(-,Lambda),R), and is isomorphic to tensoring with
omega. It is R-linear, exact, and preserves projectives.

At a minimal nonprojective prime of height h the same transpose
calculation gives

    tau L = Omega^(2-h) nu L

in the stable Cohen--Macaulay category. Thus the forced group is

    Ext_Lambda^(h-1)(L,nu L),                     (5)

not necessarily Ext_Lambda^(h-1)(L,L). In particular the
projectivity criterion remains valid for a Frobenius order if (1)
is replaced by Ext_Lambda^i(L,nu L)=0 for 1<=i<=d-1.
It also applies when nu L is stably isomorphic to L and (1) holds.

The calculation is explicit: Omega^2 Tr L is Hom_Lambda(L,Lambda)
up to projectives; applying Hom_R(-,R) reverses syzygies and gives
tau=Omega^(2-h) nu. The required duals remain R-free, and the
projective and relative-injective objects agree for a Frobenius
order, so these are legitimate stable-category operations.

For the original induced target Lambda_0=T_2(Gamma), nu exchanges
the two corners and need not fix M=Lambda_0 e tensor_Gamma X.
The [two-orbit note](2026-09-12-232235-induced-self-orthogonality-and-the-two-orbit-obstruction.md)
identifies Ext_Lambda_0^i(M,nu M) with
D Tor_i^Gamma(X*,X) for i>0 under the full ARC hypothesis on X.
No vanishing of these Tor groups has been deduced from finite order
of nu. This deformation argument has not removed that
earlier mixed-Tor obstruction.

Adding formal variables to an algebra also supplies no new support
bound. For a finite-dimensional symmetric A and finite M, take
Lambda=R tensor_k A and L=R tensor_k M. Flat base change gives

    underline End_Lambda(L)
      = R tensor_k underline End_A(M).

If M is nonprojective, this module has support all of Spec R.
Its minimal support prime has height zero, not height at least two.
The higher-dimensional duality cannot be invoked to manufacture a
positive self-extension in this constant family.

## 6. A second obstruction in the cyclic-cubic parameter space

The source-free incidence calculation in the previous commutative
proof used more than symmetry of the Frobenius trace. This can be
seen directly for noncommutative cubic symmetric algebras.

Let V=k^e, and let W_cyc be the space of trilinear forms invariant
under cyclic permutation of their arguments. With products

    v w=T(v,w,-),       v phi=phi v=phi(v)s

on k direct_sum V direct_sum V^* direct_sum ks, cyclic symmetry
is enough for associativity and a symmetric Frobenius trace. It
does not imply commutativity. There are

    N_cyc=(e^3+2e)/3

independent coefficient orbits, in every characteristic.

For independent lines [a],[b], impose both ab=0 and ba=0, or
equivalently T(a,b,-)=T(b,a,-)=0. Sending a,b to v_1,v_2 shows
that these are 2e-2 independent linear conditions. The conditions
with third index 1 or 2 agree by cyclic symmetry; for each index
j>=3 the two cyclic coefficient orbits are distinct. Thus this
two-sided incidence is a vector bundle over
P(V) x P(V) minus the diagonal, of total dimension N_cyc.

The noncommutative incidence therefore has relative dimension zero
if its projection is dominant. The commutative incidence in the
[cubic specialization proof](2026-09-13-052312-codimension-two-specialization-for-cubic-frobenius-algebras.md)
instead has relative dimension e-2. In particular a proper divisor
in the cyclic incidence has dimension N_cyc-1 and cannot dominate
W_cyc. The decisive dominance argument for the rank-defect divisors
in that commutative proof cannot be copied here.

This dimension count does not prove that the noncommutative bad
parameter locus has a divisor: other exact pairs might still exist
on the same fibre. Nor does an exact pair in a noncommutative
algebra imply Sega's commutative self-test. Both a replacement
fibre theorem and additional parameter geometry remain necessary.

## 7. Source checks and scope

The local catalog was checked before discovery. The following are
the exact load-bearing literature inputs.

- Osamu Iyama and Michael Wemyss, *Maximal Modifications and
  Auslander--Reiten Duality for Non-isolated Singularities*,
  arXiv:1007.1296v4. The source
  `references/items/arxiv/1007.1296v4/source/arxiv-source.tex`,
  lines 1008–1046, defines the translation and states the stronger
  theorem labelled `ARduality2` for X in CM_1 Lambda, without an
  isolated-singularity assumption on the whole order. Lines
  1303–1317 identify tau=Omega^(2-d) for symmetric orders.
  Regular local rings satisfy the stated equi-codimensional,
  Cohen--Macaulay, canonical-module hypotheses, with omega_R=R.
- Maurice Auslander, Songqing Ding and Oyvind Solberg, *Liftings
  and weak liftings of modules*, J. Algebra 156 (1993), 273–317.
  Page 276 fixes the module-finite, possibly noncommutative algebra
  over a complete commutative local ring. Proposition 1.7, pages
  282–283, lifts a module with vanishing second self-Ext across a
  central regular sequence, with the Tor-vanishing definition of
  lifting. The existing derivative is
  `references/derived/text/benson-auslander-ding-solberg-liftings-and-weak-liftings-of-modules.ocr.txt`.
  The hypotheses, proposition and proof were checked against the
  original images at PDF pages 4,10,11, not accepted from OCR alone.
  The source original remains unchanged; its derivative metadata
  was refreshed after rendering the selected pages.

Osamu Iyama's *Auslander--Reiten theory revisited*, arXiv:0803.2841v2,
source `iyama.tex:1605–1636`, was also checked for the Frobenius
category and symmetric-order duality conventions. Its displayed
Serre-duality statement assumes an isolated singularity for the
whole order; section 2 uses the more flexible Iyama--Wemyss theorem
instead. Both versioned arXiv sources were fetched with the repository
helper, and the current versions were checked on 2026-09-13.

No forward-citation or publication-priority audit is claimed. No
algebra-engine calculation, data/ file or manuscript was produced.

## Canonical implications

The deformation part of the commutative argument has a proved
noncommutative extension for symmetric orders. It is no longer
accurate to treat commutativity as indispensable to that entire
local-to-global step. The fibre hypothesis remains substantial.

The universal class in claim 27 is unresolved. For the original
two-fold induced target, the Nakayama-twisted group (5) recovers the
mixed Tor gap. For general symmetric cubic algebras, the incidence
dimension changes and no replacement for the commutative fibre
self-test has been proved. The campaign objective and resolution
counts are unchanged.
