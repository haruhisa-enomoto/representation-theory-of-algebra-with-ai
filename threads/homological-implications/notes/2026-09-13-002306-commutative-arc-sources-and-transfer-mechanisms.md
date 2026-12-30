# Commutative Auslander–Reiten results and their use in the projectivity attack

Date: 2026-09-13T00:23:06+09:00
Agent: /root

## Conclusion and scope

Kimura's normal-ring theorem supplies useful projectivity arguments, but
does not settle the Artinian case. Its most useful connection to the
current attack is through lifting modules across regular-sequence
quotients. A second connection is through complete-intersection dimension
and cohomological persistence. These can supply commutative inputs to the
[bicharacter-twist theorem](2026-09-13-000457-bicharacter-twists-and-tachikawa-for-quantum-complete-intersections.md),
not a reduction of every finite-dimensional algebra to those inputs.

This note assumes familiarity with Ext, Tor, syzygies, and local rings.
Except when discussing twists, rings are commutative Noetherian and
modules are finitely generated. Write ARC(R) for the assertion

    Ext_R^i(M,M direct_sum R)=0 for every i>0  =>  M is projective.

For local R, projective means free. Put M*=Hom_R(M,R), and let Tr M be
the Auslander transpose, the cokernel of the dual of a finite free
presentation. Stable Hom means Hom modulo maps through finite free
modules. Positive Tate Ext agrees with ordinary Ext for totally
reflexive modules; its nonpositive degrees do not.

The exact literature statements below have status proved/literature,
with versioned source locators. The deductions using our twist theorem
have status proved/agent and inherit that theorem's unaudited status.
No novelty claim is made. Proposed additional inputs remain open; the
universal conjecture is not resolved.

## 1. What the normal-ring theorem does

