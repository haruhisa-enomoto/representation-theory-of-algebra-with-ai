# The defect for three ordered weights as a simultaneous stabilizer calculation

Date: 2026-12-20T07:06:10+09:00
Agent: Codex, geometry discovery agent, demonet-20261219.
Status: proved/agent for the identities. The uniformity question is open.
Provenance: Derived from the presentation perturbation in the operator
calculation of 2026-12-07-052430 and the usual AR pairing.

Take a finite-dimensional basic algebra B over an algebraically closed
field and integral x≤y≤z coordinatewise. Assume the generic presentations
at these weights are presilting, injective as differentials, and have
cokernels M_x,M=M_y,M_z with no nonzero maps into B. This applies
in the strictly separated minimum model near the cut. Write N=τM
and similarly at x,z. Put E(x,y)=ext¹(M_x,M_y)=hom(M_y,N_x),
and Γ=End_B M. Let P,Q be projectives of classes y−x,z−y.

Take f:P→M and e∈Ext¹(M,Q) general independently. Then

    0→P→M→M_x→0,               0→Q→M_z→M→0
         f                          j     π

are exact with the second class e. The perturbation by projectives
follows also by taking a generic presentation with redundant identity
summands to arrange nested matrices. More explicitly, for the first
sequence take presentations at x and y with the same degree-zero
projective and the former obtained by appending P columns. Either
projection of the matrix space is dominant onto the required generic
open set. The differential at y can be put into fixed normal form
by the dense orbit. General added columns then give general f
on the cokernel. For the second sequence take presentations at y,z
with the same degree-minus-one projective and add Q rows. These rows
surject onto Ext¹(M,Q) by the projective resolution. This allows
both choices independently with the fixed middle object M.

Write

    R={r∈Γ:r f=0},             S={r∈Γ:e r=0}.

These are a left and right ideal respectively. For s∈S there is
a unique lift σ_s:M→M_z over π since Hom(M,Q)=0. For r∈R∩S
define λ(r)∈Hom(P,Q) by j λ(r)=σ_r f. Then

    E(x,z)−E(x,y)−E(y,z)
      = dim eΓ⊗_Γ Γf + hom(P,Q) − rank λ.                      (1)

In particular the defect is nonnegative. To see this, identify
eΓ⊗_Γ Γf with Γ/(R+S) as vector spaces. The subspace R is
Hom(M_x,M), and S identifies with Hom(M,M_z) by the unique lifts.
Under that identification ker λ is Hom(M_x,M_z).
Thus the tensor dimension plus the negative rank term equals

    hom(M,M)−hom(M_x,M)−hom(M,M_z)+hom(M_x,M_z).

Use hom(M_a,M_b)=aᵀ C b+E(a,b) with C the Cartan matrix,
E(y,y)=0 and (y−x)ᵀ C (z−y)=hom(P,Q).

## A condition on every common functional

Under the AR identifications, the dual of the tensor term consists
of equalities

    e(r v)=w r f              for all r∈Γ,                      (2)

where e is viewed as a linear functional on Hom(Q,N),
v∈Hom(Q,N), r acts on N by τ, and w∈D Hom(P,M).
Here w r f means evaluation of w on r f. Two pairs giving the
same functional on Γ count as one. The description follows since
the annihilators of R and S are the images of the two dual maps.

For generic e,f, every pair in (2) satisfies

    r v=0,             w r=0             (r∈R∩S).               (3)

Indeed the linear system in (v,w) has constant rank on a nonempty
open of the parameter space. Thus one can extend any solution
locally regularly there by Gaussian elimination. Differentiate
(2) with r fixed in the intersection. Derivatives of v and w
give zero by the definitions of S and R, and e,f can be varied
independently. This proves both assertions in every characteristic.

Write T_x=Fac M_x and T_z=Fac M_z with radicals t_x and t_z.
Let νP be the Nakayama injective and regard w as a map M→νP.
Write ι:N→N_x for the monomorphism of translates induced by M→M_x.
Then (3) implies

    ιv:Q→N_x has image in t_z N_x,
    wπ:M_z→νP kills t_x M_z.

Indeed take r to be any composite M→M_x→M_z→M. The composites
on translating have the form N→N_x→N_z→N. The outer arrows here
are monomorphisms by dualizing Ext¹(−,B) for the given short
sequences, since Hom(M_a,B)=0. The middle maps exhaust Hom(N_x,N_z)
by translation equivalence. There is no correction by projective or
injective factors since Hom(M_a,B)=0 and Hom(DB,N_a)=0, the latter
by injectivity of the projective differential. For full classical
tilting M_z the common kernel of the maps to N_z is t_z N_x.
For the w assertion use the trace of M_x, which is t_x M_z.

The condition using t_z above presumes full classical tilting. For
a non-full presilting it holds with the common kernel as stated
before that identification.

## Target

A bound on dim eΓ⊗_Γ Γf uniform when the two projectives are
fixed would bound this defect uniformly as well. Neither such a bound
nor a geometric consequence sufficient to close the conjecture is
claimed here.
