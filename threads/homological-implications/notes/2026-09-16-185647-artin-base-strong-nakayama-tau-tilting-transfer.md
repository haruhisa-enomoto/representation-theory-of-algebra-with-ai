# Strong Nakayama to tau-tilting counterexamples over an artinian base

Date: 2026-09-16T18:56:47+09:00
Agent: /root
Status: proved/agent; constructing-agent proof check, not independently audited
Scope: finite left modules over artin R-algebras, for each fixed commutative artinian ring R

## Result and provenance

The owner asked for further universal implications in connection with the
Tachikawa II implies ARC paper. This investigation extends the smaller
[September 13 construction](2026-09-13-130543-two-vertex-snc-transfer-and-universal-branch-audit.md)
from fields to arbitrary fixed artinian bases. It strengthens the scope of
claim 139, not the list of named arrows. The original field construction's
independent audits do not constitute an audit of this extension.

For each fixed commutative artinian R, let S-tau assert that every
self-orthogonal tau-tilting module over every artin R-algebra is 1-tilting.
Let SNC assert that Ext_A^i(M,A)=0 for all i>=0 forces M=0 for every such
A and finite left M. Degree zero in SNC is essential. Then

    S-tau_all,R => SNC_all,R.

Moreover SNC_all,R is equivalent to S-tau_all,R restricted to modules
whose annihilator has square zero. The reverse on that restriction is the
existing Artin-algebra proof in self-orthogonal-tau-tilting claim 5.

Combining with claim 69 and the artin-base two-fold theorem in claim 27 gives

    FDC_all,R => S-tau_all,R => SNC_all,R
      => ARC_all,R <=> TC2_all,R <=> GNC_all,R
                   <=> AGC_all,R <=> NC_all,R
      => TC1_all,R.

Here FDC is the little finitistic dimension conjecture. Opposite algebras
and quotient algebras remain artin R-algebras, as required by claim 69.
The implications beyond S-tau=>SNC use the cited existing results and are
formal closure. No unrestricted SNC=>S-tau, WTC=>SNC, WTC=>S-tau, or
connection from the boundedness/maximality branch is proved here.

## Construction

Assume R is nonzero; the zero-base case is vacuous. Let A be an artin
R-algebra and M a finite left A-module. Its scalar R-action commutes with
A, making M an A-R bimodule. Let H be the upper triangular two-by-two
matrix algebra over R. Give M a right H-action through the upper-left
diagonal character H->R. Define B=[[A,M],[0,H]]. In expanded notation,

    B = [[A, M, 0],
         [0, R, R],
         [0, 0, R]],

