# Fixing the regular algebra and measuring all tilting distances along a syzygy orbit

Date: 2027-01-01T09:32:53+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. A family of algebras

Fix a split basic finite-dimensional algebra R. Take left
R-modules M which are indecomposable nonprojective
Gorenstein-projectives with split residue field. There
is a uniform construction M ↦ B(M) of connected split
basic finite-dimensional algebras with these properties.

* B(M) and B(N) are derived equivalent if and only if
  N≅Ω^l M for some integer l. Use minimal representatives
  for the two-sided syzygies.
* The least width of a tilting complex over B(M) with end
  algebra B(N) is precisely the least |l| in this condition.
  It is also the least number of irreducible tilting
  mutations needed to go from the first algebra to the
  second, and even the least number of arbitrary tilting
  steps of width at most one. Distances are between
  isomorphism classes of **algebras**, with no prescribed
  identification of projectives at the end.
* Up to common shift and isomorphism there is precisely
  one such basic tilting complex for each such l. This
  includes the case M=N.

We refer to the construction and arguments of
[one derived equivalence class, §§2–5](2027-01-01-092739-membership-in-one-derived-equivalence-class-of-finite-dimensional-algebras-is-undecidable.md),
using the same convention on endomorphisms and right
projectives over endomorphism rings. We make two changes.
The dimensions of the additional endomorphism algebras
will depend only on R, even as both modules vary. We
also remove the freedom of twisting M by an automorphism
of R.

Write C_M=add(R⊕M) for the old category. Adjoin finitely
many objects t_i, all with

    Hom(t_i,X)=0,       Hom(X,t_i)=Hom_R(X,R)          (X old),
    End(t_i)=k⊕V_i,     V_i²=0.

The dimensions of the V_i are pairwise distinct and
strictly larger than dim R. Each V_i kills all maps
to or from a different indecomposable. Use two sources
s,s′ among the t_i, and a set of sinks. Between distinct
added objects the only nonzero Hom spaces are one line
from each source to each sink. Specify postcomposition
on the representable functors above by left composition
with the following elements of D=End_R(R)=Rᵒᵖ.
Choose a basis 1,a₁,…,a_m of D. The pairs of elements
in each column (from s, from s′) are

    (1,1),         (1,a_j),          (1,1+a_j)          (1≤j≤m),

where (1,1) occurs just once. Use one sink per column.
This defines an associative category since consecutive
arrows between different added objects cannot occur.
Take the endomorphism algebra B(M) of the sum of the
old basic generator and all added indecomposables.
Connectedness follows as every old indecomposable
maps nontrivially to each t_i. The Loewy bound in
§6 of the cited proof still works when the dimensions
of the stable endomorphism rings are uniformly bounded.
The additional part has radical square zero.

## 2. Recognition of the added objects

Let T be the sum of the minimal complexes representing
the indecomposable projectives under any equivalence
from B(N) to B(M). For each i project complexes onto
their t_i terms by deleting the other summands, a
functor π_i since compositions through other summands
vanish in End(t_i). The proof with a radical element
between last and first in §4 of the cited note applies
unchanged. The t_i terms occur in exactly one degree,
and whenever T_X contains one, V_i injects into
End(T_X) by cycles supported on a single copy of t_i.

This excludes all T_P for indecomposable projective
R-modules P by dimension. It then also excludes T_N,
**irrespective of dim End_R(N)**. Every one of the
displayed cycles on T_N would annihilate all maps
from T_R to T_N, since T_R has no added terms.
The action of End_R(N) on Hom_R(R,N) is faithful.

Consequently the old category of perfect complexes
maps into the old category. On the split Grothendieck
groups of projectives, identified with K₀ of the
perfect categories by alternating sums, the change
of basis is invertible. Its lower right block on
added terms is invertible, since the old ranks agree.
In particular each T_{t_j} contains some added term.
If t_i occurs there then

    dim V_i ≤ dim V_j + 1.

In fact dim V_i ≤ dim V_j since the cycles square
to zero, hence land in the radical. Order by increasing
dimension. The diagonal entries must all be nonzero
by triangularity, so T_{t_i} contains t_i. Further,
T_{t_j} cannot also contain t_i for j≠i. The cycles
from V_i between these two summands in each direction
are nonzero modulo homotopy by projection, whereas the
source category has maps in at most one direction.
Thus T_{t_i} has exactly one copy of t_i by the
unimodular determinant, and no other added terms.

Apply the same argument to the inverse equivalence.
The old perfect categories thus correspond exactly.
Each T_{t_i} is left orthogonal to the old category
in all degrees. Its t_i subcomplex is too, so its old
quotient vanishes, as in the cited proof. It is a
shift of t_i, and these shifts are common since the
graph of lines is connected. Shift back to degree zero.

## 3. Fixing the twist

On the old perfect categories the contravariant functors
represented by R are recovered by maps into each t_i.
Using each representation gives an isomorphism T_R→R.
The isomorphisms agree up to scalars since the lines
acting by 1 connect the whole graph and the equivalence
preserves each line. More explicitly, postcomposition
with a generator of any such line identifies the two
functors by the identity in the given coordinates.
Its image is a nonzero scalar multiple of that
identification. Naturality and Yoneda give the
assertion about isomorphisms. Use any one of them.
The induced automorphism of D fixes each of the lines
k a_j and k(1+a_j) by the remaining arrows and
the same naturality. It fixes 1, hence is the identity.
Thus T_N regarded as a complex of R-modules has
cohomology N in degree zero and no other cohomology,
without twisting. The test against the simple at M
in §5 of the cited note applies verbatim with all t_i.
Exactly one copy of M occurs in T_N, say in degree l.
In particular in the stable Gorenstein-projective
category N≅Ω^l M, and the minimal representatives
are isomorphic as modules.

