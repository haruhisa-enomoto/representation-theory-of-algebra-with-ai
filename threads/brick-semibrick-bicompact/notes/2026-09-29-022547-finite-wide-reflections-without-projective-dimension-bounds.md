# Finite wide reflections without a projective-dimension bound

Date: 2026-09-29T02:25:47+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

## Statement

Let A be a finite-dimensional algebra over a field k. All modules are
finite-dimensional left modules. Let W be a nonzero wide subcategory
with a finite intrinsic projective generator P. Set

    F={X:Hom_A(P,X)=0},
    E={X:Hom_A(P,X)=Ext_A^1(P,X)=0}.

Write C=End_A(P)^op and choose the exact equivalence

    Phi:mod C -> W,       Phi(C)=P.

The action on Ext_A^1(P,X) is by precomposition, with the corresponding
left C-module convention. For a finite projective presentation
0 -> Omega P -> P_0 -> P -> 0, put

    c(P)=1+(dim_k P)(dim_k Omega P).

No bound on pd_A P is assumed in the following theorem.

**Theorem 1.** The inclusion E -> mod A has a finite left adjoint L.
For X in F its unit is the natural exact sequence

    0 -> X -> X^+ -> Phi(Ext_A^1(P,X)) -> 0,                 (1)

where X^+=L(X). In particular,

    dim X^+ <= dim X+(dim P) dim Ext_A^1(P,X)
             <= c(P) dim X,
    dim L(M) <= c(P) dim M       for every finite M.        (2)

The functor (+) is fully faithful on

    C_W={X:Hom_A(W,X)=0=Hom_A(X,W)}.

It consequently preserves ordinary bricks and semibricks there.

For an exact sequence 0 -> X -> Y -> Z -> 0 in F, put

    D=im[Ext_A^1(P,Z) -> Ext_A^2(P,X)]

as a C-module. There is a natural ambient exact sequence

    0 -> X^+ -> Y^+ -> Z^+ -> Phi(D) -> 0.                  (3)

Thus E is wide if and only if (+) is exact on F. The usual hypothesis
pd_A P<=1 makes D vanish, but finite existence, the size bound and
full faithfulness do not require it.

