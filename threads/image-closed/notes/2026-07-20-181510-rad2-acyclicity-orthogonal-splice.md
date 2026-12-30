Date: 2026-07-20T18:15:10+09:00
Agent: codex; core D4/RAD2 proof by subagent `/root/d4_cycle_mechanism`, audited by codex
Type: theorem
Strand: three-geometry interaction / ACY-h

# Orthogonal splices and radical-square-zero supersolvability

This note explains the hereditary `D4` dependency cycle by actual module
maps, transports its circuit mechanism through the separated quiver, and
classifies `Gamma_h`-acyclicity for representation-finite split
radical-square-zero algebras.

## 1. Orthogonal splices

For indecomposable families `C,D` and a module `Y`, write

    tr_C(Y)  = sum_(C in C, f:C->Y) im f,
    rej_D(Y) = intersection_(D in D, g:Y->D) ker g.

Thus `C` is a q-stem at `Y` when `tr_C(Y)=Y` irredundantly, and `D` is an
s-stem when `rej_D(Y)=0` irredundantly.

**Lemma OS (orthogonal splice).** Suppose `C` is a q-stem and `D` an s-stem
at `Y`, and

    Hom(D,Y)=0=Hom(Y,C)  for every C in C and D in D.             (1)

Then `C union D` is an h-stem at `Y`.

Proof. The union both generates and cogenerates `Y`. If `C_0` is deleted,
the members of `D` add no trace, so generation still fails. If `D_0` is
deleted, maps from `Y` to members of `C` add no kernel-cutting power, so
cogeneration still fails. This is a module-theoretic sufficient form of
claim 47's side-essential union test.

In particular, orthogonal splices at `X` and `Y` with `X` on the s-side at
`Y` and `Y` on the q-side at `X` produce a two-cycle `X <-> Y` in
`Gamma_h`.

## 2. The maps behind the D4 cycle

Take the quiver with arrows `0,1,2 -> c`. Put `V=k^2` and

    v_0=e_0,  v_1=e_1,  v_2=e_0+e_1.

The highest-root module `H` has one-dimensional arm spaces, central space
`V`, and arm maps with images `k v_i`. Let `P_i` be the interval on
`{i,c}`, let `X_ij` be the interval on `{i,j,c}`, and let `I_c` have
one-dimensional space at every vertex with all maps the identity. Set
`X=X_02`.

At `H`, the map

    P_0 + P_1 + P_2 ->> H,
    (a_0,a_1,a_2) |-> a_0 v_0+a_1 v_1+a_2 v_2                  (2)

at the center, with the evident arm components, is epic and irredundant.
Hence `{P_0,P_1,P_2}` is a q-stem. There are quotient maps

    p_01:H ->> X_01,   p_02:H ->> X_02                         (3)

whose central functionals have kernels `k v_2` and `k v_1`, respectively.
Their kernels as representations are `P_2` and `P_1`, so

    (p_01,p_02):H -> X_01 + X_02                               (4)

is monic while neither component is. Thus `{X_01,X_02}` is an s-stem.
The distinct-line calculation gives

    Hom(X_01,H)=Hom(X_02,H)=0,   Hom(H,P_i)=0.                  (5)

Lemma OS gives the h-stem

    {P_0,P_1,P_2,X_01,X_02}  at H,                             (6)

and therefore the edge `X_02 -> H`.

The same quotient `p_02` makes `{H}` a q-stem at `X_02`, while the evident
embedding `X_02 -> I_c` makes `{I_c}` an s-stem. The missing arm and
distinct-line calculations give

    Hom(I_c,X_02)=0=Hom(X_02,H).                                (7)

Hence `{I_c,H}` is an h-stem at `X_02`, giving the reverse edge. This
proves over every field

    X_02 <-> H.                                                  (8)

The epimorphism in the reverse edge is simultaneously one component of the
irredundant subdirect embedding (4); this quotient/subdirect loop is the
mechanism hidden by the earlier circuit list.

## 3. Circuit transport through the separated quiver

Let `A` be split basic with `rad^2 A=0`, let `Gamma` be its separated
quiver, and let `M |-> X_M` be the non-simple indecomposable dictionary of
claims 27 and 29. Claim 29 gives, for a family `C` of non-simple modules and
a non-simple `M`,

    M in q_A(C) iff X_M in q_(kGamma)(X_C),
    M in s_A(C) iff X_M in s_(kGamma)(X_C),                     (9)

