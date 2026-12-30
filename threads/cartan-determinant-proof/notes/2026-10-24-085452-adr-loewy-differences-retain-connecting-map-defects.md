# ADR homological interpolation after successive Loewy differences

Date: 2026-10-24T08:54:52+09:00
Agent: /root/graded_realization (construction); /root (integration)
Status: proved/agent, using the previously certified GF(2) homology matrices
for the numerical example. No independent audit or owner check was performed.
Positivity of the full determinant remains open.

## 1. Scope and conventions

Let R be split basic of finite global dimension d. Let G be its basic ADR
generator and B=End_R(G)^op, using first-map-then-second categorical
composition. The original projective summands define e, with eBe=R^op.
Write Q=B/^L BeB and index the surviving objects by the proper radical
quotients of the indecomposable projectives. All source modules below are
right R-modules. This is the convention of Claim 107.

For surviving objects X,Y let

    W(X,Y)=dim Hom_R(X,Y),
    F(X,Y)=dim {maps X->Y factoring through projectives},
    nu X=D_k Hom_R(X,R),
    e_t(Y,N)=sum_(r=0)^d (-t)^r dim Ext_R^r(Y,N).

The actual finite homology formula of Claim 107 gives

    E_Q(t)(X,Y)=W(X,Y)-(1-t)F(X,Y)-t e_t(Y,nu X).          (1)

The task is to orient det E_Q(t) on 0<t<=1. Its value at t=1 is the
source Cartan sign. No positivity statement is established here.

## 2. The exact connecting-rank identity

For a source short exact sequence 0->K->Y->Z->0 and a source module N,
put

    c_r(N)=rank[Ext^r(K,N)->Ext^(r+1)(Z,N)],
    c_t(N)=sum_(r=0)^(d-1) (-t)^r c_r(N).

Then

    e_t(Y,N)-e_t(Z,N)=e_t(K,N)-(1-t)c_t(N).              (2)

Indeed the long exact Ext sequence gives, with c_(-1)=0,

    dim Ext^r(Y,N)
      =dim Ext^r(Z,N)+dim Ext^r(K,N)-c_(r-1)-c_r.

