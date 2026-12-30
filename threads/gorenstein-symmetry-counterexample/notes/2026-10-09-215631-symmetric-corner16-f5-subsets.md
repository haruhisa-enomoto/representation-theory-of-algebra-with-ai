# Cutting the symmetric source before forming an endomorphism ring

Date: 2026-10-09T21:56:31+09:00
Agent: /root/cotilting_construction; /root (durable computation record)

Constructing agent: /root/cotilting_construction, 2026-10-09.
Status: proved/agent for the source interpretation and symmetry
reductions, using verified-computationally F_5 modules, Hom dimensions
and the exact31-case integer-lattice calculation. No independent
mathematical audit or owner check.


Let E and W be the explicit rational algebra/module certificate in
 data/gorenstein-symmetry-counterexample/socle-free-rational-bridge.json.
It gives dim E=200 and dimvec W=(48,32,32,19), with Hom_E(X,W)=0 for the
ff-simple X. Set p=ff and B=pEp. Inside the given bound-quiver algebra put

    a=t1_f u1_f,
    b=t2_f u2_f,
    c=t1_f t2_e w u1_e u2_f.

QPA verifies the presentation

    B≅Q⟨a,b,c⟩/(a²,b²,c²,ab−ba,ac+ca,bc+cb).

Indeed all six relations vanish, and the eight ordered monomials
1,a,b,c,ab,ac,bc,abc have distinct nonzero reduced path supports in E.
They are therefore independent and exhaust the known dimension8 corner.
The nonconstant normal forms have respective coefficients1,1,1,1,6,6,36.
These are rational computations; no assertion is made in characteristic2
or3 from these path representatives.

The Frobenius form selecting the coefficient of abc has Nakayama map
negating a,b and fixing c. The symmetric trivial extension S_0=T(B) has
the explicit16-dimensional presentation

    Q⟨a,b,c,d⟩ /
      (a²,b²,c²,d²,ab−ba,ac+ca,bc+cb,ad+da,bd+db,cd−dc).

The new generator d spans the dual-bimodule generator. The d-ideal has
basis d,ad,bd,cd,abd,acd,bcd,abcd and is the B-dual under the Frobenius
identification; its square is zero. Thus this presentation is the actual
trivial extension, not a guessed symmetric deformation.

Restrict the given W to the p corner to obtain W_p of dimension19, and
inflate it to S_0 by making d act as zero. The script transports the
actual opposite-path actions from the saved Eop module, and QPA's checked
module constructor verifies the corner relations. Let U=S_0/soc(S_0),
the15-dimensional cosyzygy of the unique simple. The new generator is

    G_0=S_0⊕W_p⊕U.

Before taking its endomorphism algebra, QPA decomposes W_p and removes
repeated indecomposable summands. The source-module dimension before that
basic reduction is50. This changes the source and module category from
the large symmetric construction; no inherited selforthogonality or
syzygy-pair exclusion is assumed for W_p.

There is also a source interpretation. For the unreduced triangular
Lambda and its induced symmetric witness M, the lower-p corner of
S=Lambda⋉D Lambda is T(pEp). Since N=W⊕Ep and the lower component of
nu_Lambda Z is D(Ep)⊗_E(Ep/X), restriction identifies

    pM≅W_p⊕(T(B)/soc T(B)).

The dual ideal acts trivially on W_p and by the quotient of its regular
action on the second summand. Thus G_0 is obtained by cutting the symmetric
source first, then adjoining its full corner regular module.

Generic engine conversions over Q and generic trivial-extension construction
were not used after their exact limitations were identified. The generic
structure-constant conversion rejected the rational field; the generic
trivial-extension calculation requested19.6GB and was stopped by a16GB
address-space guard. The explicit presentations above leave all quotient,
module, Hom, decomposition, and resolution operations with QPA. They do not
reimplement the module category.

## Exact F5 computation and complete subset exclusion

The generic QPA decomposition route also requires a finite coefficient
field. For this new source-corner experiment, reduce the displayed W
matrices modulo5. Every saved denominator belongs to
{1,2,3,4,6,12,18,24}, so the reduction is defined. QPA checks the resulting
module relations directly. No rational ARC or Tachikawa assertion is
transferred to positive characteristic.

Running `experiments/gorenstein-symmetry-counterexample/check_symmetric_corner16_F5.py` gives, in6.7 seconds, a decomposition of the
19-dimensional corner module into three pairwise nonisomorphic
indecomposables of dimensions1,9,9. Along with the regular16-dimensional
module and U of dimension15, the basic generator consists of modules of
sizes

    [16,15,1,9,9].