[Kaito Kimura, *Auslander–Reiten conjecture for normal rings*,
2304.03956v1](https://arxiv.org/abs/2304.03956v1), proves:
if R satisfies Serre's condition (S2), then ARC holding locally at primes
of height at most one implies ARC(R). In particular, every normal
Noetherian ring satisfies ARC. Here (S2) means
depth R_p >= min(2, height p) at every prime p. See
source,
lines 440–456.

The principal progression is:

- Huneke–Leuschke: locally excellent Cohen–Macaulay normal rings
  containing Q, and their stated regular-sequence quotient classes.
- Araya: Gorenstein normal rings, using stable duality.
- Kimura–Otake–Takahashi: all Cohen–Macaulay normal rings.
- Kimura: all normal Noetherian rings, replacing the canonical-module
  argument by one using a dualizing complex.

These are established commutative results, not new implications proved
in this repository. Precise sources are listed below. The first two
entries are complementary earlier results, not a linear inclusion of
the two classes.

For finite-dimensional commutative algebras, normality alone gives only
products of fields. Also, every prime of an Artinian ring already has
height zero. Thus Kimura's codimension-one reduction does not reduce
the Artinian case to a smaller set of localizations.

### Why the dimension matters

Over a d-dimensional Gorenstein local ring, for maximal Cohen–Macaulay
modules M and N locally free away from the maximal ideal, Araya uses

    Ext_R^d(stable Hom_R(N,M),R) = Tate Ext_R^(d-1)(M,N).

Consequently vanishing of Tate Ext_R^(d-1)(M,M) forces M free. For d>=2
this is a positive self-extension. For d=1 it is the stable endomorphism
group, and for d=0 it is Tate Ext in degree -1. See Araya's
source,
lines 224–248, and Kimura's explicit discussion, lines 328–340.

This explains, rather than removes, the degree obstruction in the
[two-fold trivial-extension attack](2026-09-12-232235-induced-self-orthogonality-and-the-two-orbit-obstruction.md).
Positive self-orthogonality does not supply the negative or mixed
groups needed by these dualities. Simply replacing an Artinian local
ring R by R[[u,v]] does not repair this: a nonfree module extended from
R remains nonfree at the nonmaximal prime mR[[u,v]], by faithfully flat
descent. The required local freeness on the punctured spectrum fails.

## 2. A usable bridge: regular-sequence lifting

Huneke–Leuschke prove the following descent result. Let S be a complete
local ring, x a nonunit nonzerodivisor, and R=S/(x). Then

    ARC(S)  =>  ARC(R).

The mechanism is important. Ext_R^2(M,M)=0 allows M to lift to a finite
S-module N such that x is N-regular and N/xN=M. The lifting criterion
is attributed to Auslander–Ding–Solberg, Proposition 1.6. Rees
isomorphisms, long exact sequences, and Nakayama's lemma then lift all
the required self-Ext and regular-module Ext vanishings. ARC(S) makes
N free, and hence M free. The complete statement and proof are in
Huneke–Leuschke's source,
lines 225–240. Their finite-range version requires at least degrees
one and two. The original Auslander–Ding–Solberg paper has not been
independently checked in this reading; the cited evidence here is
Huneke–Leuschke's stated and proved lemma.

### Consequence for twists

Let k be any field, let B be a finite-dimensional commutative local
k-algebra with a Z^r grading, and let c:Z^r x Z^r -> k^times be a
bicharacter, meaning that it is multiplicative in each additive
argument. Denote by B^c the algebra with product
b_s * b_t=c(s,t)b_s b_t on homogeneous elements. Suppose that

    B is isomorphic to S/(x_1,...,x_l),

where S is a complete normal Noetherian local ring and the x_i form an
S-regular sequence. Then ARC(B^c) holds.

Indeed, Kimura gives ARC(S). Apply the lifting lemma successively down
the regular sequence; each intermediate quotient is complete. This
gives ARC(B). The twist theorem gives ARC(B^c). The regular sequence
need not be homogeneous: the grading is required on B, not on S.
This deduction has status proved/agent, dependent on the twist theorem.

The missing input for an arbitrary B is the existence of such a
presentation. It cannot be presumed. Huneke–Leuschke explicitly warn
that not every Artinian local ring belongs to the relevant deformation
class; see their source, lines 177–190. This is a conditional family
consequence, not a universal reduction. No new family of normal
deformations is constructed here.

## 3. Complete-intersection dimension and persistence

[Ghosh–Samanta, *Auslander–Reiten conjecture for modules whose (self)
dual has finite complete intersection dimension*,
2405.01497v3](https://arxiv.org/abs/2405.01497v3), gives two relevant
criteria. For a local ring R of depth t:

1. If Ext_R^i(M,R)=0 for 1<=i<=t, one positive even self-Ext vanishes,
   and M* has finite complete-intersection dimension, then M is free.
2. If the same regular-module Ext range and all positive self-Ext
   vanish, End_R(M) has finite complete-intersection dimension, and
   either M or M* has finite Gorenstein dimension, then M is free.

See the
source,
lines 255–285, 510–523, and 574–588. Finite complete-intersection
dimension of a module L means there is a diagram R -> R' <- Q, where
R -> R' is flat local, Q -> R' is surjective with kernel generated by
a Q-regular sequence, and L tensor_R R' has finite projective dimension
over Q. It does not require R itself to be a complete intersection.

In the second criterion, End_R(M) is an R-module. The hypothesis is
not finite global dimension of the endomorphism ring. Over an Artinian
Gorenstein ring, the Gorenstein-dimension requirement is automatic.
Thus proving finite complete-intersection dimension of End_R(M) for
a self-orthogonal module would suffice there. It is not an established
consequence of self-orthogonality. These commutative hypotheses also
cannot be applied directly to an arbitrary noncommutative algebra.

The proof of the second criterion uses lifting again: after a suitable
flat extension, Ext^2 permits lifting across the regular-sequence
quotient, and the finite homological dimension of the endomorphism
module supplies the additional projectivity argument.

An already available broader source is Avramov–Iyengar–Nasseh–
Sather-Wagstaff, *Persistence of homology over commutative noetherian
rings*, [2005.10808v1](https://arxiv.org/abs/2005.10808v1). Ext-persistence
means that a complex with finite total homology and bounded self-Ext
has finite projective or finite injective dimension. Their theorem
transports this property along the specified local maps and
deformations; not every commutative local ring has it. See
source,
lines 1303–1334.

There is a concrete additional consequence of our twist theorem:

    If B is a finite-dimensional commutative local Gorenstein
    Z^r-graded k-algebra of embedding dimension at most four,
    then ARC(B^c) holds for every bicharacter c.

Here embedding dimension is dim_(B/m)(m/m^2). The persistence paper's
conditions include codepth at most three, and Gorenstein codepth four;
see lines 968–990 and 1330–1334. For Artinian B, codepth equals embedding
dimension. Take the identity maps in their theorem. Ext-persistence
then implies that a self-orthogonal B-module has finite projective or
injective dimension, hence is projective since B is self-injective.
Apply the twist theorem. This is a proved/agent composition with
proved/literature results, not a new unrestricted theorem or a claim
of publication novelty. In particular, persistence supplies some
commutative inputs beyond complete intersections.

## 4. Other mechanisms worth retaining, with their limits

**Trace and transpose.** Kimura proves that, over a local ring (R,m,k),
if k tensor_R N is nonzero and Tor_1^R(Tr M, M tensor_R N)=0, then M is
free; N need not be finite. See his source, lines 194–209. The finite-N
trace-ideal argument is given fully by Kimura–Otake–Takahashi,
source,
lines 378–424. This is a precise projectivity endpoint. The difficult
input remains the Tor vanishing for a module N that detects the
residue field. Kimura constructs such N from a dualizing complex under
his additional hypotheses, lines 214–271.

**Annihilators.** Esentepe compares the ideals

    s(M) = ann_R(stable End_R(M)),
    a(M) = intersection_(i>0) ann_R Ext_R^i(M,M direct_sum R).

Always s(M) is contained in a(M), while s(M)=R means M is projective.
See source,
lines 212–254. A reverse containment up to a power would force
projectivity under ARC vanishing. Over an Artinian local ring, however,
merely asking for some power a(M)^n contained in s(M) is an
equivalent-strength formulation: every proper ideal is nilpotent,
whereas a(M)=R makes this containment exactly the projectivity
conclusion. A useful attack needs an independent mechanism for the
containment, not just the reformulation. This observation is
proved/agent. No unrestricted localization rule for the infinite
intersection is used here.

**Periodicity.** Celikbas–Celikbas–Matsui–Takahashi prove that a finite
2-periodic module over a commutative Artinian local ring is free if
one self-Ext degree vanishes. Here periodicity means that M and its
second syzygy are isomorphic after adding finite free summands. See
source,
lines 276 and 427–430. This is useful when periodicity has already
been established; it does not prove that rigid modules are periodic.

The unrestricted Artinian Gorenstein claim with only Ext^1 and Ext^2
vanishing is already refuted in Böhmler–Marczinzik,
[*Tor and Ext vanishing results for commutative Artinian rings*,
2608.09701v1](https://arxiv.org/abs/2608.09701v1),
source,
lines 199–216 and 834–839. Their example has nonzero Ext^3, as stated
at line 1120, so it does not refute ARC or Tachikawa II. This is a
source check, not a new independent computational verification. The
older Dao question appearing in the periodicity paper must therefore
not be treated as still open at that unrestricted scope.

## 5. Source inventory and reading coverage

Eight versioned TeX sources were newly fetched. Kimura's 2304.03956v1
was read in full; the other entries were read at the indicated
statements and relevant proof passages, not audited in their entirety.
All locators refer to these exact TeX versions, not inferred PDF pages.

| Work | Version | Principal checked source lines |
| --- | --- | --- |
| Kaito Kimura, *Auslander–Reiten conjecture for normal rings* | [2304.03956v1](https://arxiv.org/abs/2304.03956v1) | 194–271, 328–340, 387–429, 440–456 |
| Craig Huneke and Graham J. Leuschke, *On a conjecture of Auslander and Reiten* | [math/0305001v2](https://arxiv.org/abs/math/0305001v2) | 165–190, 225–240 |
| Tokuji Araya, *The Auslander–Reiten conjecture for Gorenstein rings* | [0805.0210v2](https://arxiv.org/abs/0805.0210v2) | 127–149, 160–218, 224–281 |
| Kaito Kimura, Yuya Otake and Ryo Takahashi, *Maximal Cohen–Macaulay tensor products and vanishing of Ext modules* | [2106.08583v2](https://arxiv.org/abs/2106.08583v2) | 142–161, 378–453 |
| Tokuji Araya, Olgur Celikbas, Arash Sadeghi and Ryo Takahashi, *On the vanishing of self extensions over Cohen–Macaulay local rings* | [1703.06160v1](https://arxiv.org/abs/1703.06160v1) | 283–363 |
| Özgür Esentepe, *Auslander–Reiten annihilators* | [2407.19999v2](https://arxiv.org/abs/2407.19999v2) | 199–271 |
| Dipankar Ghosh and Mouma Samanta, *Auslander–Reiten conjecture for modules whose (self) dual has finite complete intersection dimension* | [2405.01497v3](https://arxiv.org/abs/2405.01497v3) | 249–345, 510–523, 574–588 |
| Ela Celikbas, Olgur Celikbas, Hiroki Matsui and Ryo Takahashi, *On the vanishing of self extensions of even-periodic modules* | [2408.02820v1](https://arxiv.org/abs/2408.02820v1) | 262–309, 427–430 |

The Araya–Celikbas–Sadeghi–Takahashi paper's canonical dual is
Hom_R(-,omega), where omega is a canonical module, not Hom_R(-,R);
its Ext criteria retain the stated
Cohen–Macaulay and local-freeness hypotheses. Its source is
here.
Avramov–Buchweitz's complete-intersection support theorem was already
checked for the twist note and was not fetched again. The persistence
and Böhmler–Marczinzik sources above were also already local.

A minor reading correction in Kimura v1: line 238 prints a Tor
vanishing range beginning at j=0. Ext^0(M,R) does not vanish under
the stated assumptions. The subsequent induction requires only
1<=j<=t, which follows as written from the hypotheses. No argument
here uses the erroneous degree-zero vanishing. Source originals were
not edited.

The local catalog was checked before discovery. Current arXiv versions
were checked against the official pages. A forward-citation lookup
for Kimura's paper returned 11 distinct records after provider
deduplication; both Semantic Scholar and OpenAlex reported complete
pagination for their responses. This is coverage of those provider
responses, not an exhaustive or independently deduplicated literature
review. Only the selected related works above were fetched and read.

Acquisition used the repository helper, with source-only downloads:

```text
uv run python tools/fetch_arxiv.py 2304.03956v1 --source-only
uv run python tools/fetch_arxiv.py math/0305001v2 0805.0210v2 2106.08583v2 1703.06160v1 --source-only
uv run python tools/fetch_arxiv.py 2407.19999v2 2405.01497v3 2408.02820v1 --source-only
uv run python tools/reference_citations.py arxiv:2304.03956v1 --json
```

The downloads and catalog metadata are in the ignored references/
workspace. No data/ files or computational certificates were produced.

## Canonical implications

The current opportunity map now includes normal-ring deformation,
finite complete-intersection dimension, and persistence as possible
commutative inputs to the twist theorem. The two twist consequences
above are compositions of the general transport result, so no separate
claim-catalog entry is added. Claim 164's evidence level is unchanged.
The universal target and campaign resolution counts are unchanged.
