# Preservation of the count by a dense exact functor with two adjoints

Date: 2026-12-26T11:39:19+09:00
Agent: /root/fresh
Status: proved/agent. Constructing agent's argument, without independent audit or owner check.

The construction considered here starts from an algebra extension B⊂A.
Restriction to projectives over B can define a complete resolving pair
over A, with core given by coinduction from B. This provides a way to
vary the numbers of simple and core labels. Under the projectivity
condition below, the two numbers must agree. We first give the exact
category argument that explains why.

## The adjunctions

Let E and D be idempotent-complete Krull–Schmidt exact categories with
enough projectives and injectives, finitely many indecomposable types of
each, and exact functors

    U ⊣ G ⊣ R,       G:E→D.

Suppose each object of D is a summand of some GX. Write L=UG and H=RG.
Suppose the counit of the first adjunction and unit of the second fit
in conflations

    KX → LX → X,        X → HX → JX

where KX is projective and JX injective in E. Then

    #proj E − #inj E = #proj D − #inj D.                        (1)

Here each count is of indecomposable isomorphism types. Write P and I
for additive generators of the projectives and injectives of E.
Exactness of the adjoints implies G preserves both classes. Consequently
GP and GI generate the two classes for D. For example, a projective
summand of GX splits off the image under G of a deflation onto X from a
projective, by projectivity in D.

### Comparing quotient categories

U induces a fully faithful functor

    D / [proj D] → E / [proj E].

It preserves projectives by adjunction. For Z in D write s_Z:Z→GUZ
for the unit. This is a split monomorphism by the triangle identity
on objects of the form GX and passage to summands. Fix a retraction
r_Z. If U f factors through a projective then so does
f=r_W G(U f) s_Z for f:Z→W, proving faithfulness on the quotient.

In E, U s_Z is a section of L(UZ)→UZ. Its complement is K(UZ),
which is projective. Hence U r_Z agrees with this counit modulo
projectives. For any g:UZ→UW the map r_W G(g) s_Z is therefore
carried by U to g modulo projectives, by naturality of the counit.
This proves fullness. Dually R induces a fully faithful functor modulo
injectives.

In a Krull–Schmidt category the quotient modulo projectives retains
the indecomposable nonprojectives as distinct nonzero objects with
local endomorphism rings. Indeed endomorphisms factoring through
projectives belong to the radical on each such object. The two fully
faithful functors thus give

    #nonprojective types of GI = #nonprojective types of LI,
    #noninjective types of GP = #noninjective types of HP.       (2)

### A second exact structure

Give E the smaller exact structure consisting of conflations sent to
split conflations by G. This is an exact structure since an exact
functor preserves the pushouts and pullbacks of conflations used in
the axioms and the composites of split deflations or inflations are
split. In this structure take W to be the extension and summand
closure of P and I. It is the summand closure of finite filtrations
by objects in add(P⊕I), by adding the complementary summands to the
ends of extensions as split sequences.

All objects UZ are projective in the smaller exact structure, by
adjunction, and all RZ are injective. In particular LI is projective
and HP is injective. They belong to W since

    KI → LI → I,           P → HP → JP

are split under G by the triangle identities. These conflations,
together with the projectivity of P and injectivity of I, give
projective resolutions and injective coresolutions of length at most
one for the generators of W, using add(P⊕LI) and add(I⊕HP)
respectively. Horseshoes extend the two bounds to filtrations. For a
summand, restrict a projective deflation to that target by composing
with the projection. Its kernel lies in W since it extends the
complementary summand by the old kernel. Thus W has enough projectives
from add(P⊕LI), and the dual argument gives enough injectives from
add(I⊕HP). The dimension bounds pass to summands by second Ext
vanishing in W. Splitting shows these are all the projectives and
injectives up to additive closure.

It follows that the two counts for W agree. Indeed K₀(W) identifies
with the split Grothendieck group of either class via alternating
resolution classes. Schanuel's lemma gives independence of the
resolution and horseshoes give additivity, on each side. Counting
the new summands in W gives

    #proj E + #nonprojective types of LI
      = #inj E + #noninjective types of HP.

In conjunction with (2) this is (1), since the projective-injective
types common to GP and GI cancel.

## Algebra extensions

Let B⊂A be a unital inclusion of finite-dimensional algebras over a
field and J=A/B the quotient bimodule. Assume that

    K=Hom_B(J,−): mod B→mod B

is exact with values in projectives. The action on each Hom space is
by precomposition with the right B-action of J. For instance, the
condition holds if J is a sum of bimodules Q⊗ₖ DQ' with Q,Q'
projective left B-modules, where D denotes vector-space duality.
Neither a ring retraction nor nilpotence of an ideal is assumed.

Write U for restriction and G=Hom_B(A,−) for coinduction. Then

    C = {X : UX is projective},       V = add G(mod B)

is a complete hereditary pair in finite left A-modules. Its core is
add GB, and the number of indecomposable types in GB is s(A).

Indeed J is left B-projective. Thus A is left B-projective and
0→K→UG→Id→0 is exact with the counit given by evaluation at 1.
The class C is resolving. For any A-module X the unit X→GUX is
monic and its cokernel belongs to C since U sends the unit to a
section with complementary summand K(UX). The usual adjunction on
projective resolutions gives Extⁿ_A(X,GY)=Extⁿ_B(UX,Y). Hence the
unit sequences are special preenvelopes and V=C^⊥₁ by splitting.
For a special precover of X take a projective presentation with
kernel N and push out the inclusion of N into the projective along
N→GUN. The middle object is in C by extension closure and the kernel
of its epimorphism onto X is GUN. This gives completeness. Also
UGB≅B⊕KB is projective, so GB is in the core. Each X in the core is
a summand of GUX by splitting, giving the reverse inclusion.

Apply (1) to E=mod B and D=V with the inherited exact structure.
The functors U and G restrict as required. The right adjoint of
G:E→V is R=Hom_A(GB,−) because G is represented by tensoring
with the bimodule GB, by finite presentations. It is exact on V
because GB belongs to C. Under

    R G Y ≅ Hom_B(UGB,Y)

the unit corresponds to precomposition with the counit UGB→B.
Its cokernel is Hom_B(KB,Y), which is injective because its Hom
functor is Hom_B(K(−),Y) by tensor adjunction and K is exact with
projective values. Here K(−)≅KB⊗_B− again follows by presentations.
This checks the second unit hypothesis. The projectives of V are
add GB and the injectives are add DA=add G(DB), by the special
precovers and coresolving closure, or by the first paragraph of the
proof of (1). The two counts therefore agree by (1).

## Canonical implications

In particular this way of constructing approximations does not give
a counterexample to the [single epimorphism test](2026-12-26-111259-a-parity-test-with-one-epimorphism.md).
For a general complete pair the comparison functor coming from an
exact special preenvelope can have a nonprojective kernel in the
first counit, so (1) does not settle the original question.
