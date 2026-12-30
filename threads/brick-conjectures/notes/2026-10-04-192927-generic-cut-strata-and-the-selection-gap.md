# Generic simple cuts and the two-summand selection gap

Date: 2026-10-04T19:29:27+09:00
Agent: Codex (GPT-6), constructing agent `/root/brick_nogap_structure`; lead integration.
Status: proved/agent for the propositions and matrix calculations below;
not independently audited or owner-checked. The proposed global selection
statement and brick no-gap remain open. No new computation is used.

Work over an algebraically closed field k. Let A be a finite-dimensional
basic representation-finite algebra, let M be a nonsimple brick, and let
S=S_i be a simple module. Modules are right modules. No faithfulness,
self-extension vanishing, or bound on endomorphism dimensions of cuts is
assumed.

The selection question is whether an M having no brick simple cut must have
a simple cut X direct-sum Y with End(X direct-sum Y)=k x k and a nonzero
cross-extension. The known extension construction would then give a brick
of dimension vector dim M-e_i. The results below separate three obligations:
finding a cut with endomorphism dimension two, ensuring it is decomposable,
and obtaining a nonzero cross-extension.

## 1. Every quotient-isomorphism stratum has an exact dimension formula

Put

    r = dim Hom_A(S,M),
    e = dim Ext^1_A(M,S),

and assume r>0. Simple submodules isomorphic to S are parametrized by
P(Hom(S,M))=P^(r-1): every nonzero map from S is injective, and two such
maps have the same image exactly when they differ by a nonzero scalar.

For an isomorphism class N which occurs as M/j(S), let T_N be the locus
of those simple submodules giving quotient N. For any j representing a
point of T_N set

    k_N = dim ker[ Ext^1(M,S) --j_*--> Ext^1(M,M) ].

Then k_N is independent of the choice of point in that stratum, and

    dim T_N = 1+k_N-dim End(N).                         (1)

Equivalently,

    dim End(N) = k_N-r+2+codim(T_N,P^(r-1)).           (2)

Here a constructible locus has the dimension of its closure.

**Proof.** First Hom(M,S)=0. Otherwise a nonzero f:M->S is surjective and
a nonzero j:S->M is injective. The composite jf is a nonzero endomorphism
of M whose image is simple. It cannot be scalar, since M is nonsimple.
This contradicts End(M)=k.

Apply Hom(M,-) to 0->S--j-->M->N->0. The relevant exact part is

    0 -> k -> Hom(M,N) -> Ext^1(M,S) --j_*--> Ext^1(M,M).

Thus dim Hom(M,N)=1+k_N. This shows independence of j within a quotient
isomorphism class.

Surj_A(M,N) is a nonempty open subset of the affine vector space Hom(M,N),
so it is irreducible of dimension 1+k_N. Sending a surjection to its kernel
is a morphism to the Grassmannian; its image is exactly T_N. Every fibre
over a kernel L is the variety of isomorphisms M/L -> N. After choosing
one isomorphism, it is Aut(N), the open unit group in End(N), and has
dimension dim End(N). The fibre-dimension theorem gives (1). In particular
T_N is constructible and irreducible. Rearrangement gives (2). QED.

Only this last use of geometric dimensions needs an infinite algebraically
closed ground field. Representation-finiteness is not needed for an
individual stratum; it is used in the next proposition to produce a dense
stratum of a single isomorphism class.

## 2. Generic quotient formula, including the nonrigid case

There are only finitely many module isomorphism classes of the fixed
dimension vector dim M-e_i: finite representation type and Krull-Schmidt
give finitely many possible multiplicities of indecomposable summands.
The finitely many T_N partition the irreducible space P^(r-1). Consequently
exactly one isomorphism class N_gen has a dense stratum, and that stratum
contains a nonempty open subset. Formula (2) gives

    dim End(N_gen)
      = 2-r+dim ker[Ext^1(M,S) --j_*--> Ext^1(M,M)]
      <= 2-r+e                                           (3)

for a general j.

Uniqueness follows because a dense constructible subset of an irreducible
variety contains an open subset; two disjoint such subsets cannot both
be dense. No indecomposability of the generic quotient is asserted.

Consequences of the exact formula:

* One always has r<=e+1. Indeed End(N_gen) has dimension at least one,
  and the kernel in (3) has dimension at most e.
* If r>e, the only possibility is r=e+1 and End(N_gen)=k. This recovers
  the strict local brick-cut criterion in this finite-type setting.
