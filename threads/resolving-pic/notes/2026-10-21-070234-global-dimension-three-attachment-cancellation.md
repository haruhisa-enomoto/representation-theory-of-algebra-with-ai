# Degree-three cancellation of kernel attachments

Date: 2026-10-21T07:02:34+09:00
Agent: /root/nakayama_extension; integrated by /root
Status: proved/agent; constructing work, not independently audited or
owner-checked.
Scope: every field k. This is a hand calculation, with no computational
census or data outputs.

## Construction

Let A=k(1→2→3), with finite left modules represented in the displayed
orientation. Use the interval modules

    P_1=[1,3],       P_2=[2,3],       P_3=S_3=[3,3],
    I_2=[1,2],       S_1=[1,1],       S_2=[2,2].

Take the complete hereditary pair C=proj A, V=mod A, with core T=A, and
the ambient generator-cogenerator

    M=P_1⊕P_2⊕P_3⊕I_2⊕S_1,       Γ=End_A(M)^op.

It contains all projectives and all injectives. Write H_Z=Hom_A(M,Z).
Let L_Z be the Γ-simple at a summand Z of M. Evaluation at the A-corner
kills exactly L_(I_2) and L_(S_1).

The five simple projective resolutions are

    L_(P_3)=H_(P_3),
    0→H_(P_3)→H_(P_2)→L_(P_2)→0,
    0→H_(P_2)→H_(P_1)→L_(P_1)→0,
    0→H_(P_3)→H_(P_1)→H_(I_2)→L_(I_2)→0,
    0→H_(P_3)→H_(P_2)→H_(I_2)→H_(S_1)→L_(S_1)→0.       (1)

The maps come from the chain

    P_3→P_2→P_1→I_2→S_1

of inclusions and quotients. In the final resolution the middle map
P_2→I_2 is the composite through P_1, with image S_2 and kernel P_3.
For intervals, Hom([a,b],[c,d]) is one-dimensional exactly when
c≤a≤d≤b, and otherwise zero. This verifies that all radical maps from
summands of M to a given summand factor through its predecessor in that
chain. The kernel of P_1→I_2 is P_3. For the final resolution, the kernel
of I_2→S_1 is S_2, and P_2→S_2 is a right add M-approximation with kernel
P_3: the only nonzero maps from M-summands into S_2 come from P_2.
These observations prove exactness of (1). All differentials are radical,
so these resolutions are minimal. In particular

    gl.dim Γ=3.                                         (2)

## A nonzero degree-two attachment with zero Euler contribution

Choose the basic extension generator G_0=S_1⊕S_2⊕S_3 of V and focus on
the single killed vertex L=L_(S_1). Applying Hom_Γ(−,H_(G_0)) to the last
resolution in (1), and using the full faithfulness of H on maps from
add M, gives the cochain complex

    Hom_A(S_1,G_0) → Hom_A(I_2,G_0)
       → Hom_A(P_2,G_0) → Hom_A(P_3,G_0).

Each space is one-dimensional. The first map is an isomorphism: both
spaces consist of maps to the S_1-summand. The second and third maps are
zero. Indeed the nonzero map P_2→G_0 lands in S_2, while the nonzero map
P_3→G_0 lands in S_3; neither is obtained by the preceding restriction.
Thus the complex, in degrees 0,1,2,3, is

    k --1--> k --0--> k --0--> k.

Consequently

    Hom_Γ(L,H_(G_0))=Ext_Γ^1(L,H_(G_0))=0,
    Ext_Γ^2(L,H_(G_0))≅k≅Ext_Γ^3(L,H_(G_0)),
    χ_Γ(L,H_(G_0))=0.                                  (3)

The degree-two attachment is nonzero, but its entire Euler contribution
is canceled in degree three. This occurs for a basic semisimple extension
generator, without adding redundant multiplicities.

## A negative Euler entry for another basic extension generator

The module G_1=M is also a basic extension-and-summand generator of V.
Indeed the exact sequence

    0→P_2→P_1⊕S_2→I_2→0                               (4)

puts S_2 in add Filt(M). At vertex 2 the inclusion is x↦(x,x) and the
quotient is (x,y)↦x−y; at vertices 1 and 3 the nonzero maps are identities.
This checks (4) directly, including in characteristic two. The other five
indecomposable interval modules already occur in M, and these are all six
indecomposables of A. Thus every finite module belongs to add Filt(M).

For G_1=M the same Hom complex has dimensions

    k → k^2 → k^3 → k^3.

Its successive ranks are 1,1,2. Explicitly, use the following bases,
specified by the target summand of M:

    Hom_A(S_1,M):  S_1;
    Hom_A(I_2,M):  I_2, S_1;
    Hom_A(P_2,M):  P_2, P_1, I_2;
    Hom_A(P_3,M):  P_3, P_2, P_1.

The first differential maps onto the S_1-coordinate of the second space.
The second maps the I_2-coordinate onto the I_2-coordinate of the third
space and kills its S_1-coordinate. The third maps the P_2 and P_1
coordinates to their counterparts in the final space and kills the
I_2-coordinate. Hence

    Hom_Γ(L,H_M)=Ext_Γ^1(L,H_M)=Ext_Γ^2(L,H_M)=0,
    Ext_Γ^3(L,H_M)≅k,
    χ_Γ(L,H_M)=−1.                                     (5)

This vanishing of Ext^2 is asserted only at L=L_(S_1), not for the sum
of all killed simples. At the other killed vertex, the fourth resolution
in (1) gives Ext_Γ^2(L_(I_2),H_M)≅k^2. Thus (5) does not contradict the
degree-two criterion for the full killed-simple sum, which detects M∉C.

## Meaning of the example

Even with an ambient generator-cogenerator whose endomorphism algebra has
global dimension three, the attachment Euler matrix need not have
nonnegative entries, and a nonzero degree-two attachment need not give a
nonzero Euler entry. Both statements fail for basic finite extension
generators of the actual right class of a complete pair.

This refutes an entrywise sign or nonvanishing argument based only on the
fact that degrees two and three are the only possible contributions.
It does not rule out a subtler matrix-rank argument using additional
structure. The example satisfies PIC, and A itself is hereditary. No
claim about PIC for all algebras of representation dimension at most
three is established here.

The calculation uses no independent audit of prior proofs and produces no computational data.

## Canonical implications

The degree-two attachment test in claim 36 does not yield entrywise positivity or nonvanishing in the ambient Euler matrix, even when the ambient endomorphism algebra has global dimension three and the extension generator is basic. A further matrix-rank mechanism would be needed; this witness gives no PIC counterexample.
