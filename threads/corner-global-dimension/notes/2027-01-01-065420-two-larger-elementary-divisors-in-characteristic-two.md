# Two larger elementary divisors in characteristic two

Date: 2027-01-01T06:54:20+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let k be any field of characteristic two. Consider the following
classes of blocks with abelian defect group P.

* Blocks with normal defect and blocks derived equivalent over k
  to their Brauer correspondents in the normalizer.
* Principal blocks for abelian Sylow 2-subgroup P.
* Full-defect blocks and the whole group algebra when P is an
  abelian Sylow 2-subgroup whose distinct conjugates intersect
  trivially.

Write r_q for the multiplicity of the elementary divisor q of P
and h=r₂. Suppose r_q≤3 for every q≥4 and put a=∑_{q≥4} r_q.
For a≥1 the representation dimension is at most

    2a+h+1_{h>0}.

The bound improves to 2a+h if r₄>0 or if r_q=1 for some q≥4.
In particular for

    P = C_{2ᵘ} × C_{2ᵛ} × C₂ʰ,         2≤u≤v,

all three dimensions equal h+4 whenever u<v or u=v=2.
For the two Sylow cases, including the principal block,
the same conclusion holds for u=v>2 if k contains 𝔽₄.
When h=0 there is no field restriction in any case.

This improves the
[principal-block and Sylow bounds](2027-01-01-045206-principal-blocks-in-characteristic-two-and-at-sylow-order-nine.md)
and gives the multiplicity-three estimate also for arbitrary
normal defect. The reductions to normalizers for principal
blocks and to invariant generators in the Sylow case are
exactly those of that note. The
[abelian-defect lower bound](2027-01-01-043124-abelian-defect-blocks-of-general-linear-groups-and-permutation-group-covers.md)
gives h+4 for the displayed two-factor case since
0<2/2ᵘ+2/2ᵛ≤1. The remaining work is the invariant upper bound.

## Monomial coordinates with the field action

Use the
[normal-defect reduction and simultaneous choice of variables](2027-01-01-043347-a-uniform-linear-bound-for-normal-abelian-defect.md).
It suffices to have a generator over the chosen splitting
extension, invariant up to additive closure under the semilinear
stabilizer T. We can enlarge its auxiliary finite field F to
contain 𝔽₆₄ before taking the stabilizer and choosing the sections.
On each variable space E_q, the kernel of the field action acts
through an odd-order subgroup H_q of GL_{r_q}(2). In fact E_q
is equivariantly identified with the elementary-divisor
subquotient of the augmentation ideal modulo its square.
That subquotient has its natural 𝔽₂-form, on which conjugation
acts by group automorphisms. The full stabilizer normalizes H_q
on the scalar-extended space, in the semilinear sense.

For q≥4 there is an F-basis whose set of lines is preserved
by this stabilizer. In dimensions two and three with H_q
nontrivial, take the eigenlines of its subgroup of order
three if H_q has order three, or those of its normal subgroup
of order seven otherwise. Indeed the odd part of |GL₃(2)| is
21 and that of |GL₂(2)| is three. Sylow counting gives the
unique subgroup of order seven when it is present. The
eigenvalues are distinct since a nontrivial cubic root has
degree two over 𝔽₂ and a primitive seventh root degree three.
These subgroups are characteristic in H_q, so the lines
are permuted by the entire stabilizer.

If H_q is trivial the action factors through a field group
and one may take a fixed basis by semilinear descent. For
completeness the fixed vectors span: otherwise a nonzero
linear form vanishes on all sums ∑_σ σ(av) over the field
group, for all a∈F and v in the space. Independence of the
field automorphisms forces it to vanish on every v. Here
independence follows directly from the distinct Frobenius
powers of degree less than |F|.

Now tensor cyclic additive generators in these coordinates,
and use radical truncations on E₂ when h>0. This gives the
first bound, by invariance under the semilinear stabilizer,
the transfer and scalar descent of the normal-defect note.
If a single larger coordinate is preserved, we can instead
join that coordinate to E₂ and use the
[ideal-layer generator](2027-01-01-032228-a-generator-bound-from-ideals-with-layers-of-finite-submodule-type.md)
of bound h+2 on their combined algebra. The construction is
invariant since the elementary-variable ideal is preserved.
This gives 2a+h. Such a coordinate exists for r_q=1.
For a Sylow subgroup with two equal larger factors and k
containing 𝔽₄ use the Sylow reduction directly. The acting
normalizer has odd-order image and one can take its eigenlines
over k, using the 𝔽₂-linear sections of the Sylow case. Thus
again one coordinate can be used.

## A symmetric choice for fourth powers

It remains to handle r₄>0. Keep **all** r₄ variables in
their chosen monomial coordinates, and combine them with the
entire space E₂ of elementary variables. Put b=r₄ and suppose
h>0. The
[top Ext argument for square-zero variables](2027-01-01-063628-adjoining-arbitrarily-many-square-zero-variables-at-cost-one.md)
gives a generator of bound 2b+h on this subalgebra, invariant
also under permutations of the b variables. We detail this
invariance since the simpler asymmetric assignment of the
elementary variables to just one coordinate would not suffice.

The initial generator on the fourth powers is the tensor
of cyclic additive generators. Its auxiliary test V is the
tensor of additive generators of the stable Auslander algebras
of T₄. The latter have finite representation type, and all
these choices are preserved up to additive closure by the
monomial and field actions, which permute the factors and
induce equivalences on the stable categories. The generator
on the elementary variables is the dual of the radical
truncation generator. Its top Ext module is functorial under
all algebra and field automorphisms preserving that class.
The final enlargement uses the second syzygies of V tensored
with this top Ext module, over the endomorphism algebra of
the initial generator, as in the
[transpose argument](2027-01-01-050256-removing-the-highest-projective-dimension-using-the-transpose.md).
Taking these syzygies and lifting under Hom from the generator
commutes with the given equivalences up to the original
summands. Thus the required class is preserved.

All constructions can first be made over F and then extended:
the endomorphism algebras have separable semisimple quotient
over F, and the finite coordinate changes and their field
actions already occur there. Tensoring the other larger
coordinates as before now proves 2a+h.
