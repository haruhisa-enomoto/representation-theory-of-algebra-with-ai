# Simple socle ideals and rigid quotient lifts

Date: 2026-10-26T07:54:51+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent; not independently audited or owner-checked

Let A be basic and finite-dimensional over an algebraically closed field
of arbitrary characteristic, with at least two simple classes. Assume
E-finiteness and brick-finiteness of every nonzero proper quotient. Use
finite left modules. The canonical ideal reduction in
[the facet-annihilator note](2026-10-26-073800-facet-annihilators-and-canonical-ideal-submodules.md)
can be refined to have a kernel consisting of copies of just one simple.

There is a finite collection of tuples (J,S_j,t,eta), with J a nonzero
proper two-sided ideal, S_j simple, t a positive integer and eta a
primitive integral inward facet normal of Claim 162's cone, such that
every faithful tau-rigid M admits one tuple with

```text
J P_i is isomorphic to S_j^(t eta([P_i])) for every i,
J M is isomorphic to S_j^(t eta(g(M))),
Tor_1^A(A/J,M)=0,
N=M/JM is faithful tau-rigid over B=A/J, with pd_B N<=1.  (1)
```

Here t<=dim A, the exponent in JM is positive, and J is semisimple
and isotypic as a left A-module. The quotients N belong to fixed finite
additive collections, one for each J. If J is contained in rad A,
then J^2=0. Otherwise J=Ae_jA, P_j=S_j, and JM is the canonical
maximal submodule made of copies of that simple projective; N is then
tau-rigid of projective dimension at most one over A as well.

The assertion does not bound the exponent or the multiplicities in N.

## 1. The sequence on the original ideal parts splits

Fix the tuple (I,W,eta) provided for M by Claim 163's first note. Put
s=eta(g(M))>0. That note gives

```text
IM is isomorphic to W^s,
IP_i is isomorphic to W^(eta([P_i])),
Tor_1^A(A/I,M)=0.                                        (2)
```

Let 0 -> Q_1 -> Q_0 -> M -> 0 be a projective resolution. The Tor
vanishing means that its restriction to the I-parts is exact:

```text
0 -> I Q_1 -> I Q_0 -> I M -> 0.                         (3)
```

Writing a=eta([Q_1]), one has eta([Q_0])=a+s. Thus the three terms
in (3) are isomorphic to W^a, W^(a+s) and W^s, respectively.
The sequence splits. More generally, an exact sequence
0 -> X -> E -> Y -> 0 with E isomorphic to X direct-sum Y splits:
the equality

```text
dim Hom(Y,E)=dim Hom(Y,X)+dim End(Y)
```

forces Hom(Y,E) -> End(Y) to be surjective. Apply this to (3).

This splitting concerns the I-parts as left A-modules; it does not
assert that the original projective resolution or the canonical
sequence 0 -> IM -> M -> M/IM -> 0 splits.

## 2. Taking an isotypic part of the socle

Choose any simple S_j occurring in soc W. Let F(X) be the S_j-isotypic
part of soc X, and write F(W)=S_j^t, where t>0. The functor F is an
additive subfunctor of the identity and preserves split exact sequences.
Set

```text
J=F(I).
```

Every right multiplication on I is left A-linear, so it preserves F(I).
Consequently J is a two-sided ideal. It is nonzero, proper, semisimple
and isotypic on the left. On every projective Q,

```text
F(IQ)=JQ.                                                (4)
```

For Q=Ae_i this follows by applying F to the direct-sum projection
I -> Ie_i; finite sums and summands give the general case.

Apply F to the split sequence (3). The resulting sequence is exact,
and the image of JQ_0 in M is JM. Hence

```text
0 -> JQ_1 -> JQ_0 -> JM -> 0,
JM=F(IM) is isomorphic to S_j^(t s).                     (5)
```

It also follows that Q_1/JQ_1 -> Q_0/JQ_0 is injective. Thus
Tor_1^A(A/J,M)=0 and pd_B N<=1. Claim 59's ideal-quotient theorem
gives tau-rigidity of N over B.

For faithfulness, retain the construction in the first note: for some
q there is a sequence

```text
0 -> P -> M^q -> V -> 0,
P containing A as a summand,   ann V=I,   IP=IM^q.       (6)
```

Taking F of the last equality and using (4)--(5) gives JP=JM^q,
inside M^q. Thus (6) reduces to an injection

```text
P/JP -> N^q.
```

Its source contains B, so N is faithful over B. This completes (1).
The bound t<=dim W<=dim A and finiteness of the new tuple list follow
from the original finite list and the finitely many simple choices.

Since rad A annihilates J on the left, J contained in rad A implies
J^2=0. If instead J survives modulo rad A, it contains a vertex
idempotent e_l. Then P_l=Ae_l is a submodule of the S_j-isotypic
semisimple module J, so l=j and P_j=S_j. The trace of P_j on J is
all of J, proving J=Ae_jA. Every map P_j -> M lands in JM, so JM
is the image of every maximal embedding of copies of P_j. The generic
projective-cut theorem in Claim 162 therefore applies to this actual
quotient N over A.

## 3. A radical socle ideal gives a finite collection of rigid lifts

