# A single socle root gives a nonzero Toda bracket

Date: 2026-12-08T12:42:58+09:00
Agent: OpenAI Codex, trace-obstruction assignment.
Status: proved/agent for the classification and its conditional constructions.

Let C be a finite-dimensional symmetric algebra over a field k with a
homological augmentation ε:C→k, whose one-dimensional quotient module is
nonprojective. Equivalently, that module is nonprojective and self-orthogonal
(positive Ext vanishes). Let τ be a symmetrizing trace, and let s be dual
to ε under τ, so τ(sc)=ε(c). Then cs=sc=ε(c)s, τ(s)=1 and ε(s)=0:
otherwise s/ε(s) would split the regular-module augmentation. Thus ks is a
square-zero simple socle and ann_C(ker ε)=ks, by nondegeneracy.

## A one-dimensional enlargement

Adjoin one vector t to C with tc=ct=ε(c)t and t²=s. These identities are
associative, including the product of three copies of t since ε(s)=0.
On E=C⊕kt the trace τ extended by τ(t)=0 is symmetric and nondegenerate:
the new line is orthogonal to C and τ(t²)=1. The surjection
q:E→R=k[δ]/(δ²), c+at↦ε(c)+aδ, has kernel I=ker ε. If I=CeC is
stratifying, then the very same ideal is stratifying in E: e∈I, so te=et=0,
Ee=Ce, eE=eC, and the multiplication and all corner Tor groups agree.
An ideal coming from such a homological augmentation is always
stratifying. Indeed Tor₁^C(k,k)=0 gives I²=I; taking e to be the complement
of the scalar primitive vertex gives I=CeC, since modulo CeC the nilpotent
augmentation radical is idempotent. The standard idempotent homological
epimorphism criterion applies.

Now ann_E(I)=ks⊕kt and q(ann_E(I))=kδ. In particular multiplication by δ
on the inflated regular module X=R factors as X→E→X, using 1↦t and then
q. The projective-factor ideal on X is precisely the image of ann_E I, so
the nonprojective X is a stable brick. It is a nonsplit self-extension of
the scalar simple, with zero positive self-Ext by homologicality. The
threefold Toda criterion in the companion scratch note toda-stable-end.md
now gives a nonzero bracket with zero indeterminacy and nonformal dg Tate
endomorphism algebra of the scalar simple. In the normalized all-field
construction the corresponding bracket is zero.

Over every characteristic-zero field, given a connected
symmetric C and homological scalar quotient in canonical note
2026-12-06-165936-d2-trivial-extension-resolution-and-symmetric-stratifying-recollements.md,
Theorem 2.1(2). This produces dim E=411. The operation is
characteristic-free and works over every field admitting such an
augmentation; the existence of that input over finite fields is separate.

## Any split local symmetric summand

The preceding algebra is the socle connected sum with H=k[t]/t³.
More generally, let H be any nonsemisimple finite-dimensional split local
symmetric k-algebra with residue map ε_H:H→k, radical m and
socle kω=ann_H(m). Choose ω dual to ε_H for a symmetrizing trace τ_H.
Thus τ_H(ω)=1 and ω∈m. Set

    P=C×_k H,     E=P/k(s,−ω),     Q=H/kω.

Inside C⊕H with trace τ+τ_H the orthogonal complement of the codimension-one
subalgebra P is the line k(s,−ω), by evaluation against the functional
ε−ε_H. This line belongs to P, so its quotient is symmetric. The second
projection induces E→Q with kernel I embedded as (i,0): any kernel
representative with second component λω equals (c+λs,0) in E. Again the
e-corner and both exterior modules are literally unchanged, so the quotient
is homological. Its annihilator consists of pairs (as,h) modulo the
identified line, with h∈m, and is thereby identified with m via
(as,h)↦h+aω. Hence q(ann I)=m/kω=rad Q. The regular Q inflated to E is
therefore an indecomposable nonprojective self-orthogonal module with stable
endomorphism ring k. Taking H=k[t]/(t^{n+1}) realizes such modules with
ordinary endomorphism ring k[t]/tⁿ and arbitrary length n≥1. In all cases
dim E=dim C+dim H−2. For the commutative connected-sum model compare
Ananthnarayan–Avramov–Moore, arXiv:1005.1304v2, Section 2, and the
local source references/items/arxiv/1005.1304v2/source/arxiv-source.tex,
lines 557–585 for the operation and 1002–1011 for associative bimodules.
The finite associative symmetric and homological assertions
above follow directly from the trace and unchanged corner.

## The connected sum is forced by the stable-brick property

Conversely, let q:E→Q be a proper homological quotient of a finite
symmetric algebra onto a split local finite algebra with residue k.
Assume its inflated regular module is a nonprojective stable brick over k.
Write I=ker q and J=ann_E I. The trace identifies J with D_k Q as a
Q-bimodule, and the projective-factor formula gives q(J)=rad Q.
There are two canonically specified unital subalgebras of E:

    C=k·1+I,       H=k·1+J.