The exact Hom matrix, with rows targets and columns sources, is

    [[16,15,1,9,9],
     [15,15,4,13,17],
     [1,1,1,3,4],
     [9,9,4,19,22],
     [9,9,3,19,19]].

Its entries sum to246. Both integer-lattice necessary conditions for finite
regular injective dimension fail. Hence this full endomorphism algebra
has both regular injective dimensions infinite, without computing its
multiplication table.

The script the same reproduction program then checks all31 nonempty subsets
of these five modules. Exactly22 subsets have at least two nonprojective
summand types; every one fails both lattice tests. The other nine subsets
are the regular module alone, each individual nonprojective, and the four
pairs of the regular module with one nonprojective. Each of those nine
satisfies Gorenstein symmetry by the one-complement theorem (or the
selfinjectivity of the source regular endring). Thus no generator formed
from this complete31-case module family supplies a GSC counterexample.

The exact QPA action matrices and Hom dimensions are stored in
corner16_F5_modules.json; the integer-lattice witnesses are in
corner16_F5_subset_lattice.json. The two outputs are under `data/gorenstein-symmetry-counterexample/`.
[The computation manifest](../../../results/gorenstein-symmetry-counterexample/symmetric-corner16-F5.md)
gives their regeneration command, dependencies and exact scope.
The input field is F5, QPA is version0.1.0, matrices act on the right, and
paths multiply in traversal order. An address-space guard of16GB was active.
No final End conversion or DA-resolution computation was needed after the
Cartan exclusion. These finite results do not exclude other fields or
other modules over the16-dimensional symmetric source.


The following exact witnesses record the first fractional entry of C^(-1)C^t
and (C^t)^(-1)C for each excluded subset. Indices are zero-based in the
module order [16,15,1,9,9]; masks are sums of2^i.

| Mask | End dimension | First column-lattice witness (i,j,value) | First row-lattice witness |
|---:|---:|---|---|
| 6 | 21 | (0, 0, '-1/11') | (0, 0, '14/11') |
| 7 | 69 | (0, 1, '135/11') | (1, 1, '14/11') |
| 10 | 56 | (0, 0, '29/42') | (0, 0, '17/14') |
| 11 | 120 | (0, 1, '10/7') | (1, 1, '17/14') |
| 12 | 27 | (0, 0, '10/7') | (0, 0, '3/7') |
| 13 | 63 | (0, 1, '2/25') | (0, 1, '-1/15') |
| 14 | 69 | (0, 0, '-1/18') | (0, 0, '17/18') |
| 15 | 135 | (0, 1, '127/9') | (1, 1, '17/18') |
| 18 | 60 | (0, 0, '-1/33') | (0, 0, '17/11') |
| 19 | 124 | (0, 1, '80/11') | (1, 1, '17/11') |
| 20 | 27 | (0, 0, '3/7') | (0, 0, '10/7') |
| 21 | 63 | (0, 1, '-1/15') | (0, 1, '2/25') |
| 22 | 73 | (0, 0, '-12/71') | (0, 0, '68/71') |
| 23 | 139 | (0, 1, '644/71') | (1, 1, '68/71') |
| 24 | 79 | (0, 0, '41/19') | (1, 1, '41/19') |
| 25 | 131 | (0, 1, '-27/223') | (0, 2, '-27/223') |
| 26 | 142 | (0, 0, '62/63') | (0, 0, '17/14') |
| 27 | 224 | (0, 1, '-76/21') | (1, 1, '17/14') |
| 28 | 94 | (0, 0, '40/11') | (0, 0, '40/11') |
| 29 | 148 | (0, 1, '1/17') | (0, 1, '1/17') |
| 30 | 162 | (0, 0, '3/112') | (0, 0, '27/28') |
| 31 | 246 | (0, 1, '349/28') | (1, 1, '27/28') |


The standalone reproduction command, from the repository root, is

    uv run python .research-scratch/gorenstein-symmetry-counterexample/2026-10-09-renewed/cotilting/`experiments/gorenstein-symmetry-counterexample/check_symmetric_corner16_F5.py`
    uv run python .research-scratch/gorenstein-symmetry-counterexample/2026-10-09-renewed/cotilting/the same reproduction program

The first script reads only the durable W certificate named above and the
installed QPA package; it imports no experiment file. It reconstructs E,
verifies the corner paths and monomial basis, transports the reduced W
matrices, constructs S_0, decomposes the module and computes the exact Hom
matrix. The second performs only the31-case integer-matrix test. No source
or final algebra/module operation is reimplemented outside QPA.

## Canonical implications

The stated31-case generator family over F_5 is closed. This does not
exclude extensions between its nonprojective summands, which give new
modules outside the enumerated family, or transport the rational
source's selforthogonality to characteristic five.