and hence the same equivalence for h. Simples are inert in generation and
cogeneration of a non-simple indecomposable. Therefore minimality in (9)
gives:

**Proposition RT-circuit.** The separated-quiver dictionary bijects all
q-, s-, and h-stems rooted at non-simple indecomposables. It identifies the
dependency digraphs induced on the non-simple modules.

For the two-socket algebra `B_2`, (8) transports to the cycle `N1 <-> Z`.
Literal Hom-orthogonality need not transport: radical maps such as
`N1 -> Z`, `Z -> P_ui`, and `Y -> N1` can be nonzero in `mod B_2` while
vanishing in the separated shadow. They factor top-to-radical and cannot
repair an epimorphism or monomorphism. Thus separated-shadow orthogonality,
not literal Hom vanishing, is the stable radical-square-zero formulation.

## 4. A valency-two obstruction

Branching is not necessary. On the alternating path

    1 -> 2 <- 3 -> 4 <- 5,

put `Y=[1,4]` and `X=[1,5]`. At `Y`,

    C_Y={[1,2],[2,4]}  is a q-stem,
    D_Y={X}            is an s-stem,                             (10)

and `Hom(X,Y)=0=Hom(Y,C_Y)`. At `X`,

    C_X={Y,[2,5]}          is a q-stem,
    D_X={[1,3],[3,5]}      is an s-stem,                         (11)

and `Hom(D_X,X)=0=Hom(X,C_X)`. These assertions follow directly from the
oriented interval boundary rule of Theorem A-OC. Lemma OS gives

    Y <-> X.                                                     (12)

Zero extension from a full subquiver is fully faithful and preserves
vertexwise epimorphisms and monomorphisms. Consequently an inward or outward
three-corolla, or an alternating five-vertex path, forces the corresponding
cycle in every ambient hereditary quiver.

## 5. The radical-square-zero classification

**Theorem RAD2-ACY.** Let `A` be a finite-dimensional split basic
representation-finite algebra with `rad^2 A=0`. Then

    Gamma_h(A) is acyclic
      iff every connected separated-quiver component is A_m with m<=4.
                                                                    (13)

Equivalently,

    L_I(A) is supersolvable
      iff every connected separated-quiver component is A_m with m<=4.
                                                                    (14)

Proof. By Proposition RT-circuit, every cycle among non-simple modules is
visible in the bipartite hereditary separated quiver. A simple cannot be a
source of an edge into a non-simple root, because simples are inert there;
distinct simples have zero Hom both ways. Hence no directed cycle uses a
simple vertex.

By the classical Gabriel--separated-quiver finite-type criterion, the
connected components of the separated quiver of a split basic
representation-finite radical-square-zero algebra are simply-laced Dynkin
diagrams. A bipartite `A_m` with `m>=5` contains the alternating obstruction
(12), while every `D_m` or `E_m` contains an inward or outward `D4`
three-corolla and hence (8).

It remains to inspect `A_m`, `m<=4`. For `A1,A2,A3`, every indecomposable is
projective or injective, so there is no h-circuit root. For the alternating
orientation `1->2<-3->4`, Theorem A-OC gives exactly

    root [1,4], stem {[1,2],[1,3],[2,4],[3,4]},
    root [2,3], stem {[1,3],[2,4]}.                              (15)

All dependency edges point into these two roots, and neither root occurs in
a stem, so the graph is acyclic. The opposite orientation follows by
duality, and distinct separated components do not interact in the transported
dependency graph. This proves (13). The equivalence with (14) is the general
finite-convex-geometry criterion `L` supersolvable iff its rooted-circuit
dependency graph is acyclic.

## Canonical implications

- The formerly unexplained hereditary `D4` cycle has a reusable
  quotient/subdirect module-map mechanism.
- Claim 29 strengthens formally from cone transport to exact transport of
  all non-simple rooted circuits.
- O1' is completely resolved for split basic representation-finite
  radical-square-zero algebras. The next target is to identify what replaces
  separated-shadow orthogonality at Loewy length at least three.
