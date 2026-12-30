# Zero-class detectors exclude every perfect-kernel shifted period on Z

Date: 2026-10-10T05:51:29+09:00
Agent: /root (recording; constructing provenance retained below)
Constructing agent: /root/regular_ext_construction.
Status: proved/agent; not independently audited or owner-checked.
No computation, expanded endomorphism allocation, or data file.

## 1. Statement and exact scope

Let C be the perfect category of the formal two-object graded category
with exceptional objects E,F, arrows

    α1,α2:E→F of degree0,
    β1,β2:E→F of degree1,

and no other nonidentity maps. In particular no two nonidentity arrows
are composable. Put

    Yi=Tw(E⊕F,d=βi),
    Z=Cone(α1:Y1→Y2),                                    (1.1)

where the second map is the off-diagonal E→F map. This is the designated
four-cell Z, not the earlier generator G. Its established ordinary A10
model is

    Z^-2=V, Z^-1=U⊕V, Z^0=U,
    d^-2=(b2,0)^t, d^-1=(x21,b1), x21=b2 a1.              (1.2)

The theorem is:

    If H:C→C is induced by a perfect C-C kernel and H_*=0 on K0(C),
    then H^p(Z) is not isomorphic to Z[t] for any p≥1 and any t∈Z.

The proof does not restrict the size, image coefficients, arrow maps,
or intermediate coefficient algebra of H. It therefore closes this
specific Z-periodicity question even through the full D160 model.
It does NOT exclude every other zero-class periodic witness, every
zero-K0 functor, or any new source with different relations. It does
not prove GSC; the existing intrinsic-adjunction symmetry theorem on
C is a separate input and is not used in this proof.

## 2. An exact finite model for every object and every derived map

Write R=k e_E⊕k e_F, and let V_arr be the graded arrow bimodule.
The dg algebra of the source is R⊕V_arr with zero differential and
V_arr⊗_R V_arr=0. Its relative bar bimodule resolution has only one
nonidentity-arrow term:

    C⊗_R V_arr⊗_R C → C⊗_R C → C.                       (2.1)

The first map is left multiplication minus right multiplication, with
the standard graded signs. Exactness follows directly by separating
the identity paths and the four length-one paths. This provides the
complete derived-map complex; no longer-arrow term is suppressed.

Every perfect object W can be represented by a finite minimal right
dg module with vertex spaces

    A=H*RHom(E,W), B=H*RHom(F,W),

zero internal differentials, and four actual graded linear maps

    αj:B→A of degree0, βi:B→A of degree1.                 (2.2)

Here is why passing to vertex cohomology loses no module structure.
Choose contractions of the two vertex complexes onto their cohomology.
Transfer each arrow to p_A a i_B. Higher transferred module operations
would require at least two composable nonidentity arrows, so they are
zero. The comparison has its vertex quasi-isomorphisms and the
one-arrow homotopies supplied by the contractions. The finite bar
model (2.1) strictifies that comparison. Thus (2.2) is an equivalent
object in the derived module category, not merely a list of dimensions.
Equivalently this is the length-one homotopy-coherent diagram model
for a free two-object category. Properness makes all vertex spaces
finite, and smoothness of the source makes these finite modules perfect.

For two such minimal modules, a derived map of degree n is represented
in (2.1) by:

    vertex maps f_A,f_B of degree n;
    one homotopy h_a:B→A' of degree n+|a|-1 for each arrow a.

The cocycle condition on the vertex maps is graded commutation with
all four arrows. The additional terms are the complete one-arrow
bar terms. For degree zero, therefore, the vertex maps strictly
commute with (2.2), while the remaining terms have degrees

    h_αj:-1, h_βi:0.                                    (2.3)

We retain these terms below and prove that their evaluation vanishes;
we do not identify derived maps with strict module maps.

## 3. Classification of a zero-class detector with two evaluation cells

