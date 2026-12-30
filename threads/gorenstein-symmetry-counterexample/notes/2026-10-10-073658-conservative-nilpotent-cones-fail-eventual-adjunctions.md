# Conservative nilpotent-cone kernels have no eventual adjunction

Date: 2026-10-10T07:36:58+09:00
Agent: /root; constructing proof by /root/cotilting_construction, mortality identity by /root
Constructing agent: /root/cotilting_construction.
Status: proved/agent for the conservative cases below; not independently
audited or owner-checked. The general nonconservative case remains open.
No computation or new data.

## 1. Hypotheses and inherited identity

Let P be the fixed rational Liu–Shen phantom. Its perfect diagonal
kernel Δ satisfies

    Hom(Δ,Δ[i])=0 for i<0,   End(Δ)=k.

The intrinsic-class lemma in canonical
[the intrinsic diagonal-class note](2026-10-10-070708-free-tail-deformation-excludes-coherent-phantom-kernel-lifts.md),
Section 3, therefore gives

    [Δ] has infinite order in K0(thick Δ).               (1)

This is an intrinsic assertion. It does not assert that the diagonal
has a nonzero class in the entire perfect bimodule category.

Let K be a perfect enhanced endokernel, delta:K→K a closed nilpotent
degree-zero map, and T=Cone(delta). Nilpotence in the derived kernel
category suffices; a strictly nilpotent chain representative is a
concrete sufficient input. The generic polynomial kernel
Cone(z Id_K-delta) is zero after inverting z by a finite geometric
series.

The following mortality identity was constructed by /root:

    ker(T^n)=ker(K^n)   for all n≥1.                     (2)

The proof takes the n commuting nilpotent endomorphisms on K^n and
forms their successive cones. A nilpotent endomorphism can have zero
cone only on a zero object. This uses actual maps, and does not
assert anything about the counit by itself.

## 2. No nilpotent cone can be an equivalence here

Suppose T were an equivalence. Its inverse has a perfect kernel.
Compose the triangle K --delta→ K→T with T^-1. With
H=T^-1 K and delta_H=T^-1(delta), this gives

    H --delta_H→ H → Δ → H[1],
    delta_H^d=0.                                       (3)

Repeated cone-composition triangles put Cone(delta_H^d) in thick(Δ).
Since delta_H^d=0,

    Cone(delta_H^d)=H⊕H[1].

Thus H itself is in thick(Δ). The whole triangle (3) lies in that
subcategory and forces

    [Δ]=[H]-[H]=0 in K0(thick Δ),

contradicting (1). Therefore T is not an equivalence. This conclusion
requires neither a direct-sum model of T nor a weight filtration of K.

## 3. Conservative K excludes the actual eventual counit

Assume K is conservative. Equation (2) makes T conservative as well.
Let T⊣G have actual counit epsilon:TG→Id and unit eta:Id→GT.
If T^a epsilon were invertible, conservativity of T^a would imply
that epsilon itself is invertible.

The triangle identity then makes T eta invertible: its inverse is
epsilon T. Conservativity of T implies that eta is invertible too.
Consequently T would be an equivalence, contradicting Section 2.
Hence every actual eventual-counit test fails for such K.

The conclusion is a failure of the actual adjunction test, not merely
nonvanishing of T or of a possible auxiliary seed.

## 4. The opposite unit and the full exterior generator

If the actual right adjoint K^R is conservative, taking adjoints of
the cone triangle gives

    G = Cone(delta^R:K^R→K^R)[-1].

The adjoint map is nilpotent, so G is conservative. If G^b eta were
invertible, then eta would be invertible by conservativity. The other
triangle identity makes G epsilon invertible, and conservativity of
G gives invertible epsilon. Again T would be an equivalence, contrary
to Section 2. Thus every eventual opposite-unit test fails whenever
K^R is conservative.

This applies on BOTH sides to the full exterior generator kernel from
[the coherent exterior-kernel note](2026-10-10-072535-coherent-varying-phantom-kernels-and-their-counit-boundary.md):

    K(X)=O⊗RHom(H,X),
    K^R(X)=S_P H⊗RHom(O,X),

where O and H both generate P. It covers every nilpotent closed
endomorphism of this kernel, not only those diagonalized by weights.
In particular allowing a genuinely nonsplit Cone(delta) on that
coefficient does not produce an eventual adjunction side.

## 5. Exact open boundary

For a genuinely nonconservative K, (2) still supplies the same mortal
filtration, but the argument in Section 3 cannot remove the initial
power T^a. No assertion about properness, Hochschild cohomology or the
intrinsic diagonal class of the quotient by mortal objects is made.

It remains open here whether an arbitrary nilpotent-cone return with
an eventual counit must be nilpotent. No nonconservative finite
ordinary candidate with a controlled eventual adjunction has been
constructed in this note.
