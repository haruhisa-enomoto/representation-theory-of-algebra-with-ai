# The adjoint relative complex has a large mixed coefficient row

Date: 2026-10-10T08:00:05+09:00
Agent: /root
Status: proved/agent, using the stated exact rational finite calculation

Replacing both factors of the current relative complex by its right adjoint
does not improve the rational ARC dimension by the direct construction and
a quotient of dimension at most 1980. Even after maximal possible projective
bimodule cancellation, one coefficient row gives an ordinary corner-algebra
lower bound of **14588**. Allowing a further 1980-dimensional quotient leaves
**12608**, above the current record 7708.

This is a bound on the specified construction, conditional on any required
normalized branch lifts. Their existence is not proved or needed for the
bound. Other relative complexes, larger eligible quotients, and further
transports remain outside it. Independent audits remain deferred. The
[finite manifest](../../../results/auslander-reiten-counterexample/adjoint-relative-row.md)
records the calculation and its exact scope.

## 1. The adjoint and its simple evaluations

Use the rational ten-dimensional seed C and R_x=Q[x]/(x²) from the
[relative-loop note](2026-10-10-075058-relative-loop-equivalence-and-minimal-term.md).
Write D for rational linear duality. On right modules the relative term
Q_x=Ce tensor_(R_x)eC acts by

    M ↦ Me tensor_(R_x)eC.

Its right adjoint is M↦Hom_(R_x)(Ce,Me). Since R_x is symmetric and Ce is
free over R_x, its bimodule is

    Q_x^r=Ce tensor_(R_x)D(Ce).

The module D(Ce) is projective as a right C-module; this is also checked
by the finite program. Freeness over R_x on both sides shows that Q_x^r
is projective on each C side. The right adjoint of L_x=[Q_x→C] is

    Rcal=[C→Q_x^r]

in homological degrees 0 and −1, with the coevaluation map as differential.

The evaluation at S_f is S_f, since S_f e=0. At S_e, the second term is

    Hom_(R_x)(Ce,Q)=D(Ce/Cex).

The coevaluation sends 1 to the functional induced by the e-character.
This is nonzero and identifies S_e with the simple socle of the
three-dimensional module D(Ce/Cex). Its quotient is the module N with
one-dimensional components at e,f, u acting as the identity, and x,t
acting as zero. Consequently

    S_e tensor_C^L Rcal=N[-1],       S_f tensor_C^L Rcal=S_f.

The program constructs the left quotient Ce/Cex through the opposite
algebra, dualizes it, and verifies its socle and the quotient isomorphism
to this explicitly defined N. This identifies the evaluated complex,
rather than assuming that the adjoint has the same simple evaluation as L_x.

## 2. The finite mixed row

Let B=C tensor C and E=B semidirect (DB)_(beta tensor beta), as in the
current construction. Consider

    I_adj=E tensor_B^L(Rcal tensor Rcal) tensor_B^L E.

Any projective-free side-projective representative V_adj of I_adj[-2]
has, at the right simple S_ef, a projective-free coefficient row stably
isomorphic to

    G=(N tensor S_f) tensor_B^L E[-3].

The two-sided B-projective dimension of E is at most four, by the retained
seed theorem. Thus a projective resolution P of N tensor S_f gives

    G=Omega_E^(-2)coker(P_6 tensor_B E→P_5 tensor_B E),

using minimal injective envelopes. The high cokernel represents the induced
complex shifted by −5; the two cosyzygies give the required shift −3 and
remove projective summands. The simple-row lemma identifies this
projective-free representative with the actual coefficient row of V_adj.

The exact rational outputs, in order ee,ef,fe,ff, are

    initial cokernel:  (168,94,96,54),
    first cosyzygy:    (128,74,72,42),
    second cosyzygy:   (96,62,56,38).

Therefore dim G=252. The corresponding row in the existing construction
has dimension sixty. The certificate contains the six projective
differentials and both injective embeddings; its verifier checks exactness,
minimality of the prefix, essentiality of the injective embeddings, and the
final arrow matrices. No finite self-Ext window is used to infer an
unrestricted vanishing statement.

## 3. The corner bound allows projective cancellation

Pass equivariantly to the five-vertex basic algebra A with vertices
0,1,m,p,q. Factor interchange swaps the ef and fe coefficient rows.
For a row vector (a,b,c,d) at ef, the resulting mixed row at m has vector

    (a,a,b+c,d,d).

The two fixed right-vertex components occur as pairs interchanged by the
group, so their two character dimensions are equal. This gives

    dimvec G_m=(96,96,118,38,38).

Let h omit q, as before. The retained mixed kernel row G_m h has dimension
348. Suppose that normalized branches give an extension

    0→V_adj→F_adj→U_2⊕U_4→0.

Tensoring on the left with S_m is exact, since this sequence splits on the
left. Its row is an extension of S_m² by G_m. Because G_m has no projective
summand, every projective summand of that row must be a copy of e_m A,
and there can be at most two copies. Indeed a projective summand has to map
nontrivially to S_m²; its intersection with G_m cannot contain a projective
summand, and its top must occur in that quotient. More explicitly, splitting
off a projective P from the row would split P into G_m if the map to S_m²
were zero. Thus each projective summand is of type m, and the induced map
on its top is injective; otherwise a nonzero linear combination of equal
top generators would give such a summand inside G_m.

This also bounds cancellation of projective A-bimodule summands, by the
same simple-row criterion used for the current construction. Since

    dim hAe_m=dim e_mAh=64,

the retained mixed row after all such cancellations has dimension at least

    348+2−2·64=222.

All the other contributions to the left-projective dimension formula are
nonnegative. Hence for the retained core R=hAh, of dimension 190,

    dim [[R,0],[hF_adj h,R]] ≥ 2·190+64·222=14588.

The corner creates no additional projective bimodule summands after those
over A have been removed. Its primitive socle elements are the retained
primitive socle elements of A. If R e_i tensor e_j R embedded in the
corner with nonzero socle image, sending the generator of A e_i tensor e_j A
to that same element would give an A-bimodule map nonzero on its essential
simple socle. It would split a projective A-bimodule into F_adj, contrary
to the preceding cancellation. Likewise a quotient of this projective-free
R-bimodule cannot acquire a projective summand: the resulting projective
quotient would split already before taking that quotient.

Even removing an eligible subbimodule of dimension 1980 leaves dimension
at least 12608. The existence of such a subbimodule for the adjoint route
is not assumed in deriving the raw bound. Allowing it only makes the
comparison more favorable to that route.

## Canonical implications

The direct adjoint replacement, followed by projective cancellation and
an eligible quotient of dimension at most 1980, cannot beat 7708. A larger
quotient would need a new construction and embedding argument; the numerical
bound is not an exclusion of that possibility.

Only the mixed row was needed and completed. The exploratory computation of
the ee row was stopped after this discriminator, without a completed row
or a claim about its exact dimension. The current ARC record and active
goal are unchanged.