If E is wide, it is equivalent to the finite module category of an
algebra with n-r simple classes, where n is the number for A and r
is the number for W. In this case T_A(W) is functorially finite.
Thus wideness suffices for the rank drop in
[Claim 136](../CLAIMS.md#136-projective-generators-of-canonical-wide-subcategories-reduce-rank),
even when pd_A P is infinite. A finite reflector alone does not
establish wideness. The older reconstruction of arbitrary wide
supercategories retains its projective-dimension hypothesis.

## Identifying the perpendicular

Intrinsic projectivity and extension closure give

    Ext_A^1(P,W)=0.

Also Hom_A(P,X)=0 is equivalent to Hom_A(W,X)=0: every W-object
is a quotient of a finite sum of copies of P, and P belongs to W.

Suppose X has Hom_A(W,X)=0 and Ext_A^1(P,X)=0. For Y in W, choose
0 -> K -> P^a -> Y -> 0 in W. Then Hom_A(K,X)=0, and the long exact
sequence embeds Ext_A^1(Y,X) into Ext_A^1(P^a,X)=0. Consequently

    E={X:Hom_A(W,X)=Ext_A^1(W,X)=0}.                         (4)

These equalities do not require higher ambient Ext vanishings.

## The universal extension of an entire finite wide category

Fix X in F. The finite-dimensional-valued contravariant functor

    Ext_A^1(-,X)|_W

is left exact. Indeed, for an exact sequence inside W the preceding
Hom terms vanish, leaving an injection at the first Ext term.

Here is an explicit representability calculation. For Y in W choose
a projective presentation P^b -> P^a -> Y -> 0 in W, and denote the
image of its first map by K. Applying Hom_A(-,X) to
0 -> K -> P^a -> Y -> 0 identifies Ext_A^1(Y,X) with the kernel of

    Ext_A^1(P^a,X) -> Ext_A^1(K,X).

Applying it to a surjection P^b -> K shows that Ext_A^1(K,X) embeds
into Ext_A^1(P^b,X), since that surjection's kernel belongs to W.
Hence

    Ext_A^1(Y,X)
      =ker[Ext_A^1(P^a,X) -> Ext_A^1(P^b,X)]
      =Hom_C(Hom_A(P,Y),Ext_A^1(P,X)).                      (5)

The identifications are natural; equivalently, they are the
evaluation map for the left exact functor. Put

    Q_X=Phi(Ext_A^1(P,X)).

Equation (5) gives natural isomorphisms

    Hom_A(Y,Q_X) -> Ext_A^1(Y,X),       Y in W.              (6)

Take the extension (1) corresponding to id_(Q_X). Its connecting
maps in (6) are isomorphisms, by naturality of Yoneda pullback.
The long exact sequences then give Hom_A(W,X^+)=0. For Y=P,
intrinsic projectivity gives Ext_A^1(P,Q_X)=0, so the same sequence
also gives Ext_A^1(P,X^+)=0. Equation (4) now puts X^+ in E.

For V in E, applying Hom_A(-,V) to (1) gives

    Hom_A(X^+,V) = Hom_A(X,V),                              (7)

because both Hom_A(Q_X,V) and Ext_A^1(Q_X,V) vanish. This proves
the reflection property on F and determines its maps functorially.
The quotient functor in (1) is the natural functor Q_X displayed
above; the naturality of (6) supplies the corresponding diagrams
of extensions.

The representability mechanism also occurs in the earlier
[finite Serre-block construction](2026-09-08-090516-finite-serre-block-gluing.md).
Here it is applied directly in mod A, without a derived adjunction
or a projective-dimension restriction.

## Global reflection, bounds and ordinary bricks

Let f_W(M) be the torsionfree quotient for the torsion pair
(T_A(W),F). All maps from M to an E-object kill its T_A(W)-torsion
radical. Therefore

    L(M)=(f_W(M))^+

is a left adjoint to E -> mod A.

Since P generates W, evaluating a basis of Hom_A(P,Q_X) gives an
epimorphism onto Q_X. Under Phi,

    dim Hom_A(P,Q_X)=dim Ext_A^1(P,X).

Thus dim Q_X <= (dim P) dim Ext_A^1(P,X). The projective
presentation of P bounds the latter Ext dimension by
(dim Omega P)(dim X). This proves (2), also for arbitrary M because
dim f_W(M)<=dim M.

For X,Y in C_W, equation (7) and the extension for Y give

    Hom_A(X^+,Y^+)=Hom_A(X,Y^+)=Hom_A(X,Y).                  (8)

For the second equality use Hom_A(X,Q_Y)=0. This proves full
faithfulness, including preservation of the ordinary endomorphism
rings. No quotient or stable endomorphism ring is substituted here.

## The exact defect and the wide condition

Given 0 -> X -> Y -> Z -> 0 in F, the long exact sequence starts

    0 -> Ext_A^1(P,X) -> Ext_A^1(P,Y)
      -> Ext_A^1(P,Z) -> D -> 0.

Applying the exact equivalence Phi gives the same sequence for
Q_X,Q_Y,Q_Z,Phi(D). Compare it with the natural sequences (1).
The snake lemma, or the associated four-row diagram, gives (3).
In particular (+) preserves the left exact part of every sequence
in F.

The category E is always closed under extensions and kernels of
maps between its objects. For kernels, if V -> V' has V,V' in E,
its image I has Hom_A(P,I)=0 because I is a submodule of V'.
The sequence 0 -> K -> V -> I -> 0 then gives both vanishings
defining E for K.

If E is wide, its inclusion into mod A is exact. Its left adjoint
L preserves cokernels, so (+)=L|_F is right exact on sequences in F.
Together with (3), this proves exactness on F.

Conversely, suppose (+) is exact on F. For a map V -> V' in E,
its kernel K is in E and its image I is in F. Apply (+) to
0 -> K -> V -> I -> 0. Its unit diagram shows I=I^+, so I is
in E. If Z=coker(V -> V'), the sequence
0 -> I -> V' -> Z -> 0 first gives Hom_A(P,Z)=0, because
Ext_A^1(P,I)=0. Thus it too lies in F; exactness of (+) makes
Z=Z^+, hence Z belongs to E. We have proved that E is wide.

The [existing dimension-two example](2026-09-23-130504-removing-finite-canonical-wide-subcategories.md#gain-and-remaining-limitation)
already shows this defect can be nonzero. Its finite reflector is
therefore compatible with failure of wideness. That inherited example
is not re-audited here.

## A wide perpendicular has the expected finite rank

Suppose E is wide. Put G=L(A). The adjunction gives

    Hom_E(G,-)=Hom_A(A,-)|_E.

This is exact, so G is projective in E. It generates E: an ambient
epimorphism A^m -> Z, for Z in E, factors through G^m -> Z, and the
latter is still an epimorphism. Its kernel belongs to E. Thus G is a
finite projective generator, and E has a finite-dimensional algebra
model. The zero category is permitted.

Let I be a finite intrinsic injective cogenerator of E. Every X in F
embeds into X^+ in E by (1), and X^+ embeds into a finite sum of I's.
Conversely I is in F, which is submodule-closed. Consequently

    F=Sub_A(I).

The torsion pair (T_A(W),F) is therefore functorially finite. Let S
be the simple semibrick of W and let U be the simple semibrick of E.
We have T_A(W)=T_A(S) and

    F=F_A(E)=F_A(U).

The first equality follows also directly from F=Sub_A(E). By the
injectivity of the semibrick-to-generated-class maps, S and U are
the two semibricks associated with this functorially finite torsion
pair. Their two-term simple-minded collection has n objects. Hence

    |U|=n-|S|=n-r.                                         (12)

The dictionary used here is Asai, *Semibricks*, arXiv:1610.05860v5,
`source/arxiv-source.tex`: lines 1018--1042 give injectivity of
T on semibricks, with the dual for F; lines 2540--2575 give the
cardinality and the torsion-pair correspondence for two-term
simple-minded collections. The field convention is at line 621.
The source states right modules; applying it to A^op gives the
left-module convention here. These are also the standard dictionaries
used in the earlier proof of Claim 136.

This extends the rank-drop conclusion to a strictly larger scope.
For example take the four-dimensional algebra with arrows

    a:1 -> 2,       b:2 -> 1,       ba=ab=0,

and left representations. Let W=add S_1, so P=S_1. Its syzygies
alternate S_1,S_2, and pd_A P is infinite. Nevertheless

    Hom_A(S_1,X)=ker X(a),
    Ext_A^1(S_1,X)=ker X(b)/im X(a).

Their simultaneous vanishing makes X(a) injective, then forces
X(b)=0 by ab=0, and finally makes X(a) surjective. Thus E consists
exactly of the modules with a invertible and b zero. It is the
one-simple wide category add P_1. This direct calculation works
over every field; no computational evidence is used.

## Transport when the defect vanishes

Suppose E is wide and D is a finite semibrick containing S, the
simple objects of W. Put T=T_A(D) and F_D=D^perp. The torsion
decomposition of an E-object Z stays in E. Indeed both tZ and fZ
have Hom_A(P,-)=0, the first as a submodule of Z and the second
because fZ is in F_D. The long exact sequence gives
Ext_A^1(P,tZ)=0; wideness then puts fZ in E too.

For X in F_D, its universal extension X^+ remains in F_D: the
vanishing for S follows from X^+ in E, and for a member R of D
outside S use Hom_A(R,X)=Hom_A(R,W)=0 in (1). Therefore, writing
F'=F_D intersect E, we have

    F_D=Sub_A(F').

Equation (8) makes the reflected R^+ a semibrick in E. Equation (7)
identifies its right Hom perpendicular with F', so these are the
lower labels of the restricted torsion pair. If the original pair is
bicompact, each upper canonical label has Hom and Ext^1 vanishing
from W and already belongs to E.

For finiteness transport use the finite right adjoint R_E of the
inclusion E -> mod A. It exists from the finite algebra model just
proved: under that model it is Hom_A(G,-), where G=L(A) is its
intrinsic projective generator. It is left exact on mod A.

For N in F_D, the object R_E(N) belongs to F'. Indeed, for every
reflected lower label R^+,

    Hom_E(R^+,R_E(N))=Hom_A(R^+,N)=0.

The last vanishing follows by restricting a map R^+ -> N to R;
the kernel of restriction is Hom_A(Q_R,N)=0, and Hom_A(R,N)=0.

If F_D=F_A(N), apply R_E to a filtration with factors in Sub_A(N).
Left exactness makes each new filtration step an extension of the
preceding image by a subobject of R_E of the corresponding factor.
Those latter objects embed in finite sums of R_E(N). For an object
of F' the total image is the original object. The same left exactness
applies to embeddings when F_D=Sub_A(N). Conversely, use
F_D=Sub_A(F') and the exact inclusion E -> mod A. This proves

    F_D=F_A(N)     => F'=F_E(R_E(N)),
    F'=F_E(N')     => F_D=F_A(N'),
    F_D=Sub_A(N)   => F'=Sub_E(R_E(N)),
    F'=Sub_E(N')   => F_D=Sub_A(N').

Exactness of (+) on sequences inside F_D is not being used to
infer that it preserves every ambient monomorphism between F_D
objects: its cokernel could lie outside F_D. The right adjoint
supplies the required preservation of subobjects directly.

Both torsion classes have the displayed finite semibrick generators.
These equivalences preserve and reflect cocompactness and functorial
finiteness, hence also bicompactness. Thus the canonical torsion-pair
transport, as well as rank drop, requires wideness of E rather than
the stronger sufficient condition pd_A P<=1. Vector-space duality
gives the corresponding injective statement.

## Universal semibrick chains stop

Assume now that k is algebraically closed, S is a nonempty finite
semibrick, W=Filt(S) has the finite projective generator P, and U is
a brick Hom-orthogonal in both directions to S.

Starting at E_0=U, take universal extensions

    0 -> E_i -> E_(i+1) -> V_i -> 0,
    V_i=direct-sum_(S in S) S^(dim Ext_A^1(S,E_i)),           (9)

so that the connecting maps Hom_A(S,V_i)->Ext_A^1(S,E_i)
are isomorphisms for every member S. Stop when V_i=0.

Before termination these modules form a monobrick chain. Indeed,

    Hom_A(S,E_i)=0,    Hom_A(U,E_i)=k,    E_i/U in W.         (10)

These statements follow inductively from (9). An endomorphism of E_i
is determined by its restriction to U: a map vanishing on U factors
through W, which has no maps to E_i. This proves End_A(E_i)=k.
Likewise a nonzero map E_i->E_j restricts nontrivially on U. Its
kernel, computed in the wide category Filt(S union {U}), has no
U composition factor, since its image contains U and E_i has that
factor once. The kernel is therefore in W. Equation (10) forces
it to be zero, proving the monobrick assertion.

This process cannot be infinite. Applying Hom_A(P,-) to
0 -> U -> E_i -> E_i/U -> 0 embeds Hom_A(P,E_i/U) into
Ext_A^1(P,U). Evaluation from P gives the uniform bound

    dim E_i <= dim U+(dim P) dim Ext_A^1(P,U).               (11)

Every nonzero step adds at least min_(S in S) dim S, so the number
of strict steps is at most

    floor((dim P) dim Ext_A^1(P,U) / min_(S in S) dim S).

At termination, Ext_A^1(S,E_i)=0 for every S; filtration and (10)
give E_i in E. Its extension of U has quotient in W, so (7) identifies
it with U^+. There is a dual statement using a finite intrinsic
injective cogenerator.

This bound uses only the finite wide generator. It does not assume
that T_A(S) is functorially finite and does not impose a bound on
the multiplicities in (9).

## Canonical implications

Claim 136 gains finite reflection, full faithfulness on the two-sided
Hom perpendicular, and an explicit exactness defect without a
projective-dimension assumption. If the defect vanishes, equivalently
if E is wide, its finite model has rank n-r and the canonical
torsion-pair transport applies. This includes generators of infinite
ambient projective dimension. The reconstruction of arbitrary wide
supercategories still uses pd<=1; it is not extended here.

For the chain route in brick-conjectures:56, repeatedly extending one
Hom-orthogonal seed by one fixed finite wide block always terminates,
even when the successive multiplicities are allowed to grow. It
therefore cannot supply the missing infinite monobrick chain under
the all-wide hypothesis.

Under finite-size uniqueness alone, a finite wide generator has still
not been obtained for an arbitrary semibrick. For a finite maximal
semibrick, qualitative Hom detection has also not yielded a uniform
bound by the two Hom dimensions. Neither of these open steps is
asserted by this note. No full brick-BT-connected target is resolved.