The intersection I∩J=kω is one-dimensional by rank-nullity on
J→rad Q. Its natural Q-bimodule actions are scalar (a nilpotent ideal
acts by zero on a one-dimensional module). Consequently τ_E(ω)≠0,
since otherwise ω is orthogonal to all of E. An element of the
trace radical of C lies in J, because it pairs to zero against the
ideal I, and it lies in C∩J=I∩J since q(J) is radical. As ω pairs
nontrivially with 1, restriction of the trace to C is nondegenerate.
The algebra H has radical J, since J^m=J·(rad Q)^{m−1} with the natural
Q-action, and quotient k. Its right socle has dimension one: in
J≅D_k Q, the annihilator of rad Q is the line D_k(Q/rad Q).
The trace is nonzero there, so its restriction to H is also nondegenerate
(every nonzero right ideal contains its simple socle).

Now IJ=JI=0, E=k·1+I+J, and q induces H/kω≅Q. The homomorphism
C×_k H→E, (a1+i,a1+j)↦a1+i+j, is surjective with kernel
k(ω,−ω). Thus E is the socle connected sum of these two canonical
subalgebras. Any stratifying idempotent e for I belongs to I; since
Je=eJ=0 one has Ee=Ce, eE=eC and I=CeC. Hence the augmentation
C→k is homological, with ann_C I=kω proving the scalar is nonprojective.
This proves a classification of the given quotients, on their original
algebras, without replacing the field or passing to a Morita context.

In particular if Q=k[δ]/δ², choose t∈J with q(t)=δ. This t generates the
regular Q-module J≅D_k Q≅Q: otherwise t∈J·rad Q=I∩J and q(t)=0.
Thus t²=t·δ is nonzero and spans kω. It follows that H=k[t]/t³ and
E is exactly the one-vector socle root of C described above. More
generally Q=k[δ]/δⁿ forces H=k[t]/t^{n+1} by the same generator
argument (the map J→Q has image the full radical).

In fact these are precisely the possible split local *symmetric* targets.
For such a Q, J≅D_k Q≅Q as bimodules, and every bimodule endomorphism of
the regular Q is multiplication by a central element. Thus rad Q=q(J)
must be a principal ideal generated by a central element z, whence
Q=k[z]≅k[t]/tⁿ by nilpotence. This includes the field for n=1.

For either Toda value the same canonical C=q⁻¹(k1) has a homological
scalar augmentation: for any e∈I generating the stratifying ideal,
Ee=Ce since xe=(xe)e and xe∈I; the right equality is immediate in
the same way. There is a direct trace characterization for dual numbers.
The radical of τ_E restricted to C is C∩J∩ker τ_E. If q(J)=kδ then
it is zero as above. If q(J)=0 then J⊂I and the trace radical is the
one-dimensional subspace J∩ker τ_E. Here the trace on J is nonzero,
since the element dual to the residue augmentation has trace 1. In the
latter case C modulo this canonical trace radical is symmetric. This
identifies the Toda dichotomy with degeneracy of the given trace on the
same codimension-one subalgebra in both cases.

## Commutative targets are exactly Teter rings

For Q commutative, D_k Q is a central Q-bimodule, so H in the splitting
above is commutative: j₁j₂=q(j₁)j₂=j₂q(j₁)=j₂j₁. The commutative
targets are precisely socle quotients of commutative split local
Gorenstein k-algebras, in other words Teter rings with a k-algebra
cover. For the conventional definition see Christensen–Striuli–Veliche,
arXiv:0812.4672v2, TeX lines 1607–1621, or Dao–Kobayashi–Takahashi,
arXiv:2005.02263v2, TeX lines 1104–1106. Teter's original article is
“Rings which are a factor of a Gorenstein ring by its socle,” Invent.
Math. 23 (1974), 153–162, DOI 10.1007/BF01405167. Ananthnarayan–
Avramov–Moore, arXiv:1005.1304v2, lines 1190–1231, treats square-zero
radicals, recalls the criterion and exhibits the maximal ideal of the
cover as the injective envelope over the quotient.

There is a field-linear test allowing arbitrary associative Q. There
exists a split local symmetric cover H with Q=H/soc H if and only if
there is a bimodule map f:D_kQ→Q with image rad Q satisfying

    w(f(v))=v(f(w))  for all v,w∈D_kQ.

Indeed the trace identifies rad H≅D_kQ by pairing against H/soc H,
and f is restriction of the quotient to rad H; symmetry gives the
displayed equation. Conversely the displayed symmetry and bimodule
linearity imply f(v)w=v f(w), on evaluating both sides against
any a∈Q. Put H=k⊕D_kQ with v·w=f(v)w. Associativity follows from
f(f(v)w)=f(v)f(w). The map (a,v)↦a1+f(v) is onto Q, with kernel
kε, the unique simple submodule of D_kQ (ε is the residue character).
The ideal D_kQ is nilpotent by its multiplication rule. The functional
τ(a,v)=v(1) is a trace and pairs its restriction to ker f nontrivially
with 1. Orthogonality of (a,v) with ker f forces a=0, and orthogonality
with D_kQ then forces f(v)=0. Thus the trace is nondegenerate, giving
the asserted symmetric cover. This construction for commutative Q is
commutative and supplies a k-algebra cover directly from the pairing.