* If r>=e, there is a quotient with endomorphism dimension at most two.
  This is a conditional bound, not a universal End<=2 assertion.
* If Ext^1(M,M)=0, then every stratum satisfies the stronger identity

      dim End(N) = e-r+2+codim T_N.                       (4)

  In particular the generic value is exactly e-r+2, and its increase at
  an exceptional quotient equals the codimension of that quotient stratum.

## 3. Equality plus inaccessibility gives a stronger stratification

Assume r=e and none of these simple quotients is a brick. Then

    dim End(N_gen)=2,
    j_*: Ext^1(M,S)->Ext^1(M,M) is zero for every j:S->M,
    dim End(N)=2+codim T_N for every quotient stratum.    (5)

**Proof.** The generic endomorphism dimension is at least two by hypothesis
and at most two by (3). Equality in (3) forces ker j_* to have dimension e
for general j, so j_*=0 there. The assignment j -> j_* is linear from
Hom(S,M) to Hom_k(Ext^1(M,S),Ext^1(M,M)), by additivity of the second
variable of Ext. A linear map vanishing on a dense open cone is zero.
Therefore k_N=e=r for every j, and (2) gives the last equality. QED.

No self-rigidity was used. The conclusion concerns one active simple type;
it does not say that some active type has r=e in every inaccessible brick.

Any two-dimensional unital k-algebra is generated by one nonscalar element
and is either k x k or k[epsilon]/(epsilon^2). For End(N_gen), these cases
mean respectively:

    N_gen = X direct-sum Y, with X,Y Hom-orthogonal bricks;
    N_gen is indecomposable, with a nonzero square-zero endomorphism.

The geometric dimension formula does not distinguish the two alternatives.
Even the first alternative requires the separate nonzero-cross-Ext test
to yield a brick replacement.

## 4. The dual formulas for codimension-one submodules

Put

    t = dim Hom_A(M,S)>0,
    e' = dim Ext^1_A(S,M).

Simple quotients M->S, up to scalar, are parametrized by P^(t-1). For a
submodule isomorphism class N let U_N be its kernel locus, and for a map
q:M->S in that locus put

    l_N = dim ker[ Ext^1(S,M) --q^*--> Ext^1(M,M) ].

Then

    dim U_N = 1+l_N-dim End(N),
    dim End(N) = l_N-t+2+codim U_N.                     (6)

There is a unique generic class N_gen, and

    dim End(N_gen)=2-t+l_N <= 2-t+e'.                   (7)

If Ext^1(M,M)=0, then l_N=e' for every N. If t=e' and no kernel is a
brick, then every pullback map q^* above is zero and

    dim End(N)=2+codim U_N                             (8)

for every stratum.

**Proof.** Hom(S,M)=0 by the same nonscalar-composite argument. Applying
Hom(-,M) to 0->N->M--q-->S->0 gives

    0 -> k -> Hom(N,M) -> Ext^1(S,M) --q^*--> Ext^1(M,M).

Now Inj_A(N,M) is open in Hom(N,M). The morphism sending an injection to
its image has image U_N and fibres Aut(N), giving (6). Finite type gives
the generic class exactly as before. The equality case follows because
q -> q^* is linear, so vanishing for general q implies vanishing for all q.
This proves all the dual assertions directly. QED.

## 5. The complete M7 top-cut boundary

Use the ten-dimensional algebra and faithful brick M in
the [inaccessible-brick construction](2026-10-04-183811-faithful-finite-type-brick-without-simple-cuts.md). Their all-field matrices were constructed
there; finite type is the already-recorded campaign input. Its vertices
are (0,c,e,b), its arrows are x:0->0, u:c->0, v:0->e, w:c->b, and its
relations are x^2=xv=0. The module is

    M_0=k d1+k d2+k a,  M_c=k^2,  M_e=M_b=k,
    x=[[0,0,1],[0,0,0],[0,0,0]],
    u=[[1,0,0],[0,1,0]], v=(1,1,0)^T, w=(0,1)^T.

Every codimension-one submodule is obtained by replacing M_c by a line
L in k^2. For finite parameter t write L=k(1,t), and write L_infinity=k(0,1).
All other vertex spaces stay unchanged. At 0 an endomorphism commuting
with x has the form

    F0=[[r,s,j],[0,z,h],[0,0,r]].

The following calculations classify the endomorphism algebras of all cuts,
including every parameter over an algebraically closed field.

### Parameters t not in {0,-1,infinity}

