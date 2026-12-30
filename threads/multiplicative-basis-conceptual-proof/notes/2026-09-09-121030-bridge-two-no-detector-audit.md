Date: 2026-09-09T12:10:30+09:00
Agent: /root/extension_criterion_audit

# Bridge length two: cyclic embedding domains and absence of detectors

Status: PASS; proved/agent, not owner-checked.

The proposed cyclic-domain lemma is true. The elementary proof below works
over every field and for every finite nilpotency bound n, so in particular
for the requested range n≤4. Combined with the previously audited endpoint
reduction, it proves that A(p,q,2) has no Hom-separated indecomposable
extension detector for every p,q≥2. This includes A(4,4,2). No assertion
about representation type or minimal representation-infinite status is
part of this report.

## Exact embedding statement

Let R=k[t]/t^n and let X⊂Y be an inclusion of finite-dimensional R-modules
such that t²X=0. The embedding is an object of the category whose morphisms
are commutative squares of R-linear maps. It is a direct sum of embeddings
having domain 0, L₁, or L₂, where L_r=k[t]/t^r. Consequently an
indecomposable embedding has X=0 or X cyclic of length at most two.

Only ordinary nilpotent Jordan decomposition and elementary linear
algebra enter the following proof. No completeness theorem for invariant
subspaces or submodule categories is assumed.

### 1. Arrange the two socle subspaces in coordinates

Write Y=⊕α L_{rα}yα, where 1≤rα≤n. Put

- bα=t^(rα−1)yα;
- aα=t^(rα−2)yα when rα≥2;
- S=soc Y=⊕α k bα;
- S_h=S∩t^(h−1)Y=span{bα:rα≥h};
- C=X∩S and D=tX.

Then D⊂C and D⊂S₂. A basis of S can be chosen simultaneously adapted
to the decreasing flag S_h and the nested pair D⊂C. For completeness,
descend through h: extend the already chosen basis of D∩S_(h+1) to
D∩S_h; extend it together with the chosen basis of C∩S_(h+1) to
C∩S_h; finally extend together with the chosen basis of S_(h+1) to
S_h. The new vectors at height h, taken over all h, give such a basis.

Every automorphism of S preserving this flag lifts to an R-automorphism
of Y. Indeed, the image of a bottom vector from a length-r summand is
a combination ∑_{rβ≥r} λαβ bβ. Send its generator to
∑_{rβ≥r} λαβ t^(rβ−r)yβ. This defines an R-linear map, with the required
action on the socle. The diagonal matrix on each quotient S_r/S_(r+1)
is invertible. The induced map on Y/tY has those same invertible
diagonal blocks, so is invertible; Nakayama's lemma makes the map an
automorphism of Y.

After such an automorphism, there are index sets 𝒟⊂𝒞 such that
C=span{bα:α∈𝒞} and D=span{bα:α∈𝒟}. Every d∈𝒟 has r_d≥2.
Let 𝓔 be the complement of 𝒞 in the index set of all Jordan summands.

For each d∈𝒟 choose x_d∈X with t x_d=b_d. Then x_d−a_d∈S.
Subtracting an element of C from x_d allows us to arrange

    x_d=a_d+∑_{e∈𝓔} η_ed b_e.

The vectors x_d together with C span X: modulo C the map induced by
t identifies X/C with D. Thus the matrix η contains all remaining
information about the embedding.

### 2. Remove entries too close to the domain height

For a column d of length r=r_d and a row e of length j=r_e, suppose
j≥r−1. The map δ supported from the d summand to the e summand,
defined by

    δ(y_d)=t^(j−r+1)y_e,

is R-linear: t^rδ(y_d)=t^(j+1)y_e=0. It sends a_d to b_e and kills
the whole socle S. Since 𝒟 and 𝓔 are disjoint, δ²=0. Hence 1+λδ
is an ambient automorphism for every scalar λ. It changes η_ed by λ
and changes no other entry of η. It also fixes C and D pointwise.