For example if Q=k⊕V with V²=0, every nondegenerate symmetric form
B on V produces H=k⊕V⊕kω, with uv=B(u,v)ω and ω·(V⊕kω)=0.
The corresponding E=C⊕V has uv=B(u,v)s and cv=vc=ε(c)v. The scalar
simple then has ordinary Yoneda algebra T(V*) by the zero-differential
reduced bar for Q. Every such commutative Q is the universal deformation
ring of the distinguished one-dimensional simple: a deformation over a
commutative local Artin k-algebra T is an algebra map E→T lifting the
character (changes of basis act trivially). This map kills I=I² because
its image lies in the nilpotent maximal ideal of T, so it factors uniquely
through Q. The inflated regular Q is its universal family, self-orthogonal
with stable endomorphism algebra k.

## Fixed-field existence criterion

The following three existence assertions over a specified k are equivalent.

1. A finite symmetric algebra has a nonprojective one-dimensional
   self-orthogonal module.
2. A finite symmetric algebra has a nonprojective self-orthogonal module
   which is a stable brick over k.
3. A finite symmetric algebra has a homological quotient onto dual numbers
   whose regular module has projective-factor ideal kδ.

One implies two directly and three by the socle-root construction; three
implies two by inflation. Here is an elementary proof from two to one.
Let Y be the module over the symmetric algebra F; we use right modules.
Set D=End_F(Y), Y*=Hom_F(Y,F) and V=Y⊗_F Y*. Write
σ(y⊗f)(z)=y f(z), with image J the ideal of projective-factor maps in D.
The multiplication vw=σ(v)w=vσ(w) on V is associative. The functional
ℓ(y⊗f)=τ_F(f(y)) identifies V perfectly with the dual of D under
⟨d,v⟩=ℓ(dv), by tensor-Hom adjunction and symmetry of F. Moreover
ℓ(vw)=ℓ(wv) by cyclicity of τ_F.

Form the ordinary Morita-context algebra

    C = [ F   Y*    ]
        [ Y   k⊕V   ].

The two mixed-corner products are evaluation f(y) and y⊗f; the bottom
corner acts on Y via λ id+σ(v). The unitization k⊕V acts on Y* dually;
the compatibility identities are the definition of σ. The functional
on diagonal blocks τ_F(a)+ℓ(v) is a trace. The two off-diagonal blocks
are perfectly paired, as is the top-left block. Orthogonality of λ1+v
to V gives λ1+σ(v)=0. Since Y is nonprojective this implies λ=0, σ(v)=0.
Consequently ℓ(dv)=0 for all d∈J (use d=σ(w) and ℓ(wv)=ℓ(vw)), and
orthogonality to 1 gives ℓ(v)=0. The stable-brick hypothesis is D=k1+J,
so perfect pairing gives v=0. Hence C is symmetric.

For the top idempotent e, the ideal CeC has bottom term V; the ordinary
tensor multiplication Ce⊗_F eC→CeC is an isomorphism termwise. Its
positive Tor groups reduce to Tor_i^F(Y,Y*)=D_k Ext_F^i(Y,Y)=0.
Thus C→C/CeC=k is homological. If its right regular-module quotient
split, there would be an element x with scalar image 1 and x(CeC)=0.
The equality xe=0 kills its first column; multiplying its second column
into every y∈Y would impose id_Y+σ(v)=0, which contradicts
nonprojectivity. The scalar module is nonprojective, proving one.

## Source locators

- The concrete characteristic-zero input is [the stratifying-recollement construction](2026-12-06-165936-d2-trivial-extension-resolution-and-symmetric-stratifying-recollements.md). The dual-number deformation and the autonomous counterexample are in the [universal dual-number family](2026-12-08-121706-the-two-dimensional-module-is-the-universal-deformation-of-its-simple.md). The Toda test is the [companion proof](2026-12-08-124206-a-threefold-toda-bracket-detects-the-stable-end-ring-of-the-dual-number-family.md).
- Ananthnarayan, Avramov and Moore, *Connected sums of Gorenstein local rings*. The connected-sum definition, associative version, and topological example are in the versioned source lines 557–585 and 1002–1027, and their discussion of Teter's theorem is at lines 1190–1231. [arXiv:1005.1304v2](https://arxiv.org/abs/1005.1304v2)
- Christensen, Striuli and Veliche, *Growth in the minimal injective resolution of a local ring*. The definition of Teter rings and the identification of the injective hull appear in the versioned source lines 1607–1621. [arXiv:0812.4672v2](https://arxiv.org/abs/0812.4672v2)
- Dao, Kobayashi and Takahashi, *Trace of canonical modules, annihilator of Ext, and classes of rings close to being Gorenstein*. See the versioned source lines 1104–1106 for the same terminology. [arXiv:2005.02263v2](https://arxiv.org/abs/2005.02263v2)
- William Teter, *Rings which are a factor of a Gorenstein ring by its socle*, Invent. Math. 23 (1974), 153–162. [Published article](https://doi.org/10.1007/BF01405167)