Compatibility with u=(1,t,0), v and w=t gives

    Fc=Fb=lambda, Fe=lambda+s,
    F0=[[lambda,s,-t h],[0,lambda+s,h],[0,0,lambda]],
    (1+t)s=0.

Thus s=0. The remaining parameter h multiplies a nonzero square-zero
matrix, so

    End(N_t) = k[epsilon]/(epsilon^2).

These are indecomposable nonbricks; no semisimple endomorphism algebra of
dimension two occurs on this open set.

### Parameter t=0

Here w vanishes. Compatibility gives

    Fc=Fe=lambda, Fb=mu,
    F0=lambda I_3+h E_23.

The parameter h is square zero and belongs to the lambda factor, while
mu is independent. Hence

    End(N_0) = k[epsilon]/(epsilon^2) x k.

### Parameter t=-1

Now s is free in the finite-parameter formula. In addition to the identity,
take the endomorphism P given by s=1, lambda=h=0, and H given by h=1,
lambda=s=0. At vertex 0 they are

    P0=[[0,1,0],[0,1,0],[0,0,0]],
    H0=[[0,0,1],[0,0,1],[0,0,0]].

P has scalar 1 at e and zero at c,b; H is zero at all other vertices.
Direct multiplication gives

    P^2=P, H^2=0, PH=H, HP=0.

Consequently End(N_-1) is the algebra of upper triangular 2x2 matrices.
In particular it has dimension three, not k x k.

### Parameter infinity

Here u=(0,1,0) and w=1. The compatibility equations are

    Fc=Fe=Fb=lambda,
    F0=[[r,lambda-r,h],[0,lambda,0],[0,0,r]].

Multiplication on the parameters r,h is multiplication in the dual
numbers, and lambda is the independent other character. Thus

    End(N_infinity) = k[epsilon]/(epsilon^2) x k.

This calculation is valid in every characteristic; in characteristic two,
the exceptional point -1 is 1 and is still distinct from 0 and infinity.

Therefore this entire projective family of cuts has no point with
endomorphism algebra k x k. Its generic endomorphism dimension is two,
and each exceptional point has dimension three. The numerical pattern is
exactly (8): t=dim Hom(M,S_c)=2 and e'=dim Ext^1(S_c,M)=2 in this example.
The generic stratum has codimension zero and the three exceptional
strata have codimension one. The matrix calculation itself does not rely
on those homological identities.

This is a precise obstruction to using compactness or finite orbit count
to force a semisimple two-dimensional endomorphism ring inside one simple-
cut family. M7 nevertheless has a repairable simple-socle quotient at the
other end. Thus it does not refute the global selection statement.

## 6. Exact remaining gap and the scope of degeneration arguments

The geometry supplies a useful conditional first step:

    an active weak local inequality r>=e or t>=e'
        gives a cut with End dimension at most two.

If actual brick cuts are absent, it forces equality and the complete
stratification (5) or (8). The global theorem would still need to ensure
some suitable active type exists, then select the semisimple alternative,
then ensure its cross-extension is nonzero. None of those selections is
proved by the generic-stratum formula alone.

One also cannot invoke a general minimal-degeneration theorem to force
the required two summands. Bongartz, *On degenerations and extensions of
finite dimensional modules*, Lemma 4.3, printed page 260 (prepared local
source `references/derived/text/bongartz-degenerations-extensions.txt`,
page 16 of 43), assumes an extension-closed summand-closed category on
which extension order and degeneration order coincide. Only under that
hypothesis does the stated two-indecomposable description follow. Finite
representation type by itself gives Hom order = degeneration order,
not extension order = degeneration order: Zwara explicitly distinguishes
these on printed page 1314 of his 1999 paper. Accordingly these source
statements do not fill the selection gap.

The M7 calculation and the [faithful hereditary example](2026-10-04-192927-primitive-arrow-connectors-and-faithful-cut-obstructions.md) with a
semibrick cut but zero cross-Ext show that both the semisimplicity and
cross-extension steps need genuine information about other simple types
or the opposite cut direction. No further credible general implication
was established in this bounded follow-up.

## Canonical implications

The exact stratum formulas refine the local cut inequality without a
rigidity assumption. Equality and absence of a brick cut force generic
endomorphism dimension two, but do not force the semisimple alternative.
The complete M7 top-cut family has only dual-number generic endomorphisms
and dimension-three exceptional endomorphism algebras. Compactifying one
cut family therefore does not supply the required two-brick cut.