Kill every such entry. The normalized matrix therefore satisfies

    η_ed≠0 only if r_e≤r_d−2.                         (1)

The same operation is available after subsequent row and column
operations, so any newly created entry violating (1) can be removed
individually without changing any other entry.

### 3. Realize the triangular row and column operations

Rows can be added from a shorter ambient summand to a longer one.
For distinct e,e′∈𝓔 of lengths j≤j′, the ambient automorphism

    y_e ↦ y_e+λ t^(j′−j)y_e′

fixing the other generators sends b_e to b_e+λb_e′. Thus it adds
λ times row e to row e′ in η. It fixes C, D, and all a_d. Elementary
operations and scaling within a fixed row length are also available.

Columns can be added from a longer domain summand to a shorter one.
For distinct d,d′∈𝒟 of lengths r≥s, apply the ambient automorphism

    y_d′ ↦ y_d′−λ t^(r−s)y_d.

It preserves C and D and fixes all the row summands. It sends the
leading term a_d′ to a_d′−λa_d. Replace the transformed generator
x_d′ by its sum with λx_d. This restores leading term a_d′ and adds
λ times column d to column d′ in η. This replacement is a change of
generators of the same submodule. Elementary operations and scaling
within a fixed column length are available as well.

All these operations are actual isomorphisms of embeddings. In
particular they do not merely preserve a numerical invariant of η.

### 4. Reduce to isolated pairs

For a nonzero normalized matrix, select a nonzero row of smallest
length j. Within that row select a nonzero column of largest length r.
Scale the pivot to one.

First clear the other entries of the pivot column by adding multiples
of the pivot row to their rows. Every such row has length at least j,
so these row operations are allowed. Remove any newly created entries
violating (1), using step 2. The pivot row is unchanged and the pivot
column is now zero away from its pivot.

Next clear the other entries of the pivot row by adding multiples of
the pivot column to their columns. Every such column has length at
most r, by the choice of pivot, so these column operations are
allowed. Since the pivot column has no other nonzero entries, this
does not affect the remaining rows. The pivot is isolated.

Repeat on the remaining rows and columns. Earlier isolated pivots
remain unaffected: the remaining rows have zero entries in their
columns, and the remaining columns have zero entries in their rows.
The process terminates with a partial permutation matrix, with each
matched row and column satisfying j≤r−2.

### 5. Read the direct sum decomposition

The final embedding is the direct sum of the following pieces on
disjoint ambient Jordan summands:

- A matched column d and row e, of lengths r and j≤r−2, give
  L₂⊂L_r⊕L_j, generated by t^(r−2)y_d+t^(j−1)y_e.
- An unmatched column d gives L₂⊂L_{r_d}, generated by a_d.
- An index c∈𝒞∖𝒟 gives L₁⊂L_{r_c}, generated by b_c.
- An unused row e gives 0⊂L_{r_e}.

These pieces account for every summand of Y and for all the displayed
generators of X. Every piece has nonzero ambient module. We do not
need to assert that each displayed piece is indecomposable or prove
uniqueness of this list: if the original embedding is indecomposable,
there can be only one piece in this direct sum. Its domain is 0,
L₁, or L₂, as required.

## Application to the actual extension bimodule

Use the algebra and right-module conventions of
[2026-09-09-121030-commuting-loop-endpoint-reduction.md](2026-09-09-121030-commuting-loop-endpoint-reduction.md),
independently checked in
[2026-09-09-121030-commuting-loop-endpoint-reduction-audit.md](2026-09-09-121030-commuting-loop-endpoint-reduction-audit.md).
Thus A(p,q,2), p,q≥2, has loops a,c and arrow b:1→2, with
a^p=c^q=0, ab=bc, a²b=0. Modules are maps f:X→Y over
R_N=k[t]/t^N, N=max(p,q), satisfying t^pX=t^qY=0 and f t²=0.
The endpoint reduction leaves only the following two possible
orientations of a detector.