where the product of the (0,1) and (1,2) blocks is zero. This is a
triangular bimodule algebra, not unconstrained three-by-three matrix
multiplication. Explicitly,

    (a,m,r,s,t)(a',m',r',s',t')
      = (aa', am'+mr', rr', rs'+st', tt').

The bimodule construction proves associativity. The diagonal scalar map
R->B is central and unital. All five blocks are finite R-modules, so B
is an artin algebra over the original R. Neither flatness of M over R
nor self-injectivity of R is used.

Let e0,e1,e2 be the block idempotents, P_i=B e_i, and jX=(X,0,0) for an
A-module X. In column coordinates put

    P0=(A,0,0), P1=(M,R,0), P2=(0,R,R), S2=(0,0,R),
    U=P0 direct_sum P2 direct_sum S2.

S2 denotes the regular R-module at the last block; it need not be simple.
The arrow in P2 acts as the identity. Right multiplication by the unit
of the (1,2) block gives the exact sequence

    0 -> jM -> P1 --d--> P2 -> S2 -> 0.               (1)

The functor j is exact and preserves projectives since jA=P0. The kernel
of P2->S2 and the kernel of P1->im(d) are in off-diagonal radical blocks.
Thus these maps are projective covers, and P1->P2->S2 is a minimal
projective presentation over the Artin algebra B.

## Tau-rigidity and the number of summands

Apply Hom_B(-,B) to the minimal presentation. The resulting map

    e2 B -> e1 B

identifies e2 B=R with the (1,2) arrow submodule of e1 B. Consequently
Tr_B(S2) is the right regular R-module supported at the middle block.
If D_R=Hom_R(-,E), with E the injective envelope of R/rad R, then
tau_B(S2)=D_R Tr_B(S2) is supported only at the middle block.
In particular it is D_R R there, not an assumed copy of R.

The other summands of U are projective. For any module V supported only
at the middle block, Hom_B(P0,V)=e0 V=0 and Hom_B(P2,V)=e2 V=0, and
Hom_B(S2,V)=0 by support. Hence

    Hom_B(U,tau_B U)=0.

As a direct check, the projective-presentation map
Hom_B(P2,U)->Hom_B(P1,U) identifies with the surjection R direct_sum R->R
onto the P2 contribution. This also verifies the tau-rigidity criterion.

Write |X| for the number of distinct indecomposable summand types of X,
and |A|, |R|, |B| for the numbers of simple types of the respective
algebras. The nilpotent off-diagonal ideal gives

    |B|=|A|+2|R|.

The summands of P0 give |A| types. The indecomposable factors of the
commutative artinian R give |R| types in P2 and |R| types in S2; their
endomorphism rings are the corresponding local factors of R. The three
groups are mutually nonisomorphic by their supports, including the
nonzero middle component of each P2 summand. Therefore |U|=|B|, and U
is tau-tilting. No assumption that R is local, a field, or Frobenius is
hidden in this count.

## All positive self-Ext groups

Splice the j-image of a projective A-resolution of M into (1). This is
an ordinary projective B-resolution of S2. For every finite A-module X,

    Hom_B(P1,jX)=Hom_B(P2,jX)=0,
    Ext_B^q(S2,jX)=Ext_A^(q-2)(M,X)       (q>=2),
    Ext_B^1(S2,jX)=0.                               (2)

All identifications are R-linear. For target P2, the first differential
of the Hom complex is the identity R->R, and the later terms
Hom_B(jP,P2) are zero. For target S2, only the degree-zero term R
can be nonzero. Hence

    Ext_B^{>0}(S2,P2)=Ext_B^{>0}(S2,S2)=0.

The other source summands of U are projective, so (2) yields

    Ext_B^1(U,U)=0,
    Ext_B^q(U,U)=Ext_A^(q-2)(M,A)        (q>=2).      (3)

P0 detects the entire A block, and P2 detects the entire H block.
The block J=M acts as zero on U. Thus

    Ann_B(U)=J,                  J^2=0.

For M!=0, the nonzero annihilator rules out 1-tilting: a 1-tilting module
has a coresolution 0->B->U0->U1->0 with Ui in add(U), and is therefore
faithful. Also minimality of (1) and the spliced resolution gives
pd_B S2=pd_A M+2, with infinity allowed, when M!=0.

In terms of R-module lengths,

    length_R B=length_R A+length_R M+3 length_R R,
    length_R U=length_R A+3 length_R R.

The field-case dimension formulas are recovered by R=k.

## Universal implication and restricted converse

If a nonzero M violates SNC over A, (3) makes U self-orthogonal. The
construction makes it tau-tilting and non-1-tilting, with square-zero
annihilator, over the artin R-algebra B. This proves S-tau_all,R=>SNC_all,R,
and even proves that the square-zero restriction implies SNC_all,R.

Conversely, suppose SNC_all,R holds and T is a self-orthogonal
tau-tilting module over an artin R-algebra C, with I=Ann_C T and I^2=0.
The existing [square-zero proof](../../self-orthogonal-tau-tilting/notes/2026-07-21-084755-square-zero-snc-obstruction.md)
gives Hom_(C/I)(I,C/I)=Ext_(C/I)^{>0}(I,C/I)=0. Since C/I is an artin
R-algebra, SNC forces I=0. The faithful tau-tilting criterion then makes
T 1-tilting. This proves the asserted restricted equivalence.

## Literature and proof boundary

The local catalog and existing source records were checked before public
discovery. The applicable Artin-algebra dictionary is in Chen--Li--Zhang--Zhao,
*Comparing tau-tilting modules and 1-tilting modules*, arXiv:2501.02466v1,
source/arxiv-source.tex, lines 167--185 (tau-rigidity, summand count,
faithfulness) and 386--447 (the conjecture diagram). The ordinary transpose
calculation above proves tau-rigidity directly in the present base-ring scope.

Zhang's arXiv:1911.07667v4 and arXiv:2608.27937v1 provide the surrounding
conjecture context. The latter's source lines 714--820 give a conditional
finitistic-dimension obstruction, not the universal SNC transfer. The
September 13 note records the previous incomplete forward-citation audit.
This session's focused public searches did not identify an exact antecedent
for the transfer, but no new exhaustive citation audit was completed.
Publication novelty remains uncertified. The field-case mechanism is our
existing claim 139; this note must not be counted as discovery of a new arrow.

The attempted unrestricted reverse still requires all-degree orthogonality
to descend from I to a nonzero annihilator layer. The Wakamatsu-completion
route still lacks low-degree self-orthogonality of its coresolution kernels.
Neither requirement was proved in this investigation. There is no new
obstruction theorem or impossibility claim for those routes.

## Canonical implications

Strengthen claim 139's smaller construction and universal consequence to
fixed artinian bases. Update the cross-thread S-tau map to the same scope,
retaining the field-only statement of the original two-block construction.
Do not add a duplicate claim or edit the live manuscript. This proof used no
computational data and creates no data/ files.
