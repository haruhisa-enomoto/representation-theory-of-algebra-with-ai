# Dense extension over the symmetric sixteen-dimensional corner

Date: 2026-10-09T22:16:10+09:00
Agent: /root/cotilting_construction; /root (durable record)
Status: rank inequalities are proved/agent; the displayed finite module and
Cartan calculations are verified-computationally over F5. No independent audit
or owner check has occurred. The regular injective dimensions of the resulting
167-dimensional algebra are currently open.

## Source and conventions

Use the symmetric F5-algebra S with one vertex and loops a,b,c,d, with
relations

    a²=b²=c²=d²=0,
    ab=ba, ac=-ca, bc=-cb, ad=-da, bd=-db, cd=dc.

This is the explicitly constructed trivial extension of the eight-dimensional
corner in [the corner construction](2026-10-09-215631-symmetric-corner16-f5-subsets.md). All modules below are right S-modules. The
nine-dimensional indecomposables U and V are entries3 and4 of the ordered
module list in `corner16_F5_modules.json`. They are actual matrix modules over
F5; no selforthogonality assertion from the original rational source is used.

The exact QPA values are

    dim End(U)=dim End(V)=19,
    dim Hom(U,V)=19, dim Hom(V,U)=22,
    dim Ext¹(U,U)=38, dim Ext¹(U,V)=38,
    dim Ext¹(V,U)=49, dim Ext¹(V,V)=38.

Throughout, Cartan matrices have target modules as rows and source modules as
columns. QPA's endomorphism-algebra multiplication uses the opposite of usual
composition. The explicit algebra R produced by QPA is therefore the opposite
of the usual End_S(G); both R and its opposite are tested below.

## Constraints for the full 38-dimensional extension space

Let ξ be any nonzero element of Ext¹(U,V), represented by

    0 → V --ι--> E --π--> U → 0.

Put

    r = rank(End(U) → Ext¹(U,V), a ↦ ξa),
    s = rank(Hom(V,U) → Ext¹(U,U), h ↦ hξ).

The two long Hom sequences give

    x := dim Hom(U,E) = 38-r,
    y := dim Hom(E,U) = 41-s.

Here 1≤r≤19 and 0≤s≤22, hence 19≤x≤37 and 19≤y≤41.
The inequality r≥1 follows because the identity acts on the nonzero class ξ.

There is a useful additional restriction on z:=dim End(E). Let

    w = rank(End(U)⊕End(V) → Ext¹(U,V), (a,b) ↦ bξ-ξa).

Endomorphisms of E preserving the specified submodule V form a subspace of
dimension 19+38-w=57-w. Indeed the kernel of the induced map to End(U)⊕End(V)
is Hom(U,V), and a pair (a,b) lifts exactly when bξ=ξa. Also w≥r, while w≤37
because (id_U,id_V) is in its kernel.

Consider θ:End(E)→Hom(V,U), f↦πfι. Its kernel is exactly the preserving
subspace just computed. Every θ(f) lies in the kernel of h↦hξ, because πf is
an extension of h across ι. Thus dim im θ≤22-s and

    20 ≤ z = 57-w+dim im θ ≤ 79-w-s ≤ 79-r-s = x+y.

These bounds do not close the full extension family. In particular the dense
class below is an actual Cartan-lattice survivor. The six earlier sparse
classes have r-s=1, whereas this class has r-s=-3; that sparse behavior is not
a constraint on the full extension space.

## A concrete dense survivor

Let ξ be the sum of all38 members of the ordered QPA basis of Ext¹(U,V),
as constructed by
`experiments/gorenstein-symmetry-counterexample/check_corner16_dense_extension.py`. The extension middle term E
is indecomposable of dimension18. QPA computes

    x=y=21, z=36, r=17, s=20.

For G=S⊕U⊕E, the exact Cartan matrix is

    C = [[16, 9,18],
         [ 9,19,21],
         [18,21,36]].

Thus dim R=167 and det C=1620. The matrix is symmetric, so both Cartan-lattice
necessary conditions pass. This says nothing by itself about either regular
injective dimension.

The actual three selected matrix modules are saved in
`corner16_F5_dense_extension.json`. QPA's
`endomorphism_as_quiver_algebra_of_basic` completed and returned a presentation
with three vertices,32 arrows and831 relations. The returned
`relations_may_be_incomplete` flag was false, and the algebra dimension was
checked to be167. The exact presentation is
`corner16_F5_dense_extension_end.json`.

## Resolution computations and their scope

`corner16_dense_extension.py` resolves all injectives over R and Rop to degree10
with a total-module-dimension cap1000 and a12GiB address-space guard. Its
results are saved after each completed injective in
`corner16_F5_dense_extension_resolutions.json`. A second script,
`corner16_dense_op_prefix.py`, reads the exact presentation and computes only
the opposite side with per-degree persistence, bound8 and cap1000; its output
is `corner16_F5_dense_op_prefix.json`. At this recording point the distinguished
injective corresponding to S is projective, with dimension vector[16,9,18].
The remaining computations are running; no finite-sided result is claimed.

A source-relative attempt also checked the ordinary source syzygy dimensions:

    source summand    dim ΩX    dim Ω²X
    U                   39         73
    E                   30         66
    D(U)                55        137
    D(E)                30         66

For the usual endomorphism ring A=End_S(G), H=Hom_S(G,-), and a source summand X,
symmetry gives the exact presentation of the actual right A-injective

    0 → H(Ω²X) → H(P1) → H(P0) → D Hom_S(X,G) → 0.

Thus proper add(G)-resolution of Ω²X can compute the remaining projective
resolution. The maintained minimal-approximation path attempted a roughly
716.7GB allocation and was stopped by the address-space guard before producing
a certified relative step. Raw QPA proper epimorphic approximations had source
dimensions572,534,1255,595 in the row order above and exceeded the chosen source
cap500. These are resource observations, not lower bounds on projective
dimension. The raw proper approximation output is
`corner16_F5_dense_proper_relative_prefixes.json`.

## Durable inputs and current boundary

The selected modules and complete End presentation are preserved in
`data/gorenstein-symmetry-counterexample/corner16_F5_dense_extension.json` and
`data/gorenstein-symmetry-counterexample/corner16_F5_dense_extension_end.json`.
The [manifest](../../../results/gorenstein-symmetry-counterexample/corner16-dense-extension.md)
gives regeneration commands and hashes. The source-relative failed
approximations and ongoing resolution prefixes remain scratch observations.
No finite regular injective dimension is established at this checkpoint.

The earlier six classes in the projective line spanned by the first two
Ext-basis vectors all fail both Cartan tests; their exact scope remains in
scratch. That line does not exhaust the38-dimensional extension space.