### Injective endpoint

Here U=(L_i,0), i<p, and V=(X↪Y) is indecomposable with full support.
Injectivity implies t²X=0. The embedding lemma applies over R_N.
Any decomposition it produces is also a decomposition as an A-module:
the source and target summands inherit their respective annihilation
bounds, and the arrow condition is inherited. Thus indecomposability
forces X≅L_r with 1≤r≤2.

The endpoint reduction gives the natural bimodule identification

    Ext_A¹(V,U) ≅ Ext_Rp¹(L_r,L_i).

The left action is the full End_Rp(L_i), while the right action is
the restriction of End_A(V) to X. A periodic free resolution of L_r
gives

    Ext_Rp¹(L_r,L_i)
      ≅ ker(t^(p−r):L_i→L_i) / t^r L_i.              (2)

For r=p the kernel in (2) is zero and the Ext group vanishes. In all
cases (2) is a subquotient of L_i under its full endomorphism ring
k[t]/t^i. That ring acts by multiplication, so (2) is uniserial as a
left module. Its subbimodules are consequently linearly ordered,
regardless of the restricted right endpoint action.

### Surjective endpoint

Here U=(X↠Y) is indecomposable with full support and V=(0,L_j), j<q.
Surjectivity implies t²Y=0. Finite-dimensional k-duality gives the
indecomposable embedding DY↪DX, with t²DY=0. The lemma makes DY
cyclic of length at most two. Since L_s is self-dual, Y≅L_s with
1≤s≤2.

The natural endpoint formula is

    Ext_A¹(V,U) ≅ Ext_Rq¹(L_j,L_s)
      ≅ ker(t^(q−j):L_s→L_s) / t^j L_s.              (3)

The right action is the full End_Rq(L_j); the left action is the
actual restriction of End_A(U) to Y. Multiplication by t on L_j
lifts to multiplication by t on every term of its periodic free
resolution. Thus pullback by t is exactly multiplication by t on
the quotient in (3). This quotient is an interval subquotient of
the cyclic module L_s and hence is a single nilpotent Jordan block
(or zero). It is killed by t^j, so it is uniserial under the full
right algebra k[t]/t^j=End_Rq(L_j). Its subbimodules are linearly
ordered, regardless of the restricted left endpoint action.

The endpoint reduction already excludes two full-support endpoints,
pure endpoints on the same vertex, and both orders of opposite pure
endpoints. It follows that no Hom-separated nonzero indecomposable
pair in A(p,q,2) has a nonuniserial extension bimodule. Equivalently,
there is no endpoint-stable subbimodule of such an Ext group with
semisimple top of dimension at least two over an algebraically closed
field. The latter is the corrected detector criterion. Uniseriality
itself and the proof above hold over arbitrary fields.

## Scope, dependencies, and inspection limits

The embedding proof is self-contained at the level of finite modules
over k[t]/t^n, Nakayama's lemma, and elementary linear algebra. The
application uses the explicitly identified and independently audited
endpoint reduction, plus the displayed elementary periodic resolutions.
In particular it checks the full action supplied by the pure endpoint;
it never replaces the other endpoint ring by all endomorphisms of its
vertex space.

The lead obtained Schmidmeier, *Bounded Submodules of Modules*,
arXiv:math/0408181v1, at
`references/items/arxiv/math-0408181v1/source/arxiv-source.tex` while
this elementary proof was being developed. That source has not been
read or used as a dependency of this report. No picket/bipicket
classification, multiplicative-basis existence theorem, standardness,
ray-cover theorem, no-gap theorem, or Brauer–Thrall theorem is imported.
No algebra computation or computer search was performed. This report
creates no data outputs and makes no canonical-file changes.

No correction to the proposed cyclic-domain assertion is needed. Its
uniform extension to all finite n and the resulting statement for all
A(p,q,2) are proved/agent here. Infinitude of A(4,4,2), quotient descent,
and any explicit minimality claim require their separate evidence.
