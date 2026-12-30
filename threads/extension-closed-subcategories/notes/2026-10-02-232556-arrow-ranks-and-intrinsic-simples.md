# Arrow ranks detect intrinsic decompositions of strings without repeated arrows

Date: 2026-10-02T23:25:56+09:00
Agent: /root

Status: proved/agent. These are constructing-agent arguments, not
independently audited or owner-checked. The full repeated-arrow case
remains open. The active goal is classification of intrinsic simples
and Jordan–Hölder, not a Grothendieck-monoid presentation.

## 1. Rank defect of an exact sequence

Let A=kQ/I be a finite-dimensional string algebra, with monomial
relations, over any field. Representations use maps M(a):M_s→M_t for
each arrow a:s→t. For a direct sum M of string modules, let c(M) be
its number of indecomposable summands, with multiplicities. Then

    c(M) = Σ_v dim M_v − Σ_a rank M(a).                       (1)

Indeed, for a string with l letters there are l+1 basis positions and
l coefficient edges. For each arrow, these edges have distinct sources
and distinct targets in the string basis: failure would require an
immediate inverse cancellation in the word. Its matrix is therefore a
partial permutation matrix, whose rank is the number of occurrences of
that arrow, counting both orientations. Summing gives (1) on a string,
and direct-sum additivity proves the general statement.

Consider an exact sequence of representations

    σ: 0→U→E→V→0.

Choose vector-space splittings at the vertices, so the matrix of an
arrow a has block form

    E(a) = [ U(a)  z_a ]
           [  0    V(a)].

The restriction of z_a to ker V(a), followed by projection to coker U(a),
defines a map

    ρ_a(σ): ker V(a) → coker U(a).

Changing the splittings replaces z_a by a term differing by a multiple
of U(a) and a term factoring through V(a). Neither changes the displayed
map. Standard block elimination gives

    rank E(a)−rank U(a)−rank V(a) = rank ρ_a(σ) ≥ 0.           (2)

If U,E,V are direct sums of strings, (1) and dimension additivity yield

    Σ_a rank ρ_a(σ) = c(U)+c(V)−c(E).                         (3)

This is an elementary all-field identity. No degeneration theorem is
needed. In particular, if E is indecomposable and U,V are nonzero,
some arrow has strictly positive rank defect. If U and V are themselves
indecomposable, exactly one arrow has defect one and every other arrow
has defect zero.

## 2. A cut preserving the endpoints

**Lemma.** Suppose E=M(w), and an arrow a occurs exactly once in w.
If rank ρ_a(σ)>0, deleting this occurrence splits w into two nonempty
pieces p,q and there is an exact sequence

    0→U→M(p)⊕M(q)→V→0.                                    (4)

Here nonempty pieces means nonzero string modules; either word may be
a trivial string.

To prove the lemma, rank E(a)=1. Equation (2) forces U(a)=V(a)=0.
Replace E(a) by zero and keep every other arrow map unchanged, obtaining
E'. Since I is monomial, E' remains an A-module: a relation involving a
now acts by zero, and the other relations are unchanged. The original
vertex maps U→E and E→V still give morphisms U→E' and E'→V. At the
changed arrow their intertwining conditions are both 0=0; at all other
arrows they are unchanged. Exactness is vertexwise, hence unchanged.

In the standard basis of E, its only coefficient edge labelled a has
been removed. Thus E'=M(p)⊕M(q), proving (4).

More generally, one can delete simultaneously every arrow that occurs
once in w and has positive rank defect. The resulting sum of consecutive
pieces still fits into an exact sequence with the same U,V. This gives
all the indicated cut pieces at once.

## 3. Intrinsic simples and JHP

**Theorem.** Let C⊆mod A be full additive, summand- and extension-closed.
Suppose every object of C is a direct sum of strings. If a selected string
w uses each underlying arrow at most once, counting direct and inverse
occurrences together, then M(w) is intrinsically simple in C exactly when
there is no arrow cut w↝p,q with both M(p),M(q) in C.

