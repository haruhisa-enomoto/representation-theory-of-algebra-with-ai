# Rational smoothness excludes the nilpotent-by-polycyclic finite-kernel sources

Date: 2026-10-10T09:19:02.319539+09:00
Agent: /root/regular_ext_construction

Status: proved/agent consequence of the exact primary theorem below. No
independent proof audit was requested or performed. No new conjecture target,
ordinary finite-dimensional counterexample, or viable replacement group is
claimed.

## 1. The source-selection theorem

Let G be a **countable nilpotent-by-polycyclic-by-finite group**. If QG is
homologically smooth, then G is constructible and has a bound on the orders
of its finite subgroups. Consequently a self-epimorphism `ψ:G→G` whose
restriction preserves perfect QG-complexes must be an automorphism.

In particular this closes the following entire rational source family,
rather than just the previously tested four-by-four Abels group:

- nilpotent-by-finitely-generated-abelian groups, including the Abels upper
  triangular groups and their central quotients used in this campaign;
- lamplighter groups `C_p wr Z`;
- the usual metabelian finitely presented enlargements with additive base
  `F_p[x,x^{-1},(x+1)^{-1}]` and acting quotient Z²;
- finite extensions of groups in these families, whenever the indicated
  nilpotent-by-polycyclic-by-finite hypothesis holds.

The theorem is over Q. It is not asserted for arbitrary coefficient fields,
nor for all elementary amenable groups.

## 2. Why smoothness forces equality of the two dimensions

Write `R=QG`. Tensoring a finite perfect R-bimodule resolution of its
diagonal with the augmentation module Q gives a perfect left R-model of Q:
`(R⊗_Q R)⊗_R Q≅R`. Thus Q is an R-module of type FP, meaning a finite
resolution by finitely generated projectives, and both its projective and
flat dimensions are finite.

For a module M of type FP over any ring, finite flat dimension equals
projective dimension. Here is the needed elementary argument. Let
`n=fd M`. Choose a projective resolution by finitely generated projectives.
The nth syzygy is flat by dimension shifting for Tor. It is finitely
presented, since the next two projectives in this resolution give a finite
presentation; if the resolution has already terminated there is nothing to
prove. A finitely presented flat module is projective. Hence `pd M≤n`,
and the reverse inequality is automatic.

Apply this to the trivial R-module Q. With standard group conventions,

`cd_Q G = pd_R Q = fd_R Q = hd_Q G <∞`.

This step uses the finite-generation part of smoothness. Finite rational
cohomological dimension alone would not give the equality: precisely the
one-degree discrepancy below occurs in the excluded nonconstructible
examples.

## 3. The exact classification input

Bridson–Kropholler, *Dimension of elementary amenable groups*, Theorem III.8,
states that for a countable nilpotent-by-polycyclic-by-finite group G,
finite rational homological dimension is equivalent to finite rational
cohomological dimension, and when these dimensions are finite:

`cd_Q G = hd_Q G` if G is constructible;

`cd_Q G = hd_Q G + 1` if G is not constructible.

Therefore the equality established in Section 2 forces constructibility.
There is no appeal here to the broader conjecture in Part III of that paper:
the displayed countable nilpotent-by-polycyclic-by-finite case is its proved
Theorem III.8.

The same primary source states that constructible amenable groups are
virtually of type F. In particular they are virtually torsion-free. If H is
a torsion-free finite-index subgroup, its normal core K is still
torsion-free and finite-index. Every finite subgroup of G injects into
G/K; hence every such subgroup has order at most `[G:K]`.

Alternatively, the source describes these constructible groups as obtained
from the trivial group by finitely many ascending HNN extensions and finite
extensions. A bound on finite-subgroup orders is preserved at each step:
a finite subgroup of an HNN extension fixes a vertex of the Bass–Serre tree
and is conjugate into the vertex group, while a finite extension increases
a previous bound by at most the index. Either formulation gives the
required bound.

## 4. Applying the self-kernel discriminator

The companion constructing proof
[smooth group self compression and finite kernels](2026-10-10-091902-smooth-group-self-compression-and-finite-kernels.md) establishes, for any
field k and any group with finite `cd_k G`, that

`Res_ψ(kG) perfect  ⇔  ker ψ finite of k-invertible order`.

If the finite kernel has order `m>1`, then surjectivity gives exact sequences

`1→ker ψ→ker ψ^{n+1} --ψ→ker ψ^n→1`,

so `|ker ψ^n|=m^n`. These are finite normal subgroups with unbounded orders,
contradicting Section 3. Thus m=1, proving the theorem in Section 1.

This also explains why merely increasing an Abels matrix size, adding
nilpotent coordinates, or replacing the abelian acting group by a
polycyclic group cannot repair rational smoothness while retaining the
finite-kernel compression. Such changes remain excluded when their final
group satisfies the stated nilpotent-by-polycyclic-by-finite hypothesis.
No assertion is made about a construction that leaves that group class.

## 5. Scope for the elementary-amenable literature

The general integral result that elementary amenable groups of type
FP-infinity over Z are constructible must not be silently applied to
FP over Q. The proof above avoids that coefficient change: it uses the
explicit rational cohomological-dimension theorem for the indicated
nilpotent-by-polycyclic-by-finite class.

The remaining group search would have to leave that class, or change the
coefficient field and supply an appropriate new finiteness certificate.
No broader elementary-amenable exclusion or concrete surviving smooth
group has been established in this bounded task.

## 6. Exact primary source and artifact provenance

M. R. Bridson and P. H. Kropholler, *Dimension of elementary amenable groups*,
arXiv:1208.1084v3, 18 February 2013; J. Reine Angew. Math. 699 (2015),
217–243. Versioned primary source:
<https://arxiv.org/abs/1208.1084v3>.

Local original TeX:
`references/items/arxiv/1208.1084v3/source/BridKrop2013.tex`.

- Lines 774–782, theorem label `X0case`: the complete statement of
  Theorem III.8 used in Section 3.
- Lines 744–751: explicit scope of this part of the paper and its countable
  case.
- Lines 309–314: constructible groups are virtually of type F and their
  construction by ascending HNN extensions and finite extensions.
- Lines 658–675: the finitely presented metabelian lamplighter enlargement
  mentioned in Section 1, as a subgroup of a two-by-two linear group over
  `F_p(x)` with diagonal multipliers x and x+1.

TeX SHA256:
`b09f81cb7e9173fe8a0a3c0ca6d55bade56410053f3bb7dbea56290a27bc4772`.

Source archive SHA256:
`f7aa544aa70c96a3637afe0f494bfbd81bdfc8331b65c19738ec49df7bd061a2`.

The artifact was obtained in the immediately preceding task with
`uv run python tools/fetch_arxiv.py 1208.1084v3 --source-only`, after the
local catalog lookup. No additional computational evidence is needed for
this source-selection result. No QPA run, data file, or enlarged ordinary
algebra was produced.

## Canonical implications

Claim78 records the precise compact-restriction boundary and its rational nilpotent-by-polycyclic family exclusion. A replacement smooth group source must meet all compactness conditions and escape the stated family; no such source is constructed.