Suppose

    [W]=0 in K0(C),
    RHom(Z,W)≅k[-1]⊕k[-2].                              (3.1)

The Euler matrix of E,F is the identity: the two degree-zero and two
degree-one cross arrows cancel. Consequently [W]=0 is equivalent to
χA=χB=0. In particular the unsigned dimensions a=dim A and b=dim B
are even.

Put Ci=A⊕B with differential βi:B→A. Applying RHom(-,W) to (1.1)
gives the actual complex

    D(W)=C1[-1]⊕C2,

whose additional differential is α1 from B in C2 to A in C1[-1].
All differentials go from a B cell to an A cell. Fixed choices of
cone signs will be understood; changing these signs rescales the
displayed maps and does not affect the argument.

Let ri be the total rank of βi and let s be the rank of

    ker β2 → coker β1

induced by α1. The ordinary cone cohomology formula gives

    dim H*D(W)=2(a+b-r1-r2-s).                            (3.2)

Set u=a-r1 and v=b-r2. Since s≤min(u,v), the value2 in (3.1) implies

    u+v-s=1, hence u≤1 and v≤1.

Moreover a-b≤u and b-a≤v. Since a,b are even, a=b. Thus exactly three
rank patterns remain:

1. β1 is invertible and β2 has corank1;
2. β2 is invertible and β1 has corank1;
3. both have corank1 and α1 induces an isomorphism
   ker β2→coker β1.

These are total ranks of the ACTUAL graded maps, not just numerical
Euler equations.

Regard βi as a degree-zero map B→A[1]. In case1, β1 identifies A[1]
with B. The only zero-primary block of the resulting endomorphism β2
lies in one graded degree, because its total corank is1. Its kernel
and cokernel contribute to D(W) in consecutive degrees g,g+1.
Equation(3.1) forces g=1. Hence β2 is invertible in degree0 and β1
is invertible in degree1. In case2 the analogous two degrees are
g+1,g+2 because of C1[-1]; thus g=0, with the same conclusion.

For case3, let the one-dimensional kernel and cokernel of
βi:B→A[1] occur in degrees pi and qi. Equality of the two graded
dimension differences gives

    t^q1-t^p1 = Hilb(A[1])-Hilb(B) = t^q2-t^p2.           (3.3)

If either difference is nonzero, the two ordered pairs are equal.
The α1 bridge has degree-1 as a map B→A[1], so its nonzero action
forces q1=p2-1. In that case p1=p2 and q1=q2=p1-1. Evaluating (3.3)
at t=-1 gives ±2, contradicting χ(A[1])=χ(B)=0.

Therefore both differences in (3.3) are zero: pi=qi for each i and
A[1],B have the same graded dimensions. The bridge then forces
p2=p1+1. The surviving classes are ker β1 in C1[-1] and coker β2
in C2, in degrees p1+1 and p1+2. Equation(3.1) gives p1=0,p2=1.
Again β2 is invertible in degree0 and β1 in degree1.

We have established, for EVERY W satisfying (3.1),

    β2:B^0→A^1 is an isomorphism,
    β1:B^1→A^2 is an isomorphism.                        (3.4)

Outside degree0, β1 is invertible; outside degree1, β2 is invertible.
Some of their indicated maps may be between zero spaces, which is
harmless. The three rank patterns specify which exceptional map is
singular. No size or degree-amplitude bound was imposed on W.

## 4. A single corank-one endomorphism controls both evaluations

Use (3.4) to identify

    V=B^0=A^1 via β2,
    T=B^1=A^2 via β1.

The names V,T here denote vector spaces, not the ordinary projective
V or the earlier generator. Put

    P=β1:B^0→A^1,
    Q=β2:B^1→A^2,
    L=α1:B^1→A^1

in these identifications. The only possibly noninvertible block of
the differential D(W) is the SINGLE endomorphism

    M_W = [[P,L],[0,Q]] : V⊕T → V⊕T.                    (4.1)

