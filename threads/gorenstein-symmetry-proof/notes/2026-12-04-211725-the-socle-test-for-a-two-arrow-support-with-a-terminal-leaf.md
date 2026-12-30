# The two-arrow quiver with a terminal leaf and one zero composite

Date: 2026-12-04T21:17:25+09:00
Agent: Codex subagent cubic_rows
Status: proved/agent

The field is arbitrary. The calculation uses the ordinary ranked two-arrow theorem and the source and sink witness for the top Ext.

Take the conventions of [the one-relation note](2026-12-04-211308-quadratic-relations-at-a-source-of-the-top-ext-support.md). Let the actual support quotient C of V have left representations

    U  ⇉  H  —z→  T,         x,y:U→H,       zy=0.

The other length-two path zx is nonzero in C. Write s,q,t for the three vertices in this order. If B with this support quotient and id(_B B)=2 fails Gorenstein symmetry, then

    V ≅ E⊗_k W  as a B-bimodule,
    E=(k,k,k; x=1,y=0,z=1),             W=Hom_B(E,V) on the right.

There is an isomorphism Hom_B(S_t,B)≅W of right B-modules. In fact, for a host with this support quotient,

    id(B_B)=∞    if and only if    V≅E^m as a left B-module
                                  and dim_k Hom_B(S_t,B)=m.

The simple S_t then embeds in the regular module and Ext_B^i(S_t,B)=0 for every i>0. The stable endomorphism algebra of the first right syzygy of DB is a matrix algebra over k. In particular the single-stable-brick theorem forces the left little finitistic dimension of B to be at most one. The right multiplicity module W can have several primitive components. [Single stable brick](2026-12-04-210148-finite-projective-dimensions-on-the-finite-side-and-the-bidual-cokernels.md)

## A finite-rank representation with no finite summand

Let R be a unital von Neumann regular k-algebra equipped with a faithful normalized matrix rank, and let the three fibres be finitely generated projective right R-modules with R-linear arrows. Suppose this C-representation has no nonzero finite-dimensional k-direct summand. The map z is onto: a nonzero vector-space complement to its image contains a split copy of S_t. Let J=ker z. The given representation now amounts to the triangle with arrows

    y':U→J,        j:J↪H,        x:U→H,

where y=jy'. The inverse construction on triangles with j injective takes T=coker j. It is an additive equivalence on the indicated full subcategories, so the triangle has no nonzero finite summand. The R-module J is finite projective by regularity.

