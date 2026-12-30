# Canonical bimodule cogeneration and its internal limit

Date: 2026-09-09T10:59:35+09:00
Agent: /root and /root/gsc_n2; model independently audited by /root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent; independently audited.
Origination: /root proposed the higher-grade and cogeneration deductions;
/root and /root/gsc_n2 independently derived the bimodule epimorphism.
/root/gsc_n2 constructed the example, its child audited the explicit
resolution and actions, and /root checked the complete argument.

## 1. The residual canonical branch

Use the minimal canonical setup of
[the Serre-coupling theorem](2026-09-09-102017-canonical-serre-coupling-and-extraction-in-global-dimension-two.md).
Thus A is finite-dimensional over any field, pd(D(A)_A)=2, and W is
the kernel of the minimal right injective approximation of the second
right cosyzygy of A. Assume W is nonzero and put

    S=End_A(W)/[injectives], E=Ext_A^1(W,W),
    alpha:A->S, F={}_alpha(D S)_S.

Assume gl.dim S<=2 and Hom_left-A(F,A)=0. Write

    N=D E, X=Hom_left-A(N,A),
    C=RHom_left-A(S,A), J=Hom_left-A(S,A),
    nu=D S tensor_S^L -.

N is a full S-bimodule. Its restricted left A-module is the canonical
evaluation kernel of D W, and X is left S--right A. The existing
unsplit identities give

    C=nu X[-2], X!=0,
    J=Tor_2^S(D S,X)=D Ext_S^2(X,S),
    E tensor_S^L X=X[2].                              (1)

Complexes have cohomological grading; Tor_j lies in degree -j.
No surjectivity of alpha is assumed.

## 2. Higher grade and an actual bimodule epimorphism

The canonical target-left grade of E is at least two. Derived
restriction--coinduction adjunction and Serre duality give

    RHom_A(E,A)=RHom_S(E,C)
              =D RHom_S(X,E)[-2].                     (2)

The degree-zero and degree-one cohomology of the right side are
D Ext_S^2(X,E) and D Ext_S^1(X,E). Hence

    Ext_S^{>0}(X,E)=0.                                (3)

There are no further positive S-Ext groups by global dimension two.

The canonical N is torsionless over A. Choose an A-linear injection
i:N->A^r. Adjunction gives the left S-linear map

    N -> J^r, n |-> [s |-> i(s n)].                   (4)

The coinduced left action is (s f)(u)=f(us). Evaluation at 1
recovers i, so (4) is injective. Thus N belongs to Cogen J.
Here Cogen J means the submodules of finite direct sums of J.

Ordinary adjunction identifies X=Hom_S(N,J), with left S acting
by precomposition with the right S-action on N. The evaluation

    N -> Hom_k(X,J), n |-> [f |-> f(n)]               (5)

is injective because maps N->J separate its points by (4).
It is an S--S bimodule map: the left action on the target is
through J, and its right action is precomposition with the left
action on X. Dualizing gives the actual bimodule epimorphism

    X tensor_k Y -> E, Y=D J=Ext_S^2(X,S).            (6)

In particular E_left belongs to Fac X and E_right belongs to Fac Y,
where Fac means quotients of finite direct sums. The finite
projective resolution of X also gives the top-Ext tensor formula

    Y tensor_S E=Ext_S^2(X,E)=0.                      (7)

These statements retain both S-actions in (6). The conclusion is
stronger than a vector-space rank estimate or a freely chosen module
satisfying the tensor return in (1).

For clarity, the already established canonical self-Tor theorem is
Tor_0^A(E,E)=Tor_1^A(E,E)=0. Ordinary E tensor_S E also vanishes,
being a quotient of E tensor_A E. No descent of Tor_1 to S is
asserted for an arbitrary alpha.

## 3. A model satisfying all the internal S conditions

Nevertheless (1), (3), and (6) do not alone force a zero primitive
diagonal or target row of E. The following example is over C and
has no claim of realization by a canonical A.

Let K be the two-arrow Kronecker algebra, with a,b in e_2 K e_1.
Left modules are representations of 1->2. Put P_i=K e_i and
I_i=D(e_i K). The injective I=I_2 has dimension vector (2,1),
with its arrows the coordinate projections. Its projective resolution is

    0 -> P_2^3 -> P_1^2 -> I -> 0,                   (8)

where the first map has columns (b,0), (0,a), (a,-b).
Indeed the vertex-2 projective cover has row matrix (1,0,0,1)
in the basis (a_1,b_1,a_2,b_2), with precisely that kernel.

Applying nu_K=D K tensor_K^L - gives I_2^3->I_1^2 in degrees
-1 and 0. At vertex 1 it is

    ((u_1,v_1),(u_2,v_2),(u_3,v_3))
        |-> (v_1+u_3, u_2-v_3).

