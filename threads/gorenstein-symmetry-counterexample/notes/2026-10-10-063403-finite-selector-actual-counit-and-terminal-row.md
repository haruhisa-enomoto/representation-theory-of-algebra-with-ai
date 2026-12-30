# The finite selector's actual counit and an explicit terminal row

Date: 2026-10-10T06:34:03+09:00
Agent: /root; constructing proof by /root/regular_ext_construction
Constructing agent: /root/regular_ext_construction.
Status: proved/agent for the reductions and terminal-row calculation below;
the eventual counit of the finite selector remains open.
No independent audit, QPA computation, or expanded kernel allocation.

## 1. Source and precise remaining question

Canonical claim5 constructs a finite one-degree selector P from the
OpenAI finitistic-dimension source by replacing its odd double by
U⊕U[1]. Its actions on the test modules M(Y) and their termination
depths are established. The source does not fix numerical matrices for
the quadratic presentation, denominator refinements, or relation
null-homotopies. These choices enter the finite kernel and its adjoint.

Source: OpenAI, *An algebra of infinite little finitistic dimension*,
September23,2026 source, frozen repository commit
adc7f1241b42e322a6451854ab7e4b4c146bf78a. Local source root:

    openai-math/preprints/
      An-algebra-of-infinite-little-finitistic-dimension-September-23-2026/build/

Relevant locators are sections/03-localization-and-lifting.tex:
quadratic encoding from line21, odd-double lemma from line190,
finite diagram lifting from line337, and fixed lifted diagram from
line401; sections/04-tensor-realization.tex: rectification lemma from
line36, its differential from line107, and vertex homotopy equivalences
at lines144–221. This note uses those construction results as input,
without independently auditing them.

Let B be that three-vertex algebra, E_i=e_iB its right projectives,
and I_i=D E_i its left injectives. For the actual finite bimodule P put

    F=P⊗_B^L−,       R=RHom_B(P,−),       G=−⊗_B^L P.

Here F,R act on left perfects and G on right perfects. The question is
whether F^a ε:F^(a+1)R→F^a is invertible for some a≥0. Nothing below
identifies R with a localized selector adjoint.

## 2. Nine actual maps, with their adjunction provenance

Write D_i=e_iP, using the source homotopy equivalence with its lifted
row complex when convenient. Tensor–dual adjunction gives

    R(I_j) ≅ D D_j.                                           (1)

This identity uses the actual right B action on the lifted row.
The i-th vertex of F^a ε at I_j is

    (E_i⊗P^(a+1))⊗D D_j → (E_i⊗P^a)⊗D E_j.                  (2)

Dualizing (2) gives exactly the chain map

    RHom_B(G^a E_i,E_j)
       → RHom_B(G^(a+1)E_i,G E_j),   f↦f⊗Id_P.               (3)

The first Hom is in right modules. Formula (3) follows from evaluation:
pairing f⊗Id_P with x⊗p and a functional on E_j⊗P evaluates that
functional on f(x)⊗p, which is precisely the dual of the counit.
The standard total-complex signs give the same identity for homogeneous
maps. Thus (3) retains the actual counit, rather than just its source
and target dimensions.

Consequently the eventual counit holds if and only if the nine maps
(3), i,j∈{0,1,2}, are quasi-isomorphisms at one common exponent a.
Indeed the I_j generate the left perfect category, and the three vertex
functors detect acyclicity. This is a finite test at a specified a,
not a proof that an exponent exists or does not exist.

If that condition holds, closure under cones, shifts, and summands in
both Hom variables gives

    RHom_B(X,Y) ≅ RHom_B(GX,GY)
      for X∈C_a:=thick(G^aB), Y∈Perf(B-right).                 (4)

In particular G restricts to a fully faithful endofunctor of C_a:
G C_a⊆C_a because G^(a+1)B belongs to thick(G^aB). For n≥a,

    End_dg(G^nB) → End_dg(G^(n+1)B)                            (5)

is a quasi-isomorphism. Unbounded graded self-Hom amplitude or dimension
of these actual finite objects would therefore refute the counit.
Unbounded amplitude after evaluation on M(Y) does not by itself prove
unbounded self-Hom; the latter is the missing map-level discriminator.

## 3. An explicit terminal row within the authorized selector construction

One can make a concrete first choice without enumerating the complete
finite presentation. Add e as a redundant generator of the source R,
quadraticize its defining relation, and include the redundant quadratic
relations e²=e and ex_h=x_he for every generator. This still gives a
finite presentation of the same R. It is a chosen version of the
source construction; it need not be the presentation behind an earlier
unspecified P.

Let a_e,a'_e be its two homogenized arrows. Set

    C01=[E_0 --s−a_e→ E_1],       degrees −1,0,
    C12=[E_1 --s′−a′_e→ E_2],    degrees −1,0.                 (6)