Form a two-arrow representation from U⊕J to H⊕J with maps

        [ x  0 ]     [ 0  j ]
    A = [ 0  1 ], B= [ y' 0 ].

Regard the first coordinates as degree zero and the second as degree one in Z/2. Then A has degree zero and B degree one. Graded representations with invertible A on the degree-one coordinates are equivalent to triangle representations: identify those two coordinates by A. Any graded direct summand also has invertible A in that coordinate. In particular the displayed object has no nonzero finite graded summand.

It also has no nonzero finite ungraded summand. For any ungraded pair F form its pull-up by putting a copy of each of its two spaces in each degree, with the first arrow preserving degree and the second reversing it. The pull-up of the forgetful image of a graded pair P is the direct sum of P and its degree shift: at each vertex split it according to the original grading relative to the new degree. If a nonzero finite pair splits off the underlying pair P, its nonzero finite pull-up therefore splits off the sum of the two shifts of P. An indecomposable finite graded summand X of this pull-up has local endomorphism ring. The split identity of X is the sum of the two composites factoring through the two shifts of P. At least one composite is invertible, making X a summand of the corresponding shift of P, a contradiction. This argument works in characteristic two as well.

Apply the ranked two-arrow theorem to the underlying pair. Both A and B are invertible over R, as each nonzero polynomial in the generic ratio is invertible. Hence j is an isomorphism, so T=0. The original pair x,y is now itself a finite-ranked Kronecker representation without a finite summand. It is a direct sum, over k, of copies of G=(k(h),k(h);1,h), extended by zero at t. [Two-arrow theorem](2026-12-04-211725-finite-rank-two-arrow-representations-in-the-derived-tensor.md)

## The restriction of the actual top Ext

A failing B supplies a nonzero finite-ranked C-module with no finite k-summand and with DB⊗ᴸ_B−=0 by the source and sink construction on the support of V. The preceding argument makes it a direct sum of copies of G, so DB⊗ᴸ_B G=0. Conversely such vanishing on the single nonzero G already gives failure since the derived Nakayama functor is an equivalence in the two-sided Gorenstein case. [Support witness](2026-12-04-211725-finite-rank-two-arrow-representations-in-the-derived-tensor.md)

Let H₀=C/Ce_tC be the ordinary core Kronecker algebra. The quotient module V₀=H₀⊗_B V is exactly the restriction of V to its two core fibres, since t is a sink in C. We give the hereditary calculation for this smaller quotient because it need not support all of V. Let N_i=Tor_i^B(DB,H₀). The bounded complex DB⊗ᴸ_B H₀ splits into its translated homology over hereditary H₀. The left regular H₀-module embeds in a finite sum of copies of G by taking the vectors 1,h for the two outgoing paths. Thus Hom_B(V,H₀)=0 by Hom_B(V,G)=0, and the final dual projective differential identifies this group with N₂. Each N_i has zero derived tensor over H₀ with G, and hence has a square generically invertible Kronecker pencil. Explicitly the usual two-arrow incidence map, evaluated on G, reduces by eliminating an identity summand to the pencil of the corresponding finite right Kronecker module, up to a choice of the two coordinates.

For each left H₀-module Y we now have

    Hom_H₀(V₀,Y)=Tor₂^B(DB,Y)=Tor₁^H₀(N₁,Y).

Dualizing a length-one projective presentation and applying Yoneda identifies V₀ with the left transpose of N₁. Its pencil too is square generically invertible. For details, Hom_(right H₀)(N₁,H₀)=0 since the right regular H₀ embeds in copies of the right generic and the pencil of N₁ is generically invertible. Dualizing its projective presentation thus gives a projective resolution of the transpose. Tensoring the latter with the right generic dual over k(h) of G is the k(h)-dual of the exact old incidence complex. This proves the asserted regularity of V₀. [Hereditary incidence and transpose calculation](2026-12-04-211725-finite-rank-two-arrow-representations-in-the-derived-tensor.md)

## Determination of the only possible left module

Write x,y,z for the arrow maps on V. The one-relation calculation shows that ker y≠0 and z≠0 in a failure, for otherwise Ext¹_C(V,Fac V)=0 and the torsion-class criterion applies. Rigidity gives ker z=im y. Also S_t embeds in the actual left regular B-module by the one-relation socle bound. Hence z must be onto, since otherwise V would surject onto S_t despite Hom_B(V,B)=0.

Since V₀ has a regular pencil, after a field extension there exists a scalar c such that x+cy is invertible. Identify the two core fibres by this arrow and let J=(x+cy)⁻¹y. The Fitting decomposition into the nilpotent and invertible parts of J is a direct decomposition of the full module: z kills the invertible part, by zy=0. An invertible part of positive size l would have fibres (l,l,0), zero second self-Ext by (2) of the one-relation note, and Euler form zero since its two-arrow contribution is l²+l²−2l². Its first self-Ext would therefore have dimension equal to its nonzero endomorphism space. This contradicts rigidity, which is preserved under scalar extension by finite projective resolutions. Thus J is nilpotent. In particular x=(x+cy)(1−cJ) was already invertible over the original field, and x⁻¹y was nilpotent over that field as well.

Identify by x over k. The map z is now the quotient onto coker y, up to the chosen isomorphism of T. Splitting the nilpotent y into Jordan blocks therefore decomposes V into modules

    E_l=(k^l,k^l,k; x=1,y=J_l,z the quotient onto coker J_l).

Each has endomorphism space k[J_l] of dimension l, zero second self-Ext by surjectivity of z, and Euler form l²+l²+1−2l²−l+l=1. Its first self-Ext has dimension l−1. Rigidity of each summand gives l=1. Thus V≅E^m as a left module. Since End_B(E)=End_C(E)=k, evaluation gives the displayed bimodule description with W=Hom_B(E,V), inheriting the right B-action from V. The stable transpose equivalence identifies the stable endomorphisms of the first syzygy of DB with End_B(V)ᵒᵖ because V*=0. This is a full matrix algebra over k.

The epimorphism Hom_B(S_t,B)→W follows from (3) of the one-relation note since ker y_V is precisely W as a right module, after choosing the source basis of E. For the assertion about S_t put M=E/S_t, the thin core module with x=1,y=0. The quotient E→M induces an isomorphism Hom_B(V,E)→Hom_B(V,M): each space of maps from one copy E is one-dimensional and the quotient is nonzero. For every finite left N the top projective row gives D Ext²_B(N,B)=Hom_B(V,N), naturally in N. Hence Ext²_B(M,B)→Ext²_B(E,B) is an isomorphism. The sequence of regular Ext for 0→S_t→E→M→0, together with Ext¹_B(E,B)=0, shows Ext¹_B(S_t,B)=0. Also Hom_B(V,S_t)=0 by surjectivity of z, so Ext²_B(S_t,B)=0. All higher degrees vanish by id(_B B)=2.

## Equality in the socle bound decides a fixed host

If V=E^m, the quotient M=E/S_t has zero regular Hom, and Tor₁^B(DB,M)=D Hom_B(S_t,B) by the regular grade of E. Its top Tor has dimension m by the top-row comparison with Hom_B(V,M). Thus the Euler characteristic on M is

    χ(DB⊗ᴸ_B M)=m−dim_k Hom_B(S_t,B).

It also equals the Euler characteristic calculated over k(h) on G, since the fibre dimensions of the two modules agree on each primitive projective. In a failure the latter complex is exact. The epimorphism of right B-modules Hom_B(S_t,B)→W is therefore an isomorphism. Applying the same Euler calculation to each primitive right injective gives equality in each individual column.

Conversely suppose V=E^m and dim_k Hom_B(S_t,B)=m. The same epimorphism, which requires no failure assumption, identifies W with Hom_B(S_t,B). Its dual as a right module is nonzero: a nonzero Hom_B(S_t,B) makes S_t torsionless, and evaluation S_t→S_t** is then an injection. Under two-sided regular dimension two, the multiplicity module W for a single stable brick type has right grade at least two, in particular zero dual. Indeed W is Ext²_(left B)(E,B). In the two-sided finite case the canonical semisimple-row theorem gives this right-grade statement for W as the ordinary bidual cokernel of the penultimate syzygy. Equivalently, apply its proof to a finite left module of projective dimension two, which exists under symmetry. The unique W is then a summand in the last regular Ext of that finite resolution and hence has zero right dual. This contradicts the isomorphism just obtained. It proves the displayed equivalence. [Simple Artinian top row](2026-12-04-210148-finite-projective-dimensions-on-the-finite-side-and-the-bidual-cokernels.md)

The ordinary seven-dimensional algebra C itself has finite global dimension two, canonical left module E, and unbounded filtration length in the torsion class generated by E. For it S_t is left projective and Hom_C(S_t,C)=e_t C has dimension three, corresponding to the paths ending at t, namely the idempotent, z and zx. The strict bound is 3>1 in this example. Any failing host needs at least two different primitive pd-two right injectives by the almost-complete tilting criterion, and equality must hold in all their socle columns and in the remaining columns. The existence of a host attaining equality remains open.