An allowed arrow cut gives a nontrivial exact decomposition, so its middle
is not simple. Conversely, if E=M(w) is not simple, choose a nontrivial
exact sequence σ in C with middle E. Its endpoints are sums of strings.
Equation (3) finds a positive-defect arrow; by hypothesis it occurs once.
The lemma puts M(p)⊕M(q) in C by extension closure, and both pieces in C
by summand closure. Thus an allowed cut exists.

The string-only hypothesis on C is automatic when A is representation-
finite. No thinness at vertices is assumed. In particular the theorem
strictly extends the earlier thin-string argument: a word may revisit
vertices while using no arrow twice. The proof also applies to string-only
extension-closed supports in representation-infinite string algebras.

**Corollary.** Let A be representation-finite string over any field and
suppose every selected indecomposable of C uses each arrow at most once.
Choose recursively an allowed cut of every cuttable selected string and
let f(w) be the resulting multiplicity vector of uncut strings. Then:

1. The uncut strings are precisely the intrinsic simples.
2. C has JHP if and only if every admissible elementary arrow or overlap
   extension 0→U→⊕E_i→V→0 satisfies

       f(U)+f(V)=Σ_i f(E_i).

The recursive cuts are actual exact sequences and hence produce intrinsic
composition series. Necessity is immediate from JHP. Sufficiency uses the
established elementary Grothendieck-group presentation (claim 16): the
displayed identities make f additive on all exact sequences, fixing the
multiplicity vector of every composition series. The unresolved monoid
presentation is not used.

## 4. Why repeated arrows are the remaining issue

Suppose an uncut selected E nevertheless has a nontrivial exact
decomposition in C. The theorem and its proof show that every arrow
with positive rank defect must occur at least twice in E. In a binary
extension with indecomposable middle, exactly one such repeated arrow
accounts for the full defect.

If an arrow occurs r>1 times, positive defect does not force both endpoint
maps to vanish. Setting the entire arrow map to zero may then change the
endpoints. Removing a single standard coefficient edge need not preserve
the embedded submodule, which may mix those occurrences. This is a
specific linear-algebra obstruction to extending the proof, rather than
an issue with simple recognition at repeated vertices by itself.

For gentle algebras, the elementary Ext basis further clarifies this.
The maps ρ_a are linear in the extension class, since the arrow blocks
add under Baer sum. An elementary overlap has two middle string summands
and two indecomposable endpoints, so (3) forces ρ_a=0 at every arrow.
An elementary arrow extension has one middle summand, so its total defect
is one. Therefore an extension class supported only on overlap basis
vectors cannot have indecomposable middle in finite representation type.
Any nonsimple indecomposable string must involve an arrow component.
This observation does not say that its middle equals the middle of that
single basis vector, nor that the corresponding cut pieces already lie
in C.

## 5. Probe status

The stronger intermediate-cut Hom-order statement formulated in the
[preceding note](2026-10-02-231523-type-a-simples-and-jordan-holder.md#7-the-remaining-string-problem)
remains unproved. The continuation probe `homcut4.py` completed indices
8–267 of the maintained four-vertex representation-finite gentle
enumerator over F₃; all passed. Together with the separately checked
index 7, this is still not a claim that indices 0–6 were checked in that
same Hom-cut probe. The program and output are disposable files under
`.research-scratch/extension-closed-subcategories/2026-10-02-simples/`.
They are not durable computational certificates. The run has finished;
no background probe remains and no `data/` artifacts were produced.

The rank argument above is a proof and does not depend on those probes.

## Canonical implications

Replace the thin-string simplicity entry by the stronger no-repeated-arrow
entry, retaining thin-string simplicity over arbitrary string algebras
without imposing a string-only condition on the surrounding category.
The current simplicity obstruction is now repeated arrows with positive
rank defect. The full campaign remains active and unresolved.
