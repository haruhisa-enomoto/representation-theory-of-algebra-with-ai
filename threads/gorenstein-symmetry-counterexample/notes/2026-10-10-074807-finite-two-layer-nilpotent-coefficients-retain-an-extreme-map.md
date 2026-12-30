# Finite two-layer nilpotent coefficients retain an extreme map

Date: 2026-10-10T07:48:07+09:00
Agent: /root/cotilting_construction; recorded by /root.
Status: proved/agent at the construction scope below; not independently
audited or owner-checked. No computation or data output.

This extends the explicit six-dimensional coefficient in
[noncommuting-selector-cone-and-its-new-extreme-operator](2026-10-10-074807-noncommuting-selector-cone-and-its-new-extreme-operator.md).
It does not modify the finite kernel specified there.

## 1. A finite construction class

Choose a nonzero finite vector space V0, two SIMILAR nilpotent
endomorphisms A,B of V0, and an invertible linear map C:V0→V0.
Let V have V^-1=V^0=V0, zero differential, and operators

    delta|V^-1=A,    delta|V^0=B,    eta|V^0=C.

Let Λ be the actual unital graded subalgebra of End_k(V) generated
by delta and eta. This is a finite nonpositive dg algebra with zero
differential. Degree zero is k[delta]; degree−1 is the span of
A^i C B^j; all products containing two eta factors vanish. The
linear relations among those displayed matrices are included in
Λ itself, not merely imposed after a later test evaluation.

Since A and B are similar, the two ordinary Λ modules obtained by
killing eta are isomorphic. Call this common module W. There is an
actual extension

    0→W[1]→V→W→0.

Its connecting map W→W[2], together with the odd double of the
formal selecting summand U⊗W, gives the same two-cone lift used
in the preceding note. The established Λ-linear finite diagram and
strict rectification procedures therefore give a finite selector
kernel K with all Λ relations strict and with selected cohomology
M(HY)⊗V. Set T=Cone(delta:K→K).

The similarity assumption is part of this explicit lifting scope.
The linear-algebra observation below does not require it, but no
additional lifting theorem for unequal Jordan types is asserted.

## 2. A nonzero annihilated operator always exists

Consider the nonzero finite-dimensional space

    L=span_k{A^i C B^j : i,j≥0}.

Left multiplication by A and right multiplication by B are commuting
nilpotent endomorphisms of L. More explicitly, choose (i,j) with
maximal i+j for which

    h=A^i C B^j != 0.

Then

    A h=0,    h B=0.                                    (1)

The corresponding word delta^i eta delta^j is a degree−1 element
of Λ. Because Λ is the actual operator algebra, (1) gives the
strict relations delta h=h delta=0 in the lifted finite kernel K.
Thus the same lower-left cone matrix as in the preceding note is
a closed degree−2 bimodule map

    zeta:T→T[-2].                                      (2)

Its map on extreme cohomology is precisely

    h:coker B→ker A.

This induced map is nonzero: (1) makes the factorization valid,
and a zero induced map would make h itself zero. It need not be
an isomorphism. This is why retaining only the old commuting eta
operator would miss the general mechanism.

## 3. Nonzero tensor powers of the extreme map

Put a=dim ker A and b=dim coker B. Both are positive; similarity
also gives a=b, although that equality is unnecessary here.
For the periodic test module M=M(k), the selected cone has

    H^-2(TM)=M^a,    H^0(TM)=M^b,

and its middle cohomology is an extension of copies of M. Induction
through the finite truncation filtration gives

    H^-2n(T^nM)=M^(a^n),
    H^0(T^nM)=M^(b^n).

The n tensor-slot product of (2) acts between these two groups as
h^(tensor n), up to the harmless ordering of multiplicity factors.
Indeed the extreme truncation maps commute with tensoring; on a
scalar matrix between sums of M, every additive k-linear functor
acts by the same matrix. This gives the tensor formula by induction.

Since h≠0, every h^(tensor n) is nonzero over the field. Therefore

    Hom_(Perf(B-right))(T^n,T^n[-2n]) != 0
    for every n≥1.

The actual-counit self-Hom stabilization argument of the preceding
note excludes every eventual counit. The selected top cohomology
M(H^nY)^(b^n) and the source's unbounded terminating depths exclude
every eventual opposite unit by the same adjunction argument there.

## 4. Scope and the remaining changed-coefficient problem

The conclusion holds for all finite coherent selector lifts retaining
this faithful two-layer coefficient algebra, whether or not delta
commutes with eta. In particular varying the two similar nilpotent
matrices or their invertible connecting map cannot remove the
extreme-map obstruction within this construction class.

This does NOT prove that an arbitrary pre-existing nilpotent
endomorphism of an arbitrary selector has such a strict annihilated
word. Vanishing on selected cohomology alone need not be a strict
relation on that kernel. Nor does this classify coefficients in
three or more cohomological layers with differential, or general
nonconservative nilpotent-cone kernels.

## Canonical implications

Claim5 excludes this entire coherent two-layer finite-coefficient construction class. Coefficients with more layers or a differential, and arbitrary earlier lifts without the strict operator-algebra relations, remain outside this result.
