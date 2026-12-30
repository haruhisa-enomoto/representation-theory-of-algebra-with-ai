Date: 2026-09-10T22:49:27+09:00
Agent: /root/last_layer_audit; formula proposed by /root/fresh_nakayama_route, independently derived and written here, full proof checked by /root
Type: independent proof audit and derivation
Status: proved/agent

# The last annihilator layer controls the first quotient self-extension

## 1. Statement and conventions

Let k be any field, let A be a finite-dimensional k-algebra, and let T be a
finite right A-module which is self-orthogonal and tau-tilting. Put

```text
I = Ann_A(T) != 0,      B = A/I,
L = I^r != 0,          I^(r+1) = 0,       C = A/L.
```

Thus IL=LI=0, so L is a B--B-bimodule. Assume the right-module Strong
Nakayama condition for B: a finite right B-module X with
Ext_B^j(X,B)=0 for every j>=0 is zero. This assumption is used only to
ensure that the number

```text
g = min { j>=0 : Ext_B^j(L,T) != 0 }
```

is finite. In fact g>=1. Define H=Ext_B^g(L,T) as a right B-module using
the left B-action on L: for b in B, the action on an Ext class is pullback
along left multiplication l_b:L->L. On Hom representatives this reads
(f b)(x)=f(bx).

Then T is tau-tilting over C, and

```text
Ext_C^i(T,T) = 0                          (1 <= i <= g+1),
Ext_C^(g+2)(T,T) ~= Hom_B(T,H),
Ext_B^1(T,H) embeds in Ext_C^(g+3)(T,T).
```

Consequently the first positive self-Ext of T over C occurs in precisely
degree g+2 if Hom_B(T,H) is nonzero, and in precisely degree g+3 otherwise.
In particular, deleting the last annihilator layer cannot preserve
self-orthogonality under SNC_B. No higher-nilpotent counterexample has
been ruled out: this statement describes the loss of self-orthogonality
on passing from A to C.

More generally, the statement holds without SNC_B whenever the displayed
g is finite. If g is infinite, T remains self-orthogonal over C.

## 2. The inherited orthogonality and the finite grade

The right-module counterparts of self-orthogonal-tau-tilting claims 1 and
6 give the following facts:

```text
T is a classical 1-tilting B-module,
T tensor_A I = 0,
RHom_A(B,T) ~= T,
RHom_A(I,T) = 0,
Hom_A(I^m,T) = 0                          (m>=1).
```

Here I is nilpotent, hence contained in rad(A). For clarity, the two
derived equalities follow directly from a tilting coresolution

```text
0 -> B -> T_0 -> T_1 -> 0,                T_i in add(T),
```

and self-orthogonality over A. The first gives Ext_A^{>0}(B,T)=0, and
Hom_A(B,T)=T with its natural right B-action. Applying Hom_A(-,T) to
0->I->A->B->0 then gives complete vanishing for I, including Hom: the
map Hom_A(B,T)->Hom_A(A,T) is an isomorphism because TI=0.

The Hom vanishing for powers does not need any positive-Ext closure.
If f:I^(m+1)->T and a is in I, then x->ax defines a right A-linear map
I^m->I^(m+1), and its composite with f is zero by induction. These
images span I^(m+1), so f=0. In particular Hom_A(L,T)=0.

For every right B-module X, restriction along A->B and derived coinduction
give natural isomorphisms

```text
RHom_A(X,T) ~= RHom_B(X,RHom_A(B,T)) ~= RHom_B(X,T).       (1)
```

When X=L, the naturality preserves the right B-action induced by its
left B-action. Hence Hom_B(L,T)=0, and g>=1 whenever g is finite.

If every Ext_B^j(L,T) vanished, applying RHom_B(L,-) to the tilting
coresolution of B would give RHom_B(L,B)=0. Under SNC_B this forces L=0,
contrary to its choice. Thus g is finite under the stated hypothesis.
This also shows that the square-zero case I=L cannot occur under SNC_B:
there RHom_A(I,T)=0 and (1) would already contradict SNC_B.

## 3. Quotient tau-tilting and degree-one comparison

Take a minimal A-projective presentation P_1->P_0->T->0.
Tau-rigidity says Hom_A(P_0,T)->Hom_A(P_1,T) is onto. Tensoring the
presentation with C gives a C-projective presentation of T, and
adjunction identifies its Hom-to-T map with that same onto map.
The projective-presentation criterion for tau-rigidity therefore shows
that T is tau-rigid over C. This criterion applies to a projective
presentation without an extra minimality assumption: deleting split
redundancies preserves surjectivity for the minimal presentation.
The nilpotent quotient A->C preserves the number of simple modules;
the indecomposable direct-summand decomposition of T is unchanged by
inflation. Thus T is tau-tilting over C.

Let J=I/L, the kernel of C->B. Right exactness applied to the
surjection I->J, together with T tensor_A I=0, gives

```text
T tensor_C J = T tensor_A J = 0.
```

The long Tor sequence for 0->J->C->B->0, using TJ=0, now gives

```text
Tor_1^C(T,B) = T tensor_C J = 0.                            (2)
```

For every finite right B-module Y, the low-degree change-of-rings
sequence obtained from (2) gives

```text
Ext_B^1(T,Y) ~= Ext_C^1(T,Y).                               (3)
```

There is also a direct extension proof of (3). An extension
0->Y->E->T->0 over C has EJ contained in Y and YJ=0. The multiplication
map E tensor_C J->Y factors through T tensor_C J, which is zero.
Therefore EJ=0, so this extension is already a B-module extension.
Equivalences of extensions agree because B-module and C-module maps
between modules annihilated by J are identical.