In the Verdier quotient, identify E_1 with E_0 using s. Then C01
is Cone(1−e), hence the required U⊕U[1]. Choose the terminal row
D_2=C01. The source's lifting procedure leaves this row unchanged
(its D_2=C_2 choice at line353), refining only the two earlier rows.
Thus it really is compatible with the completed selector construction.

This gives a first actual adjoint value

    R(I_2)=[I_1 --D(s−a_e)→ I_0],       degrees 0,1,           (7)

up to the conventional dual differential sign. No localization-adjoint
compatibility is used.

Put r=dim_k(e_1Be_0), the number of arrows 0→1. There are no linear
relations, so f=s−a_e is nonzero and r≥2. The full endomorphism complex
of C01 has

    End^0(C01)=k²,    End^1(C01)=e_1Be_0,
    d(λ_0,λ_1)=(λ_1−λ_0)f,

and all other terms vanish. Hence

    H^0 End(C01)=k,        H^1 End(C01)=k^(r−1).               (8)

Choosing a vector-space complement to kf in the arrow space gives a
strict cycle subalgebra k⊕k^(r−1)[−1] with square-zero radical; its
inclusion is a dg algebra quasi-isomorphism. In particular C01 is a
nonexceptional indecomposable object with an explicit finite coefficient.

At vertex2, ε_(I_2) is

    D End_dg(C01) → k,                                       (9)

dual to the scalar unit k→End_dg(C01). The cone of (9) has the
single nonzero cohomology k^(r−1) in degree−2. Thus the actual
uniterated counit fails for this concrete choice, independently of
the unresolved earlier rows. This proves failure at a=0 only.
Applying F repeatedly to that full defect depends on its other vertex
components and arrow actions; its vertex2 value alone does not prove
survival at positive exponents.

## 4. Explicit first roofs, and the minimal missing finite datum

The added commutation relations give chain maps

    t=(s,s′):C01→C12,
    t_x=(a_x,a′_x):C01→C12.                                  (10)

For example the chain-map equation for t_x is precisely
(s′−a′_e)a_x=a′_x(s−a_e). The cone of t belongs to the
localizing subcategory generated by Cone(s),Cone(s′), and q(t)
is invertible. Thus q(t)^−1q(t_x) is an actual roof representing
the x action on the odd-double object. Finite polynomial words for
α(x) can be composed using homotopy pullbacks of these roofs.

For clarity, for a family of maps v_j:C01→C12 representing a single
linear stage, a common right-fraction denominator is supplied by

    D=Cone(C01⊕C01^m --( (v_j),−t^⊕m )→ C12^m)[−1].          (11)

The projection D→C01 is a denominator since the other vertical
map is t^⊕m; its other projections give the numerator maps.
Successive homotopy pullbacks give the analogous common denominator
for finitely many composite words. This specifies actual cones and
chain maps for the arrow-lifting stage, not merely a quotient action.

The unresolved input is the relation-clearing stage. After choosing
the finite quadratic presentation and the finite words α(x_h), one
must supply a common refinement v:D'_0→D_0, Cone(v) in the localizing
subcategory, and actual degree−1 maps h_ρ with

    d h_ρ+h_ρ d = (Σ_(b,a) ρ_ba f_b f_a)v                    (12)

for every output relation ρ. The source proves existence by the
Verdier fraction cancellation rule. It does not list this refinement
or the h_ρ. In a fully explicit implementation the necessary polynomial
certificates include the expressions of each substituted α(p_j) and
the auxiliary-generator relations in the original defining ideal;
they are then converted into the finite roof and homotopy certificates.

Replacing D_0 by the cone of the relation tuple without such a
denominator certificate is invalid: its added target copies are C01,
which are generally nonzero under the test evaluations. That shortcut
changes the selector and cannot certify P1's counit.

Once (12) is specified, the source's three-column rectification

    P=L'_0⊕L'_1[1]⊕L'_2[2],
    d_P=[[d_0,p,h],[0,−d_1,q],[0,0,d_2]]

provides every input for (1)–(3), including all higher maps relevant
to the first and iterated finite counits. No larger ordinary algebra
or full End algebra is required for that calculation.

## 5. Exact result and gap

The nine-map criterion and its self-Hom stabilization consequence are
proved, but equivalent-strength until those maps are decided. The
explicit terminal-row refinement computes R(I_2) and proves failure
of ε itself. It does not prove failure of F^a ε for positive a.

The current missing datum is a concrete simultaneous polynomial/roof
certificate yielding (12), or a uniform surviving class in the nine
maps independent of those choices. The localized odd-double maps and
the known eventual-unit obstruction do not supply either automatically.
No repaired finite kernel and no GSC counterexample are established.

## Canonical implications

The actual finite counit is expressed by nine maps with their adjunction provenance. A concrete permissible terminal row excludes exponent0. Positive exponents need actual relations; the later coherent construction decides a particular class, not every unspecified earlier lift.