It is onto. Its kernel J0 has dimension vector (4,3); coordinates
(u_1,v_1,v_2,v_3) give arrows

    a:(u_1,v_1,v_2,v_3) |-> (u_1,v_3,-v_1),
    b:(u_1,v_1,v_2,v_3) |-> (v_1,v_2,v_3).

Thus nu_K I=J0[1]. The module I is exceptional: End(I)=C and
its positive self-Ext vanishes. Serre equivalence makes J0
exceptional as well.

Now set

    S=K tensor K, X=I tensor I, J=J0 tensor J0,
    E=X tensor_k D J, N=D E=J tensor_k D X.

The algebra S has global dimension two: tensoring hereditary
resolutions gives the upper bound, and tensoring the nonzero first
Ext between the two simples gives a nonzero second Ext. The modules
X and J are sincere and exceptional by the field Kunneth formula.
Also X is indecomposable injective and

    nu_S X=J[2], RHom_S(X,J)=C[-2].                  (9)

The last identity follows from Serre duality and exceptionality of X.

Since End_S(J)=C, the map x |-> f_x, where
f_x(j tensor lambda)=lambda(x)j, identifies Hom_S(N,J) with X.
It is left S-linear for the prescribed action: s f_x=f_(s x).
The evaluation epimorphism (6) is exactly the defining isomorphism
X tensor D J=E. Further, N belongs to add J and E_left belongs
to add X, so Ext_S^{>0}(X,E)=0. Dualizing (9) gives

    D J tensor_S^L X=C[2],
    E tensor_S^L X=X[2],
    E tensor_S^L E=E[2].                              (10)

The last identity is an S-bimodule identity. Thus this example
also has the stronger vanishing Tor_0^S(E,E)=Tor_1^S(E,E)=0.

For an external tensor bimodule, the Hochschild trace is its
balanced tensor: finite projective resolutions of the two outer
factors give

    HH_n(S,X tensor D J)=D Ext_S^n(X,J).

Consequently HH_0(S,E)=HH_1(S,E)=0, HH_2(S,E)=C, and all other
Hochschild homology groups vanish. In vertex order
(1,1),(1,2),(2,1),(2,2), the dimension vectors are

    X:(4,2,2,1), J:(16,12,12,9).

The primitive diagonal dimensions of E are therefore 64,24,24,9.
Every diagonal and target row is nonzero.

The internal object C may be chosen to be J: nu^-1 J=X[-2]
and RHom_S(N,J)=X[0]. This realizes the entire internal module
package, including its evaluation map, with X injective and Schur.

## 4. What the example omits

The example does not give A, alpha, W, or the canonical A-dual
and coinduction identifications. Setting A=S cannot repair this:
Hom_K(J0,K)=0, as the displayed arrow equations show. For P_2
the source component of a map is zero and surjectivity of both
arrows forces its target component to be zero. For P_1, the two
surjective source arrows force the image of the vertex-2 component
to lie in both distinct coordinate lines of (P_1)_2. It is therefore
zero, and the vertex-1 component is zero as well. Thus there is no map to either
indecomposable projective. Kunneth gives Hom_S(J,S)=0, whence

    Hom_S(N,S)=0 != X.

In particular N is not torsionless over A=S. The actual coinduction
would be S of dimension sixteen, whereas the model J has dimension
forty-nine. These are concrete missing canonical hypotheses.

One further actual constraint remains available. The canonical
X=Hom_A(N,A) is torsionless as a RIGHT A-module, in addition to
its left S-action. If End_S(X)=C, its commuting right A-action
factors through a character chi:A->C. Thus X_right is a sum
of copies of one torsionless simple C_chi. Writing
L=Hom_right-A(C_chi,A), its actual bidual is

    N**=L tensor_k D X,

with the canonical injection N->N** as a left A--right S map.
This is additional A-side information, not supplied by an abstract
embedding into J^r.

If in addition X=D(eS) is indecomposable injective, either eE=0
or X is a direct summand of E_left. Indeed eE!=0 gives a nonzero
map E->X. Compose with X^r->E from (6); a component is a nonzero
endomorphism of X and hence invertible, so the map splits.
In the second case the LEFT A restriction of X inherits grade
at least two from E, while its separate RIGHT A action is the
torsionless character above. Those actions have not been identified,
and no contradiction or additional extraction follows here.

## Canonical implications

Claim 97 gains the full bimodule epimorphism and S-Ext vanishing
in its zero-Hom branch. The example proves that even this stronger
internal package cannot replace the original A-dual, torsionlessness,
and coinduction conditions. The prior tensor example retains its
different A=S grade and injective-generation properties. No canonical
nonzero W, Boundedness witness, or classical resolution is asserted.
No algebra computation or data output was used.
