# The full ordinary F approximation and its remaining G-coupling

Date: 2026-10-10T06:01:19+09:00
Agent: /root (recording; constructing provenance retained below)
Constructing agent: /root/cotilting_construction
Evidence: proved/agent; not independently audited or owner-checked.
This develops section3 of [simultaneous E/F construction](2026-10-10-055648-simultaneous-ordinary-e-f-preimage-completion.md).

## 1. Five summands suffice for the full approximation

Write H_EF=F4 direct_sum L, where L is the sum of the universal
F-completions X^F of the241 summands X of H0. For i=1,...,4 let w_i
be the Boolean(j,u)-word with a single u in position i and j in the
other positions. Put

    W_i=P1 tensor w_i,
    X_i=YE_(1,w_i),
    T_i=X_i^F.

The dimensions are144,3744,4464 respectively: X_i is an extension of
W_i by three E3 copies, and T_i is an extension of X_i by15 F4 copies.
Let pi_i be the actual composite T_i->X_i->W_i->F4. Then a minimal
right add(L)-approximation is

    p: L0=D0(P1) direct_sum T_1 direct_sum ... direct_sum T_4 -> F4, (1)

whose first component is the ordinary projective-cover map and whose
other components are pi_i.

Here is the factorization proof. For every F-completed X^F, all maps
X^F->F4 factor through its quotient X: the connecting isomorphism for
the universal extension makes their restriction to its F4-kernel zero.
For X=E3 the resulting three maps factor through D0(P1). The same is
true for all P65 summands, by the auxiliary first-p evaluation and the
lifting of coefficient maps through P1->F.

For X=YE_(l,w), the space of maps to F4 has dimension1+3E_l. The3E_l
maps detected on its E3-kernel factor through D0(P1); restriction from
Hom(E3,D0(P1)) to Hom(E3,F4) is an isomorphism. The remaining map is
YE_(l,w)->W_(l,w)->F4.

Coefficient maps from P_l to F lift through P1. For the auxiliary words,
Hom(w_S,w_T) is one-dimensional exactly when T is contained in S,
where S,T are the nonempty sets of u positions. Thus every map to j^4
factors through one of the singleton-u words w_i. The corresponding
maps between W objects lift to their YE universal extensions, and then
to the F completions. For the latter lifting, functoriality of Ext1
supplies the map between the universal F4-kernels; the equality of
pushout and pullback extension classes gives a map of short exact
sequences. This proves that every map from L to F4 factors through(1).

The disk component is necessary because the other four maps vanish at
the vertex(A-vertex1,auxiliary(1,1,1,1)), where F4 is nonzero. Modulo disk
factorizations each singleton-u component is necessary: there are no
maps between distinct singleton-u words, and it cannot factor through
a word with additional u positions. Each T_i is indecomposable with
local end ring, its quotient by the F4-trace being the exceptional X_i.
These observations also show right minimality of(1).

## 2. The actual kernel is ordinary and selforthogonality is preserved

The first component of p is an epimorphism, so

    0 -> N -> L0 -> F4 -> 0                                (2)

is an exact sequence of ordinary modules. Equivalently N is the
pullback of D0(P1)->F4 along the sum of the four pi_i, with the usual
minus sign on one component. This is an explicit finite matrix recipe.
It also gives

    0 -> F3 -> N -> direct_sum_i T_i -> 0,
    dim N=432+4*4464-48=18240.                            (3)

The full approximation, not the single disk component, is used in(2).
Since H_EF is selforthogonal, Ext1(F4,L)=0 makes N->L0 a left
add(L)-approximation. The usual long exact sequences now prove that
N direct_sum L is selforthogonal and generates the same admissible
E/F preimage. Its end algebra has finite global dimension. The sequence
is add(L)-split; the associated ordinary end algebras are derived
equivalent. None of these claims drops the four extra components of p.

## 3. Exact G-couplings of the new kernel

The old source calculations give

    dim Hom(T_i,G4)=10,
    dim Ext1(T_i,G4)=93,
    dim Ext2(T_i,G4)=105,

and no higher groups. The disk contributes Hom dimension1 and no
positive Ext. Thus the three dimensions for L0 are41,372,420.

The map induced by p,

    Ext2(F4,G4)=k^7 -> Ext2(L0,G4),                        (4)

is zero. Indeed every T_i component factors through its pre-completed
X_i, for which Ext2(X_i,G4)=0, and the disk target has no positive Ext.
The reverse derived Hom RHom(G4,L0) and RHom(G4,F4) vanish.

Apply Hom(-,G4) to(2). Since Hom(F4,G4)=Ext1(F4,G4)=0 and(4) is zero,

    dim Hom(N,G4)=41,
    dim Ext1(N,G4)=372+7=379,
    dim Ext2(N,G4)=420,

with all higher groups zero. The reverse RHom(G4,N) vanishes.

Thus this full coupled ordinary mutation does move the original seven
classes out of degree2 on the exchanged F4 summand, but its approximation
terms transmit420 degree-two classes to N. Every other F-completed
summand retains its own7d_X classes. A universal degree-one extension
against G4 cannot remove these surviving degree-two groups. This is an
exact obstruction to following(2) by that proposed final extension; it
is not a proof that the full B0 preimage has no ordinary tilting generator.

## Canonical implications

The full ordinary approximation and its kernel are now explicit; the
single disk map alone is insufficient. The coupled kernel preserves
the selforthogonal E/F preimage but leaves420 degree-two G classes.
Completing the whole original block requires another construction.
