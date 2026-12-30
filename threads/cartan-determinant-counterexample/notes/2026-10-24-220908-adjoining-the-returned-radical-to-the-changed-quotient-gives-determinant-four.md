# Adjoining the returned radical to the W40 generator

Date: 2026-10-24T22:09:08+09:00
Agent: /root

Exact integer matrix arithmetic was supplied by /root/field_reductions.
Status: proved/agent, unaudited and not owner-checked. Scalar arithmetic is
separate work of /root/field_reductions on the explicit inputs below.

This tests one categorical repair: adjoin the inflated R0=rad P0 to the
W40 generator so that the established recurrent module becomes projective.
There is no family search. We use the W40 host and source definitions in
2026-10-24-220908-the-augmentation-ideal-evaluation-host-has-a-changed-left-cartan-kernel.md and
2026-10-24-220908-changing-the-inflated-quotient-gives-an-actual-nonremovable-attachment.md.

For every indecomposable source V other than P0, every map V->P0 has image
in R0. Otherwise the map surjects onto the indecomposable projective P0,
hence splits; this would make P0 a summand of V. The same statement for
P0 removes its one-dimensional top scalar. Thus the incoming R0 column
is the P0 column minus the first coordinate unit, including the W40 row.

The presentation R0=(P1_a plus P1_b)/L0 gives images p,q at vertex 1
subject to

    q j(t)=p j(xt), qc=p z_12(1), qd=p z_12(y).

For target P0, write p=C a+D b+t and q=A a+B b+s with t,s in its
coefficient T row. The first equation gives A=0,B=C; the last two give
D=0,s in kz. Thus h(R0,P0)=6, and all these maps land in R0, giving
End(R0)=6. For P1 or P2 the directed components of p,q vanish, p is
any T coefficient and q is in kz, giving dimension5. Maps to Z and Y
have two free directed-chain images, giving dimension2 each. Maps to
S0 or S2 vanish because the top of R0 is S1 squared. Maps to Axy and
Z0 satisfy the same equations on their retained projective coefficient
rows; the killed ac,ad socles do not enter these equations, giving12
and6. Maps to J have arbitrary p in T/I² and q in its radical, giving
3+2=5. Maps to X give4+1=5.

For N=D_I plus Z_b, the same equations in D_I give p arbitrary in I
and q in kz, with both directed g coefficients zero. This gives4,
and the Z_b summand gives2, so h(R0,N)=6.

For the coefficient objects, ann(F_i^N)=U_i plus K_i^o plus N,
where K_i^o=ker(O_i->X_i). The preceding maps give

    h(R0,O_i)=(9,19,23,23,23).

Their images in X_i have ranks (0,2,3,3,3): all coefficient images
vanish; the independent surviving a images of the P0_x,P0_y,P0_z
coordinates give x,y,z, with z absent for the Axy-only second object.
Y radical images map zero. Therefore

    h(R0,K_i^o)=(9,17,20,20,20),
    h(R0,ann F_i^N)=(29,57,64,64,64).

For R0->W40 the image lies in V=ann W40. At vertex1 write a potential
image in the q and g directed components, the p coefficient T row,
the H1 row T plus Q, and the two radical chains of L2. In the relation
q_image j(t)=p_image j(xt), the constant T component forces the q
coefficient of q_image to vanish and matches its g coefficient with
the q coefficient of p_image. The c relation then forces that common
coefficient to vanish, since its right side contains a T-row unit and
the left side has only radical T components. The remaining c,d
relations force the g coefficient of p_image to vanish and the two
T-row components of q_image to lie in kz. Thus p_image has 4+4+1+2=11
parameters, while q_image has1+1+1+2=5, giving h(R0,W40)=16.

The outgoing row on G16^N is consequently

    (6,5,5,29,57,64,64,64,2,2,12,6,0,0,5,5).

Append h(R0,W40)=16. The reverse entry is h(W40,R0)=h(W40,P0)=7.
The enlarged list is basic: R0 is the indecomposable18-dimensional
inflated module from the radical-return proof; it differs from every
retained inflated object, and all coefficient objects and W40 have
nonzero evaluation action.

Using the full W40 matrix, /root/field_reductions obtains dimension11252
and determinant+4 for this one radical adjunction. Hence this actual
repair cannot be a finite-global-dimension algebra. This conclusion
uses Cartan unimodularity, not a guessed persistence of the old resolution.