Its domain consists of the B cells in total degree1 and its target
of the A cells in total degree2. All the other degree blocks of
D(W) are invertible, since their diagonal β maps are invertible.
Consequently

    H¹D(W)=ker M_W, H²D(W)=coker M_W,                    (4.2)

both of dimension1. Thus M_W is a corank-one endomorphism of a
finite vector space. The two evaluation groups arise from its SAME
domain/codomain vector space; they are not unrelated scalar factors.

Let f:W→W' be any derived degree-zero map. Its vertex part satisfies
the β2 equation in degree0 and the β1 equation in degree1. Under
(3.4), the map on the domain of (4.1) and the map on its codomain
are therefore the SAME block-diagonal map

    h=diag(f_B^0,f_B^1).

The remaining two β equations and the α1 equation give exactly

    h M_W = M_W' h.                                     (4.3)

The α2 equation and maps in other degrees can restrict h further,
but cannot enlarge this space of intertwiners.

It remains essential to account for (2.3). On D(W), each one-arrow
bar term sends a B cell to an A cell and kills all A cells. There
is no longer-arrow contribution, either in the source bar resolution
or in the twisted complex Z. The H² class in (4.2) has a pure A
representative, so its image under a bar term is zero. The H¹ class
has a pure B representative; a bar term sends it to a pure A
cochain in degree1. Every such cycle is a boundary, since all blocks
except (4.1) are invertible and (4.1) targets degree2. Hence ALL bar
terms evaluate to zero on both groups in (4.2).