Multiply by (-t)^r and sum. There are no infinite tails, and c_d=0.
For a short exact sequence 0->C->N->N'->0, the analogous ranks

    eta_r(Y)=rank[Ext^r(Y,N')->Ext^(r+1)(Y,C)]

give

    e_t(Y,N)-e_t(Y,N')=e_t(Y,C)-(1-t)eta_t(Y).           (3)

These ranks can be recovered from finite source Ext dimensions without
constructing a long exact sequence as an extra engine object. For example,

    c_r=dim Ext^r(Z,N)+dim Ext^r(K,N)
          -dim Ext^r(Y,N)-c_(r-1).                     (4)

This computes the rank of the actual connecting map by exactness; it does
not posit an unrelated matrix with the same dimensions. Source-faithful
QPA Ext operations therefore suffice to evaluate every term below.

## 3. A finite block determinant retaining the defects

Write X_(i,l)=P_i/rad^l P_i, for 1<=l<LoewyLength(P_i), and set X_(i,0)=0.
For an index alpha=(i,l), abbreviate

    X_alpha^-=X_(i,l-1),
    K_alpha=rad^(l-1)P_i/rad^l P_i.

Thus 0->K_alpha->X_alpha->X_alpha^- ->0 is an actual source sequence.
Each K_alpha is semisimple. Order the objects within each projective chain
by increasing l. The integral change of basis

    X_alpha |-> X_alpha-X_alpha^-

has determinant one. Denote its matrix by T and put E'=T E_Q T^tr.
This is a polynomial matrix basis change; for t other than 1 it is not an
assertion that weighted Hom dimensions are additive on triangles.

The ordinary Nakayama functor is right exact. Consequently, for

    N_alpha=nu X_alpha,
    N_alpha^-=nu X_alpha^-,
    C_alpha=ker(N_alpha->N_alpha^-),

there is an exact sequence 0->C_alpha->N_alpha->N_alpha^- ->0.
In general C_alpha is only a quotient of nu K_alpha. Its further kernel
is another source connecting-map defect and cannot be discarded.

Define the following finite matrices, with rows alpha and columns beta.
All connecting maps mentioned are those of the displayed source sequences.

    a_alpha(Y)
      =rank[Hom(K_alpha,Y)->Ext^1(X_alpha^-,Y)],

    b_beta(K_alpha)
      =rank[Hom(K_alpha,X_beta^-)->Ext^1(K_alpha,K_beta)],

    A_(alpha,beta)
      =b_beta(K_alpha)+a_alpha(X_beta)-a_alpha(X_beta^-),

    U_(alpha,beta)(t)=e_t(K_beta,C_alpha).

Let c_beta(C_alpha;t) be (2)'s connecting-rank polynomial for
0->K_beta->X_beta->X_beta^- ->0. Let eta_alpha(Y;t) be (3)'s polynomial
for 0->C_alpha->N_alpha->N_alpha^- ->0. Set

    R_(alpha,beta)(t)
      =c_beta(C_alpha;t)
         +eta_alpha(X_beta;t)-eta_alpha(X_beta^-;t).

Finally, let Delta F=T F T^tr. Equivalently its entries are the four
successive differences of the original projective-factorization ranks.
Then the exact identity is

    E'(t)=L L^tr-A-(1-t)Delta F-t U(t)+t(1-t)R(t),        (5)

where L_(alpha,i)=[K_alpha:S_i]. In particular L L^tr has entries
Hom(K_alpha,K_beta), since the source is split basic.

For completeness, applying Hom(-,Y) to the alpha sequence and then
Hom(K_alpha,-) to the beta sequence gives

    Delta W_(alpha,beta)
      =Hom(K_alpha,K_beta)-A_(alpha,beta).

Applying (3) in the alpha variable and then (2) in the beta variable gives

    Delta[e_t(X_beta,nu X_alpha)]
      =U_(alpha,beta)(t)-(1-t)R_(alpha,beta)(t).

Substitution into (1) proves (5).

Thus if s is the number of surviving ADR objects and n is the number of
source simples, define

    M(t)=-A-(1-t)Delta F-t U(t)+t(1-t)R(t).

An actual finite source block determinant is

    det E_Q(t) = det [ M(t)    L  ].                     (6)
                    [ -L^tr  I_n ]

This follows by taking the Schur complement of I_n; no invertibility
assumption on M(t), H_0(Q), or any connecting-rank matrix is required.
Every entry is obtained from finite source modules, projective-factorization
spaces, and source Ext groups through degree d. There is no dg-product or
derived-tensor-nilpotence conclusion.

Formula (6) isolates the semisimple layer matrix but does not orient the
remaining block. Differences of actual ranks occur in A, Delta F and R;
they have no automatic sign. At t=1 the (1-t) terms disappear but A remains:

    E'(1)=L L^tr-A-U(1).

Removing A would be exactly an unjustified source Loewy exactness step.
The original sign problem has not become a positive Gram determinant.

## 4. An actual negative entry in this basis

Use the already certified GF(2) Happel source of Claim 107,

    R=k(a,b:0->1, v:1->0)/(av,vb).

Among its surviving ADR objects are X3=P0/rad^2 P0 and X5=S0. Their
difference is one of the successive Loewy differences in Section 3.
The three certified homology matrices give the following diagonal entries
after taking this difference in both arguments:

    Delta h0=1,       Delta h1=1,       Delta h2=-1.

Hence this diagonal entry of E'(t) is exactly

    1-t-t^2.                                            (7)

It is negative for (sqrt(5)-1)/2<t<=1, whereas the full determinant of
E_Q(t), and hence of E'(t), is identically 1. At t=1 this recovers the
actual Loewy-cone Euler self-pairing -1. For t other than 1, (7) is only
the stated formal basis entry, not a claim about the weighted Hom series
of the cone itself.

Thus the natural Loewy-difference matrix does not have positive diagonal
entries or positive principal minors throughout the interval. A proof by
positive diagonal factors, a positive Gram matrix, or an M-matrix in this
basis cannot simply omit the connecting corrections. Off-diagonal
cancellation is already essential in this smallest certified example.
This does not refute positivity of the full determinant.

## 5. Remaining sign problem

The finite block determinant (6) is a source-derived formula retaining
all required connecting-rank and evaluation-rank defects. Formula (7)
shows why treating its Loewy differences as positive factors is invalid.
Universal positivity of det E_Q(t) on (0,1] remains unresolved. A useful
next theorem would have to control cancellation among A, Delta F, U and
R, rather than impose individual positivity on the natural Loewy blocks.

The GF(2) matrices used in Section 4 are preserved in the existing
[ADR-derived homology manifest](../../../results/cartan-determinant-proof/adr-derived-homology.md)
and local certificate `data/cartan-determinant-proof/adr-derived-homology.json`.
The [earlier note](2026-10-24-083442-finite-adr-derived-homology-and-the-loewy-cone-obstruction.md)
contains the finite source formula used in (1). No new computational scope
is claimed.

## Canonical implications

This refines Claim 107's finite source formula by retaining the connecting
ranks in both Loewy variables. The explicit diagonal polynomial 1-t-t^2
rules out entrywise positive Loewy factors in this basis. Positivity of the
full determinant remains open and requires cancellation between entries.