Suppose now J is contained in rad A, so J^2=0. Regard J as a right
B-module. In addition to (1),

```text
Tor_1^B(J,N)=0.                                         (7)
```

Indeed reduce the projective resolution of M modulo J, which is exact
by (1), and tensor it with J over B. Its differential identifies with
JQ_1 -> JQ_0, which is injective because it is a restriction of the
original injective differential. Also

```text
J tensor_B N is isomorphic to JM.                       (8)
```

This is the usual tensor sequence for A -> B using Tor_1^A(B,M)=0;
J^2=0 identifies J tensor_A M with J tensor_B N.

Every indecomposable summand H of N is tau-rigid over B, has pd_B H<=1,
and satisfies Tor_1^B(J,H)=0. Each such H has a unique tau-rigid lift
X_H over A with

```text
pd_A X_H<=1,   Tor_1^A(B,X_H)=0,
X_H/JX_H is isomorphic to H,
g_A(X_H)=g_B(H),                                        (9)
```

where the projective bases agree because J is radical. Moreover X_H
is indecomposable. There are only finitely many possible H and X_H.

To prove existence, take a minimal B-projective resolution of H and
lift its two projectives and its differential to A. Any lifted
differential is injective: an element of its kernel reduces to zero
modulo J, and its restriction to the J-parts is the injective map
obtained from Tor_1^B(J,H)=0. This restriction depends only on the
reduced differential, since J^2=0.

The B-presentation of H has an open orbit. Reduction from the full
A-presentation space onto the B-presentation space is surjective, so
the inverse image of that orbit is nonempty and open. By E-finiteness,
the A-presentation space has an open presilting orbit, as in Claim 35.
The two open subsets meet. Its cokernel gives X_H in (9).
Uniqueness is the g-vector uniqueness in Claim 162. If X_H decomposed,
its nonzero summands would all have nonzero reductions by Nakayama's
lemma, contradicting indecomposability of H.

If N is a direct sum of H with multiplicities m_H, this gives

```text
g_A(M)=sum_H m_H g_A(X_H),
dim M=sum_H m_H dim X_H.                                (10)
```

Equation (10) is not a decomposition of M. The X_H need not be
mutually tau-rigid. If their direct sum is tau-rigid, uniqueness of
the g-vector does give M isomorphic to direct-sum_H X_H^(m_H).
Establishing that compatibility in general is not part of the result.

## 4. Faithful associated bricks give an injective endomorphism map

There is a useful more precise form of the remaining extension issue.
Let M be indecomposable and let C be its associated left-finite brick,
so C=M/(rad End_A(M))M. Suppose C is faithful. For any tuple in (1),

```text
Hom_A(M,S_j)=0.                                         (11)
```

Indeed JC is nonzero by faithfulness, so C contains S_j. A nonsimple
brick cannot both contain S_j and have S_j as a quotient: composing
an epimorphism and a monomorphism would give a nonzero noninvertible
endomorphism. Here C cannot be simple because it is faithful and A
has at least two simple classes. Thus Hom_A(C,S_j)=0.

Put R=End_A(M). If Hom_A(M,S_j) were nonzero, its right R-socle would
be nonzero, since R is local and finite-dimensional. A map in that
socle kills (rad R)M and factors through C, a contradiction. This
proves (11).

Write JM=S_j^r and N=M/JM. Applying Hom_A(M,-) to the canonical
sequence, using (11) and rigidity of M, gives an exact sequence of
vector spaces

```text
0 -> End_A(M) -> End_B(N) -> Ext_A^1(M,S_j)^r -> 0.       (12)
```

The first map is an injective algebra homomorphism induced by
reduction. If J is radical, S_j is a B-module and the reduced
projective resolution identifies the Ext group with Ext_B^1(N,S_j).
Consequently in that case

```text
dim End_A(M)=dim End_B(N)-r dim Ext_B^1(N,S_j),
dim Ext_B^1(N,S_j)=-g(M)_j.                              (13)
```

The last equality follows from Hom_A(M,S_j)=0 and the projective
resolution of M. These equalities impose restrictions on the
multiplicities in N, but no uniform bound is obtained here.

## 5. Scope of the new reduction

The kernel in the canonical sequence can now be chosen semisimple
and isotypic, while the proper-quotient module stays faithful and
tau-rigid. In the radical case it also has a finite list of
indecomposable tau-rigid lifts. Nevertheless a decomposition of N
has not been lifted to a decomposition of M: the lifts may fail to
be compatible, and (12) need not be surjective on endomorphisms.
The endpoint multiplicities and the extensions are still unbounded.

These are statements about tau-rigid modules, including the covers
of faithful left-finite bricks. The brick quotient C itself is not
claimed to have a tau-rigid quotient C/JC over B.

## Canonical implications

Strengthen Claim 163 with the simple-socle ideal reduction (1), its
square-zero or simple-projective dichotomy, and the finite rigid lifts
in the radical case. Retain the original facet-annihilator theorem,
which describes the full ideal I rather than only its chosen socle
part. Update the active obstruction to compatibility of the lifted
summands and the extension problem in (12). This does not resolve the
finite-size uniqueness conjecture. No computation, data output, source
download, subagent audit or manuscript edit is used here.