We conclude that the complete characteristic map

    Hom_C(W,W') → Hom(H¹D(W),H¹D(W'))
                    ⊕ Hom(H²D(W),H²D(W'))               (4.4)

is induced entirely by intertwiners (4.3). This conclusion concerns
actual derived maps, including their possible homotopies.

## 5. The corank-one linear-algebra lemma

Let M,N be endomorphisms of finite vector spaces, each with
one-dimensional kernel. For any h with hM=Nh, consider its actions
on kernel and cokernel. The image of the full intertwiner space in

    Hom(ker M,ker N)⊕Hom(coker M,coker N)

has dimension at most1.

Proof: Fitting decomposition separates the invertible part from the
zero-primary part. The latter is a single nilpotent Jordan block,
since its kernel has dimension1. This statement requires no algebraic
closure: a nilpotent matrix has its usual rational Jordan form over
the given field. Let the two zero-block sizes be n,m. Intertwiners
on them are k[t]-maps k[t]/t^n→k[t]/t^m.

If n=m, the constant coefficient of the image of1 is the same scalar
on the socle (kernel) and the top (cokernel). If n<m, every image
of1 is divisible by t^(m-n), so the cokernel map is zero. If n>m,
the source socle t^(n-1) maps to zero, so the kernel map is zero.
Maps to or from the invertible Fitting parts do not affect either
group. In all three cases the two scalars lie in a fixed line.

Applying this lemma to (4.4) proves the detector theorem:

    For ANY two zero-class W,W' satisfying (3.1), the complete
    degree-zero evaluation map (4.4) has rank at most1.    (5.1)

## 6. The ordinary two-arrow action has rank two

Return to the ordinary A10 model (1.2). Let S_U,S_V be its simple
modules. Their evaluation groups have bases

    RHom(Z,S_U): u0 in degree0, u1 in degree1,
    RHom(Z,S_V): v1 in degree1, v2 in degree2.

Let ξ1,ξ2∈Ext¹(S_U,S_V) be the classes dual to b1,b2. Their Yoneda
actions are

    ξ1(u0)=v1, ξ1(u1)=0,
    ξ2(u0)=0,  ξ2(u1)=v2.                               (6.1)

For an explicit derivation, the first projective differential of
S_U is (b1,b2):V²→U. Lifting u0 along U→S_U and then along this
differential sends the V summand of Z^-1 to the first V coordinate.
The quadratic term x21=b2 a1 lifts through the second coordinate
by a1:U→V, which vanishes after projection to S_V. This gives the
first pair of values in (6.1). For u1, the relevant differential
of Z is b2:V→U, which lifts by the identity into the second V
coordinate. This gives the second pair. Shift signs can rescale
the nonzero values, but cannot change their linear independence.

Thus evaluation of Ext¹(S_U,S_V) on these two degrees has rank2.

## 7. Contradiction for any zero-K0 perfect kernel, including all periods

It suffices first to treat HZ≅Z[t]. A perfect kernel on the smooth
proper category C has a compact right adjoint R. The nondegenerate
Euler form gives

    χ(HX,Y)=χ(X,RY).

Since H_*=0, it follows that R_*=0 as well. Define the normalized
detectors

    W_U=R(S_U)[t-1], W_V=R(S_V)[t].                      (7.1)

Both have zero class. Adjunction and HZ≅Z[t] show that both satisfy
(3.1). The shifts in (7.1) follow from
RHom(Z[t],S)=RHom(Z,S)[-t]; in particular both normalized evaluations
are in degrees1 and2.

Every ξi becomes an actual degree-zero map W_U→W_V. Naturality of
adjunction identifies its evaluation with (6.1), up to the fixed
isomorphism HZ≅Z[t] and the harmless one-dimensional basis changes.
These two maps therefore have independent evaluated scalar pairs.
This contradicts (5.1).

Finally, if H^p Z≅Z[t] for p≥1, apply the same argument to H^p.
Composition preserves perfect kernels, and (H^p)_*=0 whenever
H_*=0. This proves the theorem with ALL positive periods and all
integer shifts.

## 8. Positive detector constructions retained inside the obstruction

The root suggested a new eight-cell detector with β1 ranks(1,2)
and β2 ranks(2,1), and an α1 map pairing the latter kernel with the
former cokernel. This is case3 of section3 and is a valid positive
finite construction. Its diagonal instance contains the following
even smaller four-cell detector W*:

    B: e0 in degree0, e1 in degree1;
    A: f1 in degree1, f2 in degree2;
    β1(e0)=0, β1(e1)=f2;
    β2(e0)=f1, β2(e1)=0;
    α1(e1)=f1, α1(e0)=0; α2=0.                          (8.1)

It has zero class and is in NEITHER Y1^perp nor Y2^perp. Its
evaluation classes are e0 in C1[-1] and f2 in C2, in degrees1 and2.
The single endomorphism in (4.1) is the two-dimensional nilpotent
Jordan block [[0,1],[0,0]]. The eight-cell diagonal version adds
a summand whose Z-evaluation is zero. General nonsplit eight-cell
choices are also included in (5.1); no simultaneous diagonalization
of their P,Q,L was assumed.

The original four-dimensional W and its swapped-β family likewise
remain valid actual modules. The separate chart note preserves their
explicit bar calculations. The general obstruction does not erase
these constructions: it identifies the missing independent map action
which their two-dimensional evaluation groups cannot supply.

## Provenance and stopping point

The exact objects C,A10,Z and the ordinary projective model are prior
constructing inputs, not independently audited here. The root's
eight-cell suggestion prompted the general graded-detector analysis.
The finite minimal-module/bar description, classification, common
corank-one endomorphism, ghost evaluation argument, and periodicity
theorem are new constructing work of /root/regular_ext_construction.
The original K10 conservativity and intrinsic-preimage theorem and
the full D160 positive Morita model remain valid separate results.
This note closes the designated Z periodicity interface; it makes no
claim about a different witness or a GSC counterexample.

## Canonical implications

The designated four-cell Z is excluded as a shifted-periodic witness for
every perfect zero-K0 return, including through the full D160 model.
Claim58 retains its separate conservativity and preimage statements.
Other witnesses and changed sources remain open.
