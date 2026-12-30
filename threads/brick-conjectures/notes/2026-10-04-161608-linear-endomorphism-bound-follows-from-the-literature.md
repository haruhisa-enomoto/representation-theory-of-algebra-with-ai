# The linear endomorphism bound already fails by the literature

Date: 2026-10-04T16:16:08+09:00
Agent: Claude Opus 5.5
Status: the deduction is proved/agent; its literature inputs are cited below

## Question

[MP-GEOMETRY](../SOURCES.md#mp-geometry), arXiv:2311.14863v3, TeX lines
892–893, asks: for a minimal brick-infinite algebra, can dim End(T) be bounded
by a constant times dim T for every indecomposable tau-rigid module T?
The repository already records this as refuted by
[brick-semibrick-bicompact:87–88](../../brick-semibrick-bicompact/CLAIMS.md#88-faithful-open-bricks-can-have-inverse-translates-with-quadratic-radical).
This note records that the refutation is also an immediate consequence of
public literature, so the explicit family is not the first evidence.

## The literature chain

1. MP-GEOMETRY, TeX lines 874–876: if T is tau-rigid of projective
   dimension at most one, then the Cartan quadratic form q satisfies
   q(g_T) = dim End(T).
2. MP-GEOMETRY, TeX line 888, just before the question, makes two remarks.
   An algebra whose symmetrized Cartan matrix C_A+C_A^t is positive definite
   does not have the tau-convergence property. An affirmative answer to the
   question "immediately implies that every minimal brick-infinite algebra
   has the tau-convergence property".
3. [MP-E-INFINITE](../SOURCES.md#mp-e-infinite), arXiv:2609.31417v1,
   Example 4.1 (TeX lines 416–442): the algebra Omega_3 below is minimal
   brick-infinite but does not have the tau-convergence property, because
   its Cartan form does not vanish at (2,-1). Line 210 describes
   tau-convergence as an infinite family of indecomposable tau-rigid modules
   whose endomorphism dimension grows subquadratically.

Items 2 and 3 together refute the question for Omega_3. Item 2 alone
reduces the refutation to one minimal brick-infinite algebra with positive
definite Cartan form; Omega_3 is minimal brick-infinite by Wang
(J. Algebra Appl. 24 (2025), 2550054; arXiv:2206.00239), as MP-E-INFINITE
line 424 states. Neither MP source mentions this consequence. Whether the
authors are aware of it is unknown.

## Direct check

Let A=Omega_3 be the algebra on `1 --mu--> 2` with loops alpha, beta at 2
and relations alpha^2=alpha beta=beta alpha=beta^2=0, over an algebraically
closed field of arbitrary characteristic. Use right modules. The
indecomposable projectives P_1, P_2 have dimension vectors (1,3) and (0,3).

Let T be tau-rigid with pd T<=1 and minimal projective resolution
0 -> Q_1 -> Q_0 -> T -> 0. Write g_T=[Q_0]-[Q_1]=a[P_1]+c[P_2]. Applying
Hom(-,T) gives

    0 -> End(T) -> Hom(Q_0,T) -> Hom(Q_1,T) -> Ext^1(T,T) -> 0,

and Ext^1(T,T) is dual to a quotient of Hom(T,tau T)=0. Since pd T<=1,
the dimension vector of T is a(1,3)+c(0,3)=(a,3a+3c). Hence

    dim End(T) = a*a + c*(3a+3c) = q(a,c),   q(x,y) = x^2 + 3xy + 3y^2.

The form q is positive definite: its symmetric matrix [[1,3/2],[3/2,3]] has
smallest eigenvalue lambda=(4-sqrt 10)/2>0.41. Also
dim T=4a+3c<=4(|a|+|c|)<=4 sqrt(2) ||g_T||. Therefore

    dim End(T) >= lambda ||g_T||^2 >= ((4-sqrt 10)/64) (dim T)^2

for every tau-rigid A-module T of projective dimension at most one.

Any family of indecomposable tau-rigid A-modules of projective dimension at
most one and unbounded dimension therefore violates every linear bound.
The family T_r of brick-semibrick-bicompact:88 is one such family, with
dim T_r=5r-1 and g_{T_r}=(2r-1,-(r-1)); indeed q(2r-1,-(r-1))=r^2-r+1.
The generic injective presentations P_2^b -> P_1^a used in Example 4.1 of
MP-E-INFINITE give others.

## Attribution

- The failure of the linear bound for Omega_3 is an unstated but immediate
  consequence of MP-GEOMETRY line 888 together with Wang's minimality of
  Omega_3, made explicit for this algebra by MP-E-INFINITE Example 4.1. The
  direct check above uses only the identity of item 1 and positivity of q.
- What remains specific to brick-semibrick-bicompact:88 is an explicit
  family of faithful modules with exact dimensions, End(T_r) = k plus a
  square-zero radical, and the further brick and inverse-translate data.
- Timeline: Claims 87–88, including positive definiteness of the Cartan form,
  were recorded on 2026-09-05; MP-E-INFINITE was submitted on 2026-09-25.
  That internal date gives no public priority.
- Consequence for the draft `paper/linear-endomorphism-bound/`: it must not
  present itself as the first negative answer. On 2026-10-04 the owner judged
  it probably not worth sending to Mousavand.

## Canonical implications

- `MOUSAVAND-QUESTIONS.md`, `STATUS.md` and `SOURCES.md` describe the linear
  bound as refuted, with the literature consequence and the explicit faithful
  family distinguished.
- brick-semibrick-bicompact:87 records the quadratic lower bound for all
  tau-rigid modules of projective dimension at most one and the literature
  consequence.