## 4. The entire complex and the exact distance

Every positive last term of T_N must consist solely
of M. Indeed the differential onto a projective
summand there would split, contradicting minimality.
Dually the first term, if in a negative degree,
consists solely of M. Apply the same argument to
Hom_R(T_N,R), with cohomology concentrated in degree
zero by tilting, using the duality on Gorenstein-
projectives furnished by totally acyclic resolutions.
In particular if l=0 then T_N is just M. If l>0
it has the form

    P₀ → P₁ → … → P_{l−1} → M,

starting in degree zero, a segment of the minimal
projective resolution of M. To see minimality as a
resolution at each surjection onto a kernel, a
redundant projective summand would be a summand
in the preceding image, forcing a split component.
At degree zero it would instead give a projective
summand of N. This proves uniqueness, and the dual
argument gives uniqueness for l<0. The width of the
whole minimal complex is exactly |l|.

Conversely the one-step complex of §3 of the cited
note is an irreducible **right tilting mutation**.
Indeed the minimal right approximation by the
complement is precisely P→M, the R-projective cover,
since there are no maps t_i→M. The added objects
cause no change to the computation. Each functor
of maps into t_i gives the answer for R, with the
same indicated postcomposition operators, so the
endomorphism algebra is B(ΩM). The inverse step is
a left tilting mutation since the inclusion ΩM→P
is a minimal left approximation, including for maps
into the t_i. Minimality also follows by dualizing
the cover segment using absence of projective
summands of M.

Under composition, the signed positions l add.
Indeed the shifts relative to the common t_i position
are detected by the simples at the extra module as
in §7 of the cited note. With the above convention
the image of the simple at N is the simple at M
shifted by −l, since maps from the term in degree l
into that shifted simple are in degree zero and are
one-dimensional. The simple at each t_i is fixed,
by testing on the images of all the projectives.
Thus all claimed l occur by iteration, even when
modules repeat. The passage from a tilting object
to an equivalence uses Rickard's theorem as in the
cited proof. No identification of its endomorphism
algebra affects the normalized object or l, since
the proof of §§2–3 applies to every identification.

Finally a composite of p tilting equivalences of
width at most one has width at most p. In general
the ranges of the representatives add under
composition by applying the first equivalence to
the stupid filtration triangles for the second
complex and taking cones. Removing contractible
summands only decreases the range. For inverse
equivalences the width is the same. If F and its
inverse G send the respective regulars to minimal
complexes of ranges [a,b] and [c,d], then d=−a.
Indeed the highest nonzero cohomology of the second
complex is in degree d by minimality. It is also
the highest cohomology of the dual of the first
complex over the algebra on which F lands,
by applying Hom from the regular module and
transporting by F. This dual is minimal on the
opposite side and has last term in degree −a.
Likewise b=−c. This proves the distance assertion
also for undirected steps.

## 5. Derived automorphisms

For Λ=B(M) its derived Picard group, the group of
isomorphism classes of invertible two-sided tilting
complexes under derived tensor product, fits into

    1 → Out_k(Λ) → TrPic_k(Λ) → ℤ × Per(M) → 0,

where Per(M)={l∈ℤ | Ω^l M≅M}. The two coordinates
are the common shift and the relative position l.
The simple tests show additivity, and all pairs
occur by §4 and Rickard's theorem. In the kernel
the tilting complex on one side is just the regular
in degree zero by §4, so bimodule truncation gives
an ordinary invertible bimodule. Such bimodules
are precisely the outer automorphisms here since
Λ is basic. The sequence splits by taking the central
shift and a lift of a positive generator of Per(M)
when this group is nonzero.

Thus over any field it is undecidable whether
every basic tilting complex with the original end
algebra is a shift of the regular, or whether the
standard derived automorphisms are generated by
the shift and ordinary Morita equivalences. Apply
[the periodicity construction](2027-01-01-092504-every-reversible-counter-runs-on-gorenstein-projectives.md)
to M. Over a finite field it is even undecidable
whether the derived Picard group of an input algebra
is virtually ℤ or virtually ℤ², under that promise,
since Out_k(Λ) is then finite.

With the first orbit construction, reachability of one
fixed algebra by irreducible tilting mutations is
undecidable. This is still so if one asks to start
at that fixed algebra and only mutate to the right
at the single changing summand. The negative instances
admit no derived equivalence. On positive instances
the forward time times h from the syzygy construction
gives the exact distance. Indeed if two different
signed positions worked, the initial module would
be periodic, contrary to its unbounded Betti numbers.
In particular even the minimum number of arbitrary
steps of width at most one has no computable upper
bound in terms of the dimension of the destination
algebra. All these reductions use connected split
basic algebras with fixed numbers of simples and
bounded Loewy length as in §1, given by prime-field
tables that work simultaneously over each extension.
