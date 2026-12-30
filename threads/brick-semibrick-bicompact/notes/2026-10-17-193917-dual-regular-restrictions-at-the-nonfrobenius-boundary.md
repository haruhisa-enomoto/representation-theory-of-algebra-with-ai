# Dual-regular restrictions at the non-Frobenius boundary

Date: 2026-10-17T19:39:17+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

## Scope

Put R=k[x,z]/(x^3,xz,z^2), a commutative local algebra of dimension four.
The elementary module statements below hold over every field. Their use in
the active E-finite campaign retains its algebraically closed field hypothesis.

Write D=Hom_k(-,k), S for the simple R-module, and C2 for the length-two
module with z=0 and one x-Jordan block. Then

    Fac(DR)=add(DR,C2,S),       Sub(R)=add(R,C2,S).          (1)

Here Fac means quotients of finite direct sums, and add means finite direct
sums and direct summands. This is an exhaustive restriction statement, not
an enumeration of bounded examples.

The [four-dimensional corner reduction](2026-10-17-193342-four-dimensional-frobenius-corners-and-incomparable-inputs.md)
leaves old R as above, source dimension five or six, and input dimension
eight or nine. In the dimension-17 row (source dimension five), the faithful
old restriction W=C/R is necessarily DR. Hence every stable lower-branch
old restriction belongs to the finite alphabet (1).

## 1. The four-dimensional faithful restriction

Let W have dimension four, two top generators, and faithful R-action.
Write X,Z for its x,z operators. Since X^2!=0 and X^3=0, X has Jordan
type (3,1). Choose v0,v1,v2,w with

    Xv0=v1,       Xv1=v2,       Xv2=Xw=0.

The relations XZ=ZX=0 give

    Zv0=a*v2+b*w,       Zw=c*v2+d*w,       Zv1=Zv2=0.

The equation Z^2=0 forces d=0 and bc=0. If b!=0, v0 generates all of W,
contradicting the two-generator hypothesis. Thus b=0. Faithfulness forces
c!=0; otherwise Z would be a scalar multiple of X^2. Replacing v0 by
v0-(a/c)w and rescaling w gives

    Zv0=0,       Zw=v2.                                  (2)

This is precisely DR: take v0,v1,v2,w dual to x^2,x,1,z respectively.
No splitting of the extension R->C->DR is inferred. An injective quotient
does not make that sequence split.

## 2. All quotients of sums of DR

Let N be a quotient of (DR)^m. The images of the standard generators in
(2) give vectors vi,wi generating N with

    Zvi=0,       Xwi=0,       X^2vi=Zwi.

Consequently

    ZN=X^2N,       Z(ker X)=X^2N.                         (3)

Choose X-Jordan chains of lengths three and two with their top vectors in
the span of the vi. This is possible because that span generates XN under
X, while every wi lies in ker X. In particular all chosen chain tops are
killed by Z.

For each length-three chain, (3) supplies a vector in ker X whose Z-image
is its bottom vector. These chosen vectors are independent modulo XN,
since Z kills XN. Each chain together with its chosen extra vector is a
copy of DR. The length-two chains are copies of C2. Finally choose the
remaining complement in ker X to be killed by Z, subtracting combinations
of the chosen extra vectors using (3). It is a sum of copies of S.

This proves N belongs to add(DR,C2,S). Conversely C2 and S are quotients
of DR, so every module in that additive category lies in Fac(DR).
Ordinary duality gives the second equality in (1), since C2 and S are
self-dual.

## Canonical implications and remaining work

In the dimension-17 non-Frobenius row, W=C/R has dimension four, is faithful,
and has two top generators by the preceding conductor reduction. Section 1
therefore identifies W=DR. A lower-branch object is a quotient of a sum of
H=(B,W), so its old component is a quotient of a sum of W. Formula (1)
provides its complete finite restriction list.

This supplies only one side of Claim 142's multiplicity-form method.
The source B has dimension five and need not be representation-finite;
its relevant restriction list or an alternative source constraint still
needs proof. The dimension-19 row has a five-dimensional faithful old
restriction and is not classified by Section 1. Neither row is declared
finite, E-infinite, or a counterexample.

The argument uses no computation and creates no data output. It is a
constructing-agent proof, not an independent audit.
