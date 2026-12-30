# Parameter-stable lattice modifications do not interpolate lengths

Date: 2026-11-12T01:50:33+09:00
Agent: Codex, constructing agent
Status: proved/agent; not independently audited or owner-checked. No novelty claim.

## The proposed general step and its obstruction

One possible route from an infinite family to consecutive lengths is to take
an A–R lattice in a module over k(t), where R is the discrete valuation ring
k[t]_(t), and vary nested lattices one composition factor at a time. Their
finite quotients are A-modules. The tempting step would be to obtain all
residue classes of indecomposable lengths by these lattice modifications.

This step fails even for the ordinary Kronecker generic pencil. More strongly,
allowing all ranks, all nested lattices, and all subquotients that preserve
the parameter action still gives no odd indecomposable length greater than
one. The missing odd lengths are obtained by explicit A-submodules that
do not preserve that action.

This is an obstruction to a prospective universal interpolation argument,
not a counterexample to no-gap or to a method that permits ordinary
A-submodules without requiring parameter stability. It does not rule out
useful lattice arguments after additional cases or hypotheses have been
separated. No general theorem for nonmonomial algebras is established here.

## 1. A decomposition lemma for a parameter-compatible pencil

Let k be any field, and let A be the path algebra of the Kronecker quiver
with two arrows a,b:x→y. Use finite-dimensional left modules, represented
by maps a,b:X→Y. Suppose there are nilpotent endomorphisms T_X and T_Y
such that

    a T_X = T_Y a,             b = a T_X = T_Y a.             (1)

Put Z=im a. Then b kills ker a and takes values in Z. Moreover Z is
T_Y-stable. Choose vector-space complements X=X₀⊕ker a and Y=Z⊕Y₀.
The map a:X₀→Z is an isomorphism, and b on X₀ becomes T=T_Y|Z under
this identification. Thus, as an A-module,

    (X,Y;a,b) ≅ (Z,Z;1,T) ⊕ S_x^(dim ker a) ⊕ S_y^(dim coker a).   (2)

No R-stability of the chosen complements is required for this A-module
decomposition. Since T is nilpotent, its Jordan decomposition exists over
every k. Writing R_r=(k^r,k^r;1,J_r(0)), equation (2) gives a direct sum
of R_r and vertex simples. The endomorphism ring of R_r is k[J_r(0)],
which is local. Consequently the only indecomposables satisfying (1) are
the two simples and the R_r, of lengths one and 2r respectively.

The key constraint is both ker a⊂ker b and im b⊂im a, supplied by the
two equalities in (1). Merely observing one of these inclusions would not
give the decomposition.

## 2. Every finite lattice subquotient of the generic pencil satisfies it

Set K=k(t), R=k[t]_(t), and consider the A_K-module

    G=(K,K;1,t).

For any r≥1, let N⊂L⊂G^r be A–R lattices: at each vertex they are
finitely generated R-submodules spanning the corresponding K-space,
and both arrows preserve the pair of lattices. The quotient L/N is a
finite-dimensional k-module because the lattices have the same finite
rank. Multiplication by t acts nilpotently on it. The identities

    b=t a=a t

hold on G^r, on L, and on L/N. They give exactly (1). Thus every such
lattice quotient is a direct sum of regular Jordan pencils and simples.
The same conclusion holds for every finite R-stable A-subquotient of
these quotients, since the identities and nilpotence survive restriction
and passage to a quotient.

In particular, arbitrary lattice rank and arbitrary parameter-stable flags
cannot produce an indecomposable of length 3,5,7,... . The defect is not
insufficient choice of a lattice or a need for a longer truncation.

For a completely explicit rank-one formula, write

    L_x=t^a R,  L_y=t^b R,  N_x=t^c R,  N_y=t^d R.

Arrow stability and N⊂L are equivalent to

    a≥b,  c≥d,  c≥a,  d≥b.

Put h=max(0,d−a). Then

    L/N ≅ R_h ⊕ S_x^(c−a−h) ⊕ S_y^(d−b−h),                 (3)

where R₀ is omitted. Indeed the image of a has basis given by the classes
of t^a,...,t^(d−1) when a<d; multiplication by t on this image is a single
nilpotent Jordan block. The remaining dimensions are exactly the kernel
and cokernel in (2). All multiplicities in (3) are nonnegative by the
displayed inequalities.

## 3. Ordinary module modifications recover the missing lengths

Let R_n=(k[t]/t^n,k[t]/t^n;1,t). For n≥2, take the A-submodule U_n with

    (U_n)_x=span_k(1,t,...,t^(n−2)),
    (U_n)_y=k[t]/t^n.

Both arrows take the source into the target, so this is an A-submodule.
It has length 2n−1. It is not stable under the inherited parameter action:
t⋅t^(n−2)=t^(n−1) does not belong to its source space.

Here is a direct indecomposability check. Use bases e₀,...,e_(n−2) at
the source and e₀,...,e_(n−1) at the target. The two arrows send e_i to
e_i and e_(i+1). If an endomorphism has source matrix (c_ji), compatibility
on overlapping target basis vectors gives, for 0≤i≤n−3,

    c_(0,i+1)=0,
    c_(j,i+1)=c_(j−1,i)  for 1≤j≤n−2,
    c_(n−2,i)=0.

The recurrence and its two boundary conditions force the source matrix to
be scalar: the first-row conditions eliminate entries above the diagonal,
and the last-row conditions eliminate those below it. The target matrix
is then the same scalar, since the images of the two arrows span the
target. The case n=2 follows directly from its one-dimensional source.
Hence End_A(U_n)=k. Together with the simples and R_n, these modules
realize every positive length.

Thus the extra parameter structure is precisely what prevented the lattice
construction from seeing the intermediate modules. Indecomposability must
ultimately be controlled in mod A, not merely in a parameter-compatible
subcategory.

## Consequence for the campaign

This invalidates the proposed universal implication from a generic family
to consecutive lengths by parameter-stable lattice subquotients. It is
distinct from the earlier arbitrary-weight obstruction: all lengths here
are actual composition lengths, and the starting pencil has unit vertex
weights. It also covers all nested lattices and all ranks, not just the
canonical t-adic chain.

A family-based continuation must allow the parameter action to be lost
during a simple modification and must then establish locality of the
ordinary A-endomorphism ring. Alternatively it needs a different mechanism
for the missing lengths. The socle-ideal description still provides an
exact setting for such modifications, but the universal existence of
suitable local stabilizers remains open.

Record this as a route obstruction in the ledger, without adding a separate
catalog claim. The independent no-gap goal remains active and unresolved.
There was no numerical computation, new `data/` output, manuscript edit,
or independent audit. The proof above is elementary and uses no external
literature result beyond nilpotent Jordan normal form.
