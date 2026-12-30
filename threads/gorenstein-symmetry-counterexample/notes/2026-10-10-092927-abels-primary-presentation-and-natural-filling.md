# The primary Abels presentation and the natural relation filling

Date: 2026-10-10T09:29:27+09:00
Agent: /root/abels_tor.
Status: proved/literature for the displayed presentation of the positive
Abels matrix group; proved/agent for the quotient presentation and filling
calculations. No independent audit or owner check.

## Primary source

Herbert Abels, *An example of a finitely presented solvable group*, in
C. T. C. Wall (ed.), Homological Group Theory, London Mathematical Society
Lecture Note Series36, Cambridge University Press,1979, pp.205–211.
The exact five-generator/thirteen-relation presentation is on printed
pp.206–207; its proof continues through pp.208–210.

The local original is the owner's Benson book:
`[local literature archive: w/wall_ctc/homological-group-theory.pdf]`.
Printed p.205 is PDF page216, and printed p.207 is PDF page218.
The original was not modified. The chapter was extracted with

    uv run python tools/prepare_reference.py \
      '[local literature archive: w/wall_ctc/homological-group-theory.pdf]' \
      --slug abels-1979-presentation --pages 214-222 --mode auto

Derivatives are
`references/derived/text/abels-1979-presentation.txt` and its matching
`.metadata.json`. The load-bearing presentation and conventions were visually
checked on rendered PDF pages217,218,219. Images are in
`references/derived/pages/abels-1979-presentation/`.

Discovery used S. McGlashan's2002 Glasgow thesis appendix, but its extracted
formulas were garbled and are NOT the load-bearing source. Its downloaded
PDF is scratch `mcglashan-2002.pdf`; the non-load-bearing derivative is
`references/derived/text/mcglashan-2002-abels-appendix.txt` and metadata.
The thesis URL is https://theses.gla.ac.uk/6190/1/2002McGlashanPhD.pdf .

## Presentation in the campaign's notation

Write [x,y]=x^-1 y^-1 x y. Set

    a=I+E12, b=I+E23, c=I+E34,
    s=diag(1,2,1,1), t=diag(1,1,2,1),
    d=[a,b], f=[b,c].

Abels defines the auxiliary names e13,e24 with an inverse sign. Replacing
those names by their inverses does not change any of the five commutation
relations in which they occur. With the above d,f convention, the exact
presentation has generators a,b,c,s,t and relations

    r1  =[s,t]=1,
    r2  =[a,c]=1,
    r3  =[d,a]=1,
    r4  =[d,b]=1,
    r5  =[f,b]=1,
    r6  =[f,c]=1,
    r7  =[d,f]=1,
    r8  =s^-1 a s a^-2=1,
    r9  =[a,t]=1,
    r10 =s b s^-1 b^-2=1,
    r11 =t^-1 b t b^-2=1,
    r12 =[c,s]=1,
    r13 =t c t^-1 c^-2=1.

This presents the positive-diagonal A4(Z[1/2]) in claim73. The central
integral E14 generator is [d,c], up to a harmless inverse under the original
source's auxiliary naming. Therefore adding

    r14=[d,c]=1

presents the campaign group G=A4(Z[1/2])/<I+E14>.

The presentation is being sourced from Abels's actual theorem and proof;
it has not been inferred merely by checking the displayed matrices.

## The natural filling of psi

Conjugation by diag(2,1,1,1) induces

    psi(a)=a^2,
    psi(b)=b, psi(c)=c, psi(s)=s, psi(t)=t.

There is a natural finite relator filling using elementary commutator and
power identities. Its augmented relation-cell coefficient matrix is diagonal,
in the order r1,...,r14, with entries

    1,2,4,2,1,1,2,2,2,1,1,1,1,2.

For example [a^2,b]=d^a d, with d^a=a^-1 d a=d r3. The images of r3,r4,r7,r14
therefore reduce, respectively, using r3 alone; r3,r4; r3,r7; and r3,r14.
In the centralization of the relevant relators their total exponent vectors
are respectively4r3,2r4,2r7,2r14. Contributions from commutators with r3
have total r3 exponent zero. Likewise [a^2,c] has exponent2r2,
[a^2,t] has exponent2r9, and s^-1 a^2 s a^-4 has exponent2r8.
All other relators are fixed literally.

Thus the finite rational augmented cellular map is invertible. The correct
encoder comparison also retains inverse-generator relation cells and the
quadraticization cells; those are handled by the derived-presentation model
in the companion stabilization note. This cellular calculation is not being
silently substituted for the complete finite-host counit.

## Why the first 1+a obstruction is choice-dependent

After quotienting by b=c=1, the source becomes

    S=Q<a,s,t | s^-1 a s=a^2, [a,t]=[s,t]=1>
      =Q BS(1,2) tensor_Q Q[t,t^-1].

All central kernels N_n map trivially to this quotient, so every e_n maps
to1. The r7 relation has zero Fox differential here. For the natural filling,
its diagonal coefficient is1+a or its conjugate/inverse convention variant,
and no other filling uses r7. Such a factor is not invertible in S: the
Laurent-polynomial subgroup algebra Q[a,a^-1] already makes1+a a nonunit,
and the skew Laurent description of Q BS(1,2) preserves that conclusion.
Consequently the natural r7 cell can produce a genuine obstruction for that
specific enhanced lift.

It does NOT obstruct every lift. Once r14 has been added, r7 is redundant:
r4 and r14 say d commutes with b and c, hence with f=[b,c]. There is therefore
a global closed relation word whose r7 coefficient is1. Its multiple can
change the r7 coefficient of the lifted psi arbitrarily. Alternatively,
r7 may be omitted from this presentation of G. This is precisely why one
must retain and choose the actual relation homotopies.

The [finite stabilization construction](2026-10-10-092927-finite-relation-stabilization-clears-the-retained-tor-comparison.md) uses this freedom systematically: finitely many
redundant cells and closed relation-word corrections give an invertible FULL
retained comparison, with no claim about the full finite-host counit.

No new computational data were produced.

## Canonical implications

This supplies a primary explicit presentation for claim73 and records the relation-choice freedom used in claim76. The natural filling calculation is not a full finite-host counit certificate.