## 4. Actual coinduction and the first cohomology

Take a bounded-below A-injective resolution E^bullet of T, beginning in
degree zero. The complex

```text
R = Hom_A(C,E^bullet)
```

is a complex of injective right C-modules: coinduction is right adjoint
to the exact restriction functor. Its right C-action is
(f c)(x)=f(cx). There is a canonical right C-linear map

```text
u:T -> R,
u(t)(c) = epsilon(t c),
```

where epsilon:T->E^0 is the resolution inclusion. The expression tc is
well-defined because TL=0. In degree zero u induces the identification
T=Hom_A(C,T).

Put Q=Cone(u) in D^+(mod-C). The exact sequence 0->L->A->C->0 gives

```text
Ext_A^1(C,T) = Hom_A(L,T) = 0,
Ext_A^q(C,T) ~= Ext_A^(q-1)(L,T)             (q>=2).
```

These identities respect the right C-action induced by left
multiplication on the source. Using (1) yields

```text
H^q(Q)=0                                  (q<=1),
H^q(Q) ~= Ext_B^(q-1)(L,T)                  (q>=2).         (4)
```

All these cohomology modules are annihilated by J: the left action of I
on L is zero. Thus H^q(Q) is naturally a B-module. If g is finite,
put h=g+1; equation (4) says

```text
H^q(Q)=0 (q<h),             H^h(Q)=H != 0.                 (5)
```

Derived restriction-coinduction adjunction for A->C gives

```text
RHom_C(T,R) ~= RHom_A(T,T) ~= End_A(T)[0].                  (6)
```

Apply RHom_C(T,-) to T->R->Q->T[1]. The map on degree-zero
endomorphisms in (6) is the ordinary identification
End_C(T)=End_A(T). Since (5) puts Q in degrees at least two,
the long cohomology sequence gives

```text
Ext_C^1(T,T)=0,
Ext_C^(n+1)(T,T) ~= H^n RHom_C(T,Q)          (n>=1).       (7)
```

If g is infinite, (4) makes Q acyclic and (6) immediately shows that T
is self-orthogonal over C.

## 5. The lowest two hyper-Ext edges

For finite g, use the bounded-below hyper-Ext spectral sequence

```text
E_2^(p,q)=Ext_C^p(T,H^q(Q))
         => H^(p+q) RHom_C(T,Q),
d_r:(p,q) -> (p+r,q-r+1).
```

Here p>=0 and q>=h. There are only finitely many terms on each total
degree, so the low-degree convergence and its filtration have no
unbounded-totalization ambiguity. The sole term of total degree h is
E_2^(0,h)=Hom_C(T,H). No incoming differential exists, and every outgoing
differential lands below row h. Hence

```text
H^h RHom_C(T,Q) ~= Hom_C(T,H) = Hom_B(T,H).                 (8)
```

The term E_2^(1,h)=Ext_C^1(T,H) also survives: an incoming differential
would start in a negative column, while an outgoing differential would
land below row h. In total degree h+1 it occupies the highest possibly
nonzero filtration piece (all terms with p>=2 have q<h). Consequently
there is a natural injection

```text
Ext_C^1(T,H) -> H^(h+1) RHom_C(T,Q).                       (9)
```

This is an injection into the abutment, not merely the existence of a
nonzero associated-graded subquotient. Combining (3), (7), (8), and (9)
proves the displayed vanishing, isomorphism, and injection in the
statement.

It remains to check that one of the two detecting groups is nonzero.
Suppose Hom_B(T,H)=Ext_B^1(T,H)=0. Apply Hom_B(-,H) to
0->B->T_0->T_1->0, with T_i in add(T). The relevant exact segment gives
Hom_B(B,H)=0; hence H=0, a contradiction. Thus when Hom_B(T,H)=0,
Ext_B^1(T,H) is nonzero. This proves that the first positive self-Ext
degree is exactly one of g+2 and g+3, according to the asserted test.

## Audit outcome and scope

The proposed formula is valid with the indicated right B-action on H.
The essential facts are mixed coinduction comparison for B-module
sources, the two lowest hyper-Ext edges, and the classical tilting
coresolution detecting nonzero H. No closure of the Ext-perpendicular
class under ideal powers is used. The last power has Hom vanishing,
whereas its positive Ext supplies exactly the obstruction to descending
self-orthogonality. This is a conditional obstruction/reduction and
does not resolve S-tau or Strong Nakayama.

The source record uses left modules. All inputs above were transported
through the opposite algebra explicitly; all displayed modules and
Ext/Tor conventions in this note use right modules throughout.

Inputs checked: self-orthogonal-tau-tilting CLAIMS.md, claims 1, 2, 4,
5, 6, and their July 21 evidence notes. Claims 2 and 4 are background
checks; the argument here only needs the inputs restated and proved in
sections 2 and 3.

## Canonical implications

This gives the precise first failure of self-orthogonality under deletion
of the last annihilator layer. It complements the square-zero transport
of HI139 and does not supply the missing passage from a general
self-orthogonal tau-tilting counterexample to a square-zero one. Under
Strong Nakayama for the quotient, that deletion necessarily introduces
self-Ext in one of the two stated degrees. Both conjectures remain open.

Root independently checked the complete five-section text, including the
last-power Hom induction, actual right actions, quotient tau-rigidity,
Tor_1 vanishing, and the two lowest hyper-Ext filtration pieces. The
finite-grade statement uses no Strong Nakayama assumption; that
assumption is only sufficient for finite grade. No numerical evidence
is used.
