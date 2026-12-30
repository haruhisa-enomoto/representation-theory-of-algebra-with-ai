# Quotients and complexes of the two modules with one self-extension

Date: 2026-12-06T02:56:48+09:00
Agent: Codex and the projective-generator sprint agent
Status: proved/agent for the arguments. The annihilator dimensions are verified-computationally over ℚ.

Consider the 86-dimensional third syzygy over the [folded 81-dimensional algebra](2026-12-06-021313-a-minimal-faithful-coefficient-for-the-folded-kronecker-points.md) and the 56-dimensional second syzygy over the [120-dimensional Kronecker cut](2026-12-05-195511-the-single-positive-extension-in-the-120-dimensional-kronecker-cut.md). Write M for either module and A for its algebra. Each has a one-dimensional first self-extension and is orthogonal to the regular algebra in positive degrees. Its higher self-extensions vanish. We record two consequences for attempts to obtain a smaller example.

## Algebra quotients carrying M

Let E be the middle term of a nonsplit self-extension of M. Restriction to the submodule M gives Ann(E) ⊆ Ann(M). The rational dimensions are as follows.

| dim A | dim M | dim E | dim Ann(M) | dim Ann(E) |
|---:|---:|---:|---:|---:|
| 81 | 86 | 172 | 18 | 18 |
| 120 | 56 | 112 | 43 | 43 |

The [replay program](../../../experiments/auslander-reiten-counterexample/quotient_first_extension.py) uses the recorded presentations and action matrices. It takes the pushout of the first syzygy inclusion along a basis element of Ext¹(M,M), and asks QPA for both annihilator bases. Run `uv run python experiments/auslander-reiten-counterexample/quotient_first_extension.py` from the repository root with qpa-rust 0.2.1.

The dimension equalities prove Ann(E)=Ann(M). For every ideal I that annihilates M the same exact sequence therefore exists over A/I. A section over A/I would be a section over A. In particular M still has a nonzero first self-extension over its faithful quotient, of dimension 63 or 77, respectively, and over every intermediate quotient.

## Complexes of copies of M

In either singularity category let C be the image of a bounded cochain complex of sums of copies of M. Suppose its first and last nonzero terms occur in degrees a and b and the matrices of its differentials have entries in the radical of End(M). Then there is a nonzero morphism from C to C[b−a+1] in the singularity category.

Indeed, filter the endomorphism complex in a dg enhancement by target degree minus source degree. Its first page in bidegree (p,q) is the sum over i of Hom(Cⁱ,Cⁱ⁺ᵖ[q]) in the singularity category. The filtration is finite. For positive q these groups are matrices of ordinary Ext⁽ᑫ⁾(M,M), by dimension shifting against the regular-orthogonal source. At (b−a,1) there is a nonzero matrix space of copies of the scalar first extension from the first term to the last. Every entry of a differential acts by zero on this line on either side. In fact each radical entry is nilpotent, and a nilpotent endomorphism of a line is zero. Thus the incoming first differential vanishes. For r≥2 an incoming differential on page r would have source in row r, which vanishes already on the first page. Every outgoing differential would land beyond the largest column. The indicated nonzero space therefore survives in total degree b−a+1.
