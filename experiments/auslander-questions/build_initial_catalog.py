"""Initial 2026-09-07 catalog seed. Do not rerun over later dossier updates."""
from collections import Counter
from datetime import datetime
import json
from pathlib import Path

ROOT=Path('threads/auslander-questions')
NOW=datetime.now().astimezone().isoformat(timespec='seconds')
corpus=json.loads((ROOT/'CORPUS.json').read_text())
files={r['id']:r for r in corpus['files']}
records=[]

def add(title,source,locator,statement,status,assessment,related=''):
    records.append(dict(id=f'AUS-{len(records)+1:03}',title=title,source=source,
        locator=locator,statement=statement,status=status,assessment=assessment,related=related))

add('Finiteness of representation dimension','AUS-F093','PDF pp. 55–56',
    'Is the representation dimension of every Artin algebra finite?',
    'Resolved: proved/literature','Iyama proves the stronger quasi-hereditary completion theorem for every finite module over every Artin algebra; see IY in SOURCES.md.')
add('Representation dimension under arbitrary quotients','AUS-F093','PDF p. 56, question 1',
    'For every two-sided ideal I of an Artin algebra A, is repdim(A/I) ≤ repdim(A)?',
    'Resolved: refuted/literature','Already the square-zero example in AUS-003 refutes this. See OP and RI in SOURCES.md.')
add('Representation dimension under square-zero quotients','AUS-F093','PDF p. 56, question 2',
    'Does repdim(A/I) ≤ repdim(A) hold whenever I²=0?',
    'Resolved: refuted/literature','Take the hereditary three-vertex quiver with three arrows on each of two successive edges and quotient by the commutativity relations. Its representation dimension is 3; the Beilinson quotient has representation dimension 4. All relations have length two and there are no paths of length four, so I²=0. Oppermann Example 7.3 and Example A.8 give the quotient value; Ringel explicitly records this counterexample.')
add('Finiteness descending to quotients','AUS-F093','PDF p. 56, questions 3–4',
    'Does finite repdim(A) imply finite repdim(A/I), for arbitrary I and, separately, for I²=0?',
    'Resolved: proved/literature','Both clauses follow from Iyama’s theorem for all Artin algebras, independently of the hypothesis on A.')
add('Removing the last radical layer','AUS-F093','PDF p. 58, first remark; convention on PDF p. 55',
    'If J=rad A has nilpotency index n, does repdim(A) ≤ 1+repdim(A/J^(n−1)) hold? The source assigns representation dimension 1 to semisimple algebras.',
    'Literal defect; substantive version unsettled here','As written, the formula fails for the Kronecker algebra: J²=0, repdim(A)=3 and repdim(A/J)=1. The meaningful version repdim(A) ≤ max(3,1+repdim(A/J^(n−1))) is separately retained as a research question, not declared resolved. Ringel’s 2008 problem list states this corrected normalization. Xi Theorem 4.1 gives a result with an additional condition on injectives. See the audit note.')
add('Representation dimension versus global dimension','AUS-F093','PDF p. 58, final remarks (a)',
    'Does repdim(A) ≤ gldim(A)+2 hold for every Artin algebra A?',
    'Partial; no general settlement checked','The hereditary case is proved in the source. Xi Theorem 5.1 proves the inequality for finite-dimensional algebras when Fac(DA) has finite representation type and Hom(X,M)=0 for X in Fac(DA) and indecomposable M outside it. These are additional hypotheses, not a general solution.')
add('Representation dimensions greater than three','AUS-F093','PDF pp. 58–59',
    'Can an Artin algebra have representation dimension greater than 3? What values can occur?',
    'Resolved: proved/literature','Rouquier proves repdim(∧k^n)=n+1 for every field k and n≥2. Thus every integer at least 3 occurs, and the source’s universal ≤3 possibility is false. With the source normalization, 1 and 2 are supplied by semisimple and nonsemisimple representation-finite algebras.')
add('Representation equivalence and representation dimension','AUS-F093','PDF p. 62, remark (a); definition on PDF pp. 21–22',
    'If mod A and mod B are joined by a finite zigzag of full dense additive functors reflecting isomorphisms (the source’s representation equivalences), must repdim(A)=repdim(B)?',
    'Resolved: refuted by agent corollary','No over C: the Kronecker algebra and the exterior algebra on three generators have representation-equivalent module categories in this sense, but representation dimensions 3 and 4. Claim 1 gives the precise semisimplification argument. Dugas’s positive stable-equivalence theorem answers a different statement.')
add('Representation dimension for additive categories','AUS-F093','PDF p. 62, remark (b)',
    'Extend representation dimension to skeletally small additive R-categories with finitely generated R-modules of morphisms, where R is commutative Artinian.',
    'Open-ended; substantial later framework','Rouquier gives a categorical definition for abelian categories, and subsequent recollement literature treats abelian Krull–Schmidt categories. This does not certify a unique extension with all desired properties for every additive category in the source’s scope. See RO and PS.')
add('Representation dimension of corners','AUS-F093','PDF p. 69, question (a)',
    'How are repdim(A) and repdim(End_A M) related? In particular, is repdim(End_A M) ≤ repdim(A) when M is projective or injective?',
    'Partial; no general settlement checked','The representation-finite case is proved in the source. Ringel’s 2008 list retains the idempotent-corner inequality as an open question. The projective and injective cases correspond by Artin duality and repdim(A)=repdim(A^op); see RI and PS for later approaches.')
add('Representation dimensions of triangular matrix rings','AUS-F093','PDF p. 69, question (b)',
    'Determine which values of repdim(T₂(A)) occur relative to repdim(A), where T₂(A) is the ring of two-by-two triangular matrices over A.',
    'Open-ended; partial bounds','The source reports the Fossum–Griffith–Reiten bound repdim(T₂(A)) ≤ repdim(A)+2. Yin–Zhang prove ≤3 for hereditary Dynkin algebras and 3≤repdim(T₂(A))≤4 for representation-infinite hereditary algebras over an algebraically closed field. This is not an arbitrary-Artin-algebra classification. See YZ.')
add('Triangular matrices over Z/pⁿ','AUS-F093','PDF pp. 69–70, question (b)',
    'For a prime p and n≥4, is repdim(T₂(Z/pⁿZ)) equal to 3 or 4?',
    'Historical question; current status not certified','The source establishes the two-value boundary, and Ringel repeats the question in 2008. The checked Yin–Zhang theorem concerns algebras over algebraically closed fields and cannot settle this mixed-characteristic Artin-ring question.')
add('Representation dimension of Auslander algebras','AUS-F093','PDF p. 70, question (c)',
    'If A is representation-finite and M is the sum of one copy of each indecomposable A-module, determine repdim(End_A M).',
    'Open-ended; current classification not certified','The source identifies when this endomorphism algebra is representation-finite, through T₂(A). General representation dimension beyond that case is a separate problem.')
add('Auslander algebra versus triangular matrix algebra','AUS-F093','PDF p. 70, question (c)',
    'For representation-finite A and an additive generator M of mod A, is repdim(End_A M)=repdim(T₂(A))?',
    'Historical question; current status not certified','The source proves equality in the finite-representation-type case. Finiteness of both numerical invariants is insufficient to prove their equality.')
add('Finite representation type of T₂(A)','AUS-F093','PDF p. 70, question (d); AUS-F039, PDF pp. 1–2 and §3',
    'Characterize representation-finite Artin algebras A for which T₂(A) is representation-finite.',
    'Open-ended; source subclass classification','Auslander–Reiten 1976 give necessary and sufficient conditions for hereditary split algebras with radical square zero, and broader sufficient conditions. Their introduction explicitly leaves even the general split radical-square-zero case incomplete. Later full-scope classification has not been certified in this audit.')
add('A radical-square-zero obstruction for T₂','AUS-F093','PDF p. 70, final part of (d); AUS-F039, §3',
    'Is there a representation-finite Artin algebra A with (rad A)²=0 for which T₂(A) is representation-infinite?',
    'Resolved: affirmative in later source','Auslander–Reiten 1976, Theorem 3.2 and its necessity argument, supply such hereditary split examples. For example, orient D₄ with all three arrows leaving the central vertex: T₂(kD₄) has a quotient given by the four-leaf affine D₄ quiver. See the audit note for this explicit reading of the obstruction.')
add('Uniform iteration of triangular matrices','AUS-F093','PDF p. 70, question (e)',
    'Does repeated application of T₂ eventually give representation-infinite type for every nonzero Artin ring? Can the number of iterations be bounded independently of the ring?',
    'Resolved: proved/literature','Auslander–Reiten 1976, Theorem 3.4: three iterations suffice for every nonzero Artin ring, and two do not suffice uniformly since T₂²(k) is representation-finite for a field k.')
add('Auslander–Gorenstein conjecture','AUS-F036','PDF p. 2 and p. 25',
    'If an Artin algebra A is k-Gorenstein for every k (pd I^i≤i in the minimal injective resolution of the regular module), must A be Iwanaga–Gorenstein?',
    'Open at existing catalog scope','This is the existing Auslander–Gorenstein node, not an additional independent target. The general conjecture remains open in its owning dossiers.', 'FD Atlas FDA23-019; homological-implications Claims 1 and 7')
add('Generalized Nakayama conjecture','AUS-F038','PDF pp. 1–2',
    'Does every indecomposable injective module occur as a summand of a term of the minimal injective resolution of the regular module of an Artin algebra?',
    'Open at existing catalog scope','The universal equivalence with ARC and the scope-sensitive homological implications are already source-checked in the homological thread.', 'ARS C11; homological-implications Claim 4')
add('Auslander–Reiten conjecture','AUS-F038','PDF p. 2; also AUS-F034, PDF p. 35 and AUS-F012, PDF pp. 11–12',
    'If a finite A-module M satisfies Ext^i_A(M,M⊕A)=0 for every i>0, must M be projective? Equivalently, must a self-orthogonal finite generator be projective?',
    'Open at existing catalog scope','The Artin-algebra conjecture remains open. AUS-F012 also formulates it for finite algebras over complete commutative local rings; do not silently replace one scope by the other.', 'ARS C12; homological-implications Claims 4–6')
add('Gorenstein symmetry','AUS-F034','PDF p. 40',
    'For an Artin algebra A, does finite injective dimension of the left regular module imply finite injective dimension of the right regular module?',
    'Open; disputed later proof already audited','The existing Atlas dossier records the flaw in a July 2026 claimed proof. No upgrade follows from importing the original question.', 'FD Atlas FDA23-018; ARS C13; homological-implications')
add('Little finitistic dimension','AUS-F034','PDF pp. 19–20 and 40; AUS-F069, §6',
    'For every Artin algebra A, is the supremum of pd_A M over finitely generated modules M of finite projective dimension finite?',
    'Open at existing catalog scope','This is the little finitistic-dimension conjecture, also discussed by Auslander and collaborators; it is not attributed here as a conjecture originated by Auslander.', 'ARS C8; homological-implications Claim 1')
add('Nakayama conjecture','AUS-F038','PDF p. 1; AUS-F012, PDF p. 11',
    'If every term of the minimal injective resolution of the regular module of an Artin algebra is projective, is the algebra self-injective?',
    'Open at existing catalog scope','Retained as a classical conjecture discussed in an Auslander-authored paper, with its existing implication ownership.', 'ARS C10; homological-implications Claims 1 and 27')
add('Auslander’s bounded Ext-vanishing conjecture','Later attribution: JS','Jorgensen–Şega, arXiv math/0306001v2, source lines 129–167',
    'For each finite module M over an Artin algebra A, does an integer b_M exist such that, for every finite N, eventual vanishing of Ext^i_A(M,N) implies its vanishing for every i≥b_M?',
    'Resolved: refuted/literature','Jorgensen–Şega construct commutative finite-dimensional self-injective Koszul counterexamples over any field not algebraic over a finite field, including C. For a fixed M, modules N_q have nonzero Ext precisely in degrees 0,q−1,q. Their attribution points to Selected Works p. 795; an original question statement was not located in the imported Benson works. This is distinct from the Auslander–Gorenstein condition.')
add('Rank bound for self-orthogonal modules','AUS-F034','PDF p. 35',
    'Must the number ν(T) of nonisomorphic indecomposable summands of a self-orthogonal finite A-module T be at most the number ν(A) of simple A-modules? What if id T is finite?',
    'Open at existing catalog scope','The source explicitly separates the unrestricted and finite-injective-dimension cases. These are the dual forms of the Atlas self-orthogonal and pretilting rank-bound questions. The full-rank completion refutation in AUS-029 does not refute the rank bound.', 'FD Atlas FDA23-048 and FDA23-049')
add('Rank of general cotilting modules','AUS-F034','PDF pp. 34–35',
    'For a self-orthogonal T with C=^⊥T contravariantly finite and add T=C∩C^⊥, must ν(T)=ν(A)? Here both perpendiculars mean vanishing of all positive Ext groups.',
    'Open branch; finite-type cases known','These are the source’s general cotilting modules, now called AR cotilting modules. Finite injective dimension is not assumed. Enomoto’s finite-perpendicular-category theorem proves rank equality under that extra finiteness condition; the general rank problem belongs to the existing maximal-self-orthogonal/Proj=Inj branch.', 'homological-implications Claims 19–21; Enomoto arXiv 2301.13498v2')
add('Perpendiculars of summands of general cotilting modules','AUS-F034','PDF p. 35, first question paragraph',
    'If T is a direct summand of a general cotilting module in the sense of AUS-026, is ^⊥T contravariantly finite?',
    'Historical question; current status not certified','The source proves a completion criterion in the other direction when id T is finite. It asks this converse even with a known general cotilting completion. Neither ordinary Wakamatsu tilting nor the PWT-versus-AR separation alone answers it.')
add('Finite Ext-injectives in a perpendicular category','AUS-F034','PDF p. 35',
    'If T is self-orthogonal and ^⊥T is contravariantly finite, does ^⊥T have only finitely many isomorphism classes of indecomposable Ext-injective objects?',
    'Historical question; current status not certified','The finite-injective-dimension situation has the source’s cotilting completion theorem. For arbitrary T, no full-scope theorem or counterexample was certified in this audit.')
add('Full rank and finite injective dimension imply cotilting','AUS-F034','PDF p. 40',
    'If T is self-orthogonal, id T<∞, and ν(T)=ν(A), must T be a cotilting module?',
    'Resolved: refuted/literature','Dualizing Chang–Tang’s faithful full-rank pretilting counterexample gives a counterexample over C. The exact source and proof checks are owned by the existing Atlas and homological dossiers; finite-dimensional field scope suffices to refute the Artin-algebra assertion.', 'FD Atlas FDA23-054; homological-implications Claim 67')
add('Contravariant finiteness of modules of finite projective dimension','AUS-F034','PDF pp. 2 and 19; AUS-F035, PDF p. 32',
    'Characterize Artin algebras A for which P^∞(A), the category of finite modules of finite projective dimension, is contravariantly finite.',
    'Open-ended; proper classes and failures known','The source proves finite finitistic dimension under this assumption and gives approximation-theoretic structure. It also explicitly distinguishes the condition from a property of all Artin algebras. The characterization problem is retained without claiming it is equivalent to FDC.')
add('The left perpendicular to modules of projective dimension at most one','AUS-F034','PDF p. 22, after Proposition 4.4',
    'Describe the finite modules X such that Ext¹_A(X,Y)=0 for every finite module Y with pd Y≤1.',
    'Open-ended; current full description not certified','The source gives a filtration description of the opposite perpendicular and explicitly asks for this left perpendicular. Do not swap the two Ext variables.')
add('Relative finitistic dimension','AUS-F069','PDF pp. 44–46, §6 and Proposition 6.1',
    'In Auslander–Solberg relative homology, is the relative finitistic projective dimension finite for each subfunctor F of Ext¹ with P(F) of finite type (and enough F-projectives and F-injectives as in §6)?',
    'Equivalent-strength; not resolved','The source relates the universal relative assertion to the ordinary finitistic-dimension conjecture through endomorphism algebras. The relative exact structure and the finite-type hypothesis on P(F) are part of the statement; no fixed-algebra equivalence is asserted here.')
add('Approximations over infinity-Gorenstein algebras','AUS-F036','PDF p. 25, final paragraph',
    'If A is k-Gorenstein for all k, is P^∞(A) contravariantly finite?',
    'Equivalent-strength boundary in source','By the source’s Proposition 5.8 and the discussion following it, this is equivalent, in the stated algebra class, to finiteness of the little finitistic dimension. It does not resolve the Auslander–Gorenstein conjecture.')
add('Almost split sequences in P^∞','AUS-F036','PDF p. 25, final sentence',
    'For every Artin algebra A and every indecomposable nonprojective M in P^∞(A), is there an almost split sequence in P^∞(A) ending in M?',
    'Historical question; current status not certified','The source obtains almost split sequences in categories of bounded projective dimension in its k-Gorenstein range. Its final sentence asks about arbitrary Artin algebras and the unbounded union P^∞. The first statement does not settle the second.')
add('Exhausting relative projectives by approximating the regular module','AUS-F035','PDF p. 36, paragraph before Proposition 4.9',
    'Let Y be covariantly finite and coresolving in mod A. In the sequence 0→A→T⁰→T¹→… obtained by successive minimal left Y-approximations, does every indecomposable Ext-projective of Y occur as a summand of some T^i?',
    'Historical question; current status not certified','Proposition 4.9 proves that all T^i are Ext-projective. The source explicitly says it does not know whether this procedure obtains all of them. This is not the tautological assertion that the displayed terms are Ext-projective.')
add('Finiteness of relative projectives and injectives','AUS-F062','PDF p. 10, problem (a)',
    'If C⊆mod A is extension-closed and functorially finite, are there only finitely many indecomposable Ext-projective objects and only finitely many indecomposable Ext-injective objects of C?',
    'Historical question; current status not certified','Both finiteness assertions are retained separately from existence of almost split sequences and existence of enough relative projectives/injectives. No general finiteness theorem was certified here.')
add('Equality of the numbers of relative projectives and injectives','AUS-F062','PDF p. 10, problem (a), final clause',
    'For an extension-closed functorially finite C⊆mod A, if its sets of indecomposable Ext-projectives and Ext-injectives are finite, must they have the same cardinality?',
    'Open branch; finite-type case known','Enomoto proves equality for extension-closed categories with finitely many indecomposable objects, a stronger finiteness assumption. His general Proj=Inj formulation is related, but exact existence and scope conditions must be matched before transporting an implication.', 'homological-implications Claim 19; Enomoto arXiv 2301.13498v2, source lines 704–733 and 1021–1035')
add('Constructing relative Auslander–Reiten translation','AUS-F062','PDF p. 10, problem (b)',
    'For extension-closed functorially finite C⊆mod A, construct the left endpoint from the right endpoint, and conversely, of an almost split sequence in C by a method analogous to DTr and TrD.',
    'Open-ended; relative homology supplies later methods','Auslander–Solberg’s imported relative-homology trilogy and later relative AR duality provide approaches. This audit does not certify a single formula in the full scope of this source request; an exact structural theorem should be selected before an attack.')
add('A converse for images of adjoint functors','AUS-F035','PDF p. 7, remark after Corollary 1.4',
    'For an adjunction F:C→D, G:D→C with F left adjoint, does G(Im F)=Im G imply that the inclusion Im F→D has a right adjoint? Images are full essential-image subcategories.',
    'Historical question; current status not certified','The source proves the implication from existence of the right adjoint to the image equality. This converse is a categorical problem, with no Artin-algebra hypothesis added.')

add('A module outside short chains and its composition factors','AUS-F037','PDF p. 16',
    'Let M,N be indecomposable finite modules over an Artin algebra with the same composition factors, including multiplicities. If there is no short chain X→M→τX of nonzero maps with X indecomposable, must M≅N?',
    'Partial; full-scope status not certified','Reiten–Skowroński–Smalø 1993, Proposition 2.1 and Corollary 2.2, prove uniqueness with extra hypotheses, including representation-finite A. Their displayed corollary does not remove all hypotheses on N in the arbitrary case. Later citations claiming a stronger statement require a precise theorem check. See RSS.')
add('Modules which do not start short chains','AUS-F037','PDF p. 16',
    'If neither indecomposable M nor indecomposable N is the start X of a short chain X→Y→τX, and [M]=[N] in K₀(mod A), must M≅N?',
    'Historical question; current status not certified','The source gives a counterexample when the condition is imposed on only one of M,N. That counterexample does not answer this two-module version.')
add('Hom-length functions determined by composition factors','AUS-F037','PDF p. 16, last paragraph',
    'Suppose M,N are indecomposable and both functions X↦length_R Hom_A(M,X) and X↦length_R Hom_A(N,X), on indecomposable X, depend only on [X] in K₀(mod A). Does [M]=[N] imply M≅N? Here R is the Artin base.',
    'Historical question; current status not certified','The source proves that not starting a short chain implies the stated property of the Hom-length function. It asks the weaker hypothesis independently.')
add('A nonprojective tau-rigid module and its composition factors','AUS-F037','PDF p. 17, first paragraph',
    'If M is indecomposable nonprojective and Hom_A(M,τM)=0, must every indecomposable N with [N]=[M] be isomorphic to M?',
    'Historical question; current status not certified','Ordinary Hom is essential: the preceding source sentence already refutes the stable-Hom variant. The question compares M with arbitrary indecomposable N, not just tau-rigid N. Yurikusa’s results for particular surface Jacobian algebras concern comparison within tau-rigid modules; their projective ambiguities do not refute this nonprojective assertion. See YU.', 'brick-conjectures: dimension-vector and rigidity questions; no preprojective-algebra-specific allocation')
add('Global tau-rigidity of nonprojectives and composition factors','AUS-F037','PDF p. 17, first paragraph',
    'If every indecomposable nonprojective A-module M satisfies Hom_A(M,τM)=0, are indecomposable nonprojective modules uniquely determined, among themselves, by their composition factors?',
    'Historical question; current status not certified','The source separates this algebra-wide hypothesis from the local one in AUS-043. Counterexamples involving projective modules alone cannot settle it.')
add('Four middle summands in finite representation type','AUS-F056','PDF p. 27; definitions on PDF pp. 1–2',
    'For a representation-finite Artin algebra A, does every almost split sequence have at most four indecomposable middle summands, counted with multiplicity?',
    'Later theorem identified; full Artin scope not certified here','This is the source’s conjecture α(A)≤4. The Bautista–Brenner theorem is the relevant later literature. This initial audit has not checked its exact base-ring hypotheses against the full Artin-algebra question, so this entry is not promoted to proved/literature.')
add('Three nonprojective middle summands in finite type','AUS-F056','PDF p. 27; definitions on PDF pp. 1–2',
    'For a representation-finite Artin algebra A, are there at most three nonprojective indecomposable middle summands in every almost split sequence, and likewise over A^op?',
    'Later theorem identified; full Artin scope not certified here','This is β(A)≤3; multiplicities count. The strengthened Bautista–Brenner bound, with a projective-injective summand when four summands occur, is the relevant lead. The exact Artin-base scope remains to be checked.')
add('A local consequence of the bound alpha at most two','AUS-F056','PDF p. 32',
    'Assume α(A)≤2, where α counts all indecomposable middle summands in almost split sequences. For indecomposable projective P and a direct summand U of rad P, must α(P/U)≤1 whenever P/U is nonprojective?',
    'Historical question; current status not certified','The source asks this without representation-finiteness and gives positive examples. It also asks whether finite type can be removed from its Theorem 4.6; that broader formulation is retained in READING-AUDIT.md until all structural hypotheses are transcribed.')
add('Stable equivalence and the number of nonprojective simples','AUS-F056','PDF p. 37; also AUS-F047 and ARS C5',
    'Do stably equivalent Artin algebras have the same number of isomorphism classes of nonprojective simple modules?',
    'Open at existing catalog scope','The dedicated stable-simple-rank thread owns the ongoing full-resolution campaign and its source audit. This import creates a cross-reference, not a new allocation or a resumption.', 'ARS C5; stable-simple-rank')
add('Irreducible paths from projectives','AUS-F046','PDF p. 15, final paragraph before §3',
    'If every indecomposable finite A-module can be reached from an indecomposable projective by a finite path of irreducible maps, must the Artin algebra A be representation-finite?',
    'Historical question; current status not certified','The question does not assume that the composite along the path is nonzero. The preceding finite-type result uses a nonzero composite; adding that premise would change the target.')
add('Preprojective or preinjective exhausts the indecomposables','AUS-F065','PDF p. 20',
    'If every indecomposable finite module over an Artin algebra is preprojective or preinjective in the Auslander–Smalø partition sense, must the algebra be representation-finite?',
    'Historical question; current status not certified','Here preprojective means belonging to a finite layer P_i of the recursively defined preprojective partition; preinjective is the dual notion. It does not mean merely belonging to a component containing projectives in the Auslander–Reiten quiver.')
add('Irreducible maps and strongly preprojective modules','AUS-F066','PDF pp. 60–61, converse question after Theorem 10.8',
    'If there is no irreducible map from a preprojective indecomposable to an indecomposable in the residual class P_∞, is every preprojective module strongly preprojective? Strongly preprojective means that M_∞=∩_{i<∞} tr_{P_i}(M) is contained in rad M.',
    'Historical question; current status not certified','Theorem 10.8 proves the opposite implication. Here tr_{P_i}(M) is the sum of images of maps from objects in the finite partition layer P_i to M; see the definition on PDF p. 56. The source also asks for a classification of algebras where all preprojectives are strongly preprojective; that classification is grouped here.')
add('Equal lengths of preprojective and preinjective partitions','AUS-F071','PDF p. 25',
    'Characterize representation-finite Artin algebras whose preprojective and preinjective partitions have equally many nonempty layers.',
    'Open-ended; failures of universal equality known in source','The source already reports Riedtmann’s examples with unequal lengths and Zacharia’s positive theorem for algebras stably equivalent to hereditary algebras. The classification request survives those examples.')
add('Triangular matrices when all indecomposables are projective, injective or simple','AUS-F039','PDF p. 5',
    'If every indecomposable finite module over an Artin algebra A is projective, injective or simple, must T₂(A) be representation-finite?',
    'Historical question; current status not certified','The source distinguishes this question from its stronger sufficient conditions involving uniserial projectives and injectives. Those conditions must not be dropped when citing its theorem.')
add('Stable invariance of finite type for triangular matrices','AUS-F039','PDF p. 5',
    'If Artin algebras A and B are stably equivalent, is T₂(A) representation-finite if and only if T₂(B) is representation-finite?',
    'Historical question; current status not certified','Stable invariance of representation dimension of A and B does not by itself give a stable equivalence between T₂(A) and T₂(B).')
add('Semisimplicity of Ext with a simple second argument','AUS-F040','PDF p. 26, final question',
    'Characterize Artin algebras A for which Ext¹_A(C,S) is semisimple as an End_A(C)-module for every indecomposable finite C and every simple S.',
    'Open-ended; current classification not certified','The endomorphism-ring action is the one induced contravariantly in C. Opposite-ring conventions do not change the semisimplicity assertion.')
add('Localizing subcategories described by a finite module','AUS-F094','PDF p. 31, note following Proposition 7.3',
    'Characterize rings Γ for which every localizing subcategory L of Mod Γ has the form {X | Hom_Γ(P,X)=0} for some finitely generated Γ-module P.',
    'Open-ended; source subclass theorem','Proposition 7.3 supplies finitely generated projective choices for semiprimary rings. The literal question only requires P finitely generated; adding projectivity would strengthen it.')
add('Minimal Wedderburn projectives','AUS-F094','PDF pp. 36–37, questions following the definition of Z(Γ)',
    'Characterize rings Γ for which Z(Γ)={X | Hom_Γ(X,I⁰Γ⊕I¹Γ)=0} equals {X | Hom_Γ(P,X)=0} for some finitely generated projective P. Here I⁰Γ,I¹Γ begin the minimal injective resolution of Γ.',
    'Open-ended; universal existence refuted in source','The source gives regular local rings of dimension at least two as negative examples and semiprimary and hereditary Noetherian rings as positive classes. The surviving request is the characterization, not universal existence.')
add('Abstract characterization of radical-layer endomorphism algebras','AUS-F094','PDF p. 41, paragraph after Proposition 10.3',
    'Characterize abstractly the rings End_A(G)^op, where A is an Artin algebra, J=rad A has nilpotency index n, and G=⊕_{i=1}^n A/J^i, allowing Morita equivalence.',
    'Open-ended; later ADR literature needs exact matching','These are the radical-layer endomorphism algebras associated with the Auslander–Dlab–Ringel construction. Later quasi-hereditary characterizations are research leads; no exact converse in the unrestricted Artin-base scope was verified here.')
add('Almost split relations and finite lattice type','AUS-F026','PDF p. 13, converse question after Proposition 2.2',
    'Let R be a complete regular local ring and A an R-order regular outside the closed point. If the kernel of K₀^split(L(A))→K₀(mod A) is generated by [L₂]−[L₁]+[L₀] from almost split sequences 0→L₂→L₁→L₀→0 of A-lattices, must A have finite lattice type?',
    'Partial; full-scope status not certified','L(A) consists of finite A-modules projective over R. Proposition 2.2 proves the forward implication from finite lattice type; Proposition 2.3 proves the converse with an additional injectivity hypothesis on a functor-category K₀ map, including the Artin and finite-global-dimension cases. Later work on AR relations should be matched to this order setting.')
add('Classification of finite Cohen–Macaulay type','AUS-F098','PDF p. 3',
    'Classify complete Cohen–Macaulay local rings k[[x₁,…,x_n]]/I of finite Cohen–Macaulay representation type, with k algebraically closed.',
    'Open-ended; major source subclass classifications','The ICM account discusses the hypersurface classification with its characteristic restriction and quotient-singularity results in dimension two. Those do not exhaust arbitrary complete Cohen–Macaulay local rings, dimensions and characteristics; a current classification audit remains necessary.')
add('Injectivity of the Brauer map to the fraction field','AUS-F014','PDF p. 22, remark after Theorem 7.2',
    'Characterize integral domains R for which Br(R)→Br(Frac R) is injective.',
    'Open-ended; regular case proved in source','Theorem 7.2 already proves injectivity for regular domains in every dimension. The same page gives a singular-domain counterexample. This is not a remaining question about injectivity for regular domains.')
add('Removing the dimension restriction in Brauer purity','AUS-F014','PDF p. 23, question after Proposition 7.4',
    'For every regular Noetherian domain R with fraction field K, is Br(R)=∩_{ht p=1} Br(R_p) inside Br(K), without the source restriction dim R≤2?',
    'Resolved: proved/literature','Česnavičius proves the corresponding theorem for regular integral Noetherian schemes and explicitly identifies its affine case with Auslander–Goldman’s question. The source’s terminology “minimal prime” here means height-one prime, not a minimal prime of Spec R in modern terminology. See CE.')
add('Projective maximal orders over regular local rings','AUS-F013','PDF p. 20, paragraph before the appendix',
    'If R is a regular local ring of dimension at least three with fraction field K, does every central simple K-algebra contain a maximal R-order that is projective as an R-module?',
    'Historical question; current local status not certified','The source already supplies nonprojective maximal orders, which do not exclude the existence of another projective one. Global regular-affine examples concerning Azumaya maximal orders do not automatically answer this local, R-projective formulation.')
add('The highest-Tor depth formula without extra hypotheses','AUS-F084','PDF p. 4, remark after Corollary 1.3',
    'Let R be commutative Noetherian local, M,N nonzero finite R-modules with pd M<∞, and q=max{i | Tor_i^R(M,N)≠0}. Must depth N=depth Tor_q^R(M,N)+pd M−q?',
    'Historical question; current status not certified','Theorem 1.2 proves the formula if q=0 or depth Tor_q≤1. The source asks to drop these conditions. Its “codimension” means depth. Results requiring Tor-independence address only q=0.')
add('Tor rigidity of torsion-free modules over ramified regular local rings','AUS-F084','PDF p. 6, remark after Corollary 2.2',
    'Over every regular local ring R, is each finite torsion-free module M Tor-rigid: for every finite N and i≥1, does Tor_i^R(M,N)=0 imply Tor_j^R(M,N)=0 for all j≥i?',
    'Historical question; current ramified status not certified','Corollary 2.2 proves this for unramified regular local rings, including equal characteristic. The unresolved scope in the original request is ramified mixed characteristic; imposing k=C would discard it.')
add('Classifying Tor-rigid modules','AUS-F084','PDF p. 6, same remark',
    'For arbitrary commutative Noetherian local rings, or at least regular local rings, characterize finite modules M whose projective resolutions are rigid after tensoring with every finite module.',
    'Open-ended; current classification not certified','This is the broader classification request surrounding AUS-065, not an assertion that every module over every local ring is Tor-rigid.')
add('Finite semisimple quotient from finite algebra dimension','AUS-F087','PDF p. 1, first question after Theorem I',
    'Let A be a semiprimary K-algebra and Γ=A/rad A. If gldim A=pd_{A⊗_K A^op} A<∞, must dim_K Γ be finite?',
    'Historical question; current status not certified','Semiprimary does not mean finite-dimensional over K. The source’s “dimension as an algebra” is bimodule projective dimension, not vector-space dimension.')
add('Separability without a finite-dimensional algebra hypothesis','AUS-F087','PDF p. 1, second question after Theorem I',
    'Let A be a semiprimary K-algebra with pd_{A⊗_K A^op} A<∞ and dim_K(A/rad A)<∞. Must A/rad A be separable over K without assuming dim_K A<∞?',
    'Historical question; current status not certified','The source proves equality of global and bimodule projective dimensions under these hypotheses, and asks whether the known finite-dimensional separability conclusion also extends. Assuming K algebraically closed would trivialize separability here and is not a substantive campaign restriction.')

# Correct the uniform quantifier only visible clearly in the scanned source.
records[31].update(statement='For an Artin algebra A and each finite-type additive subcategory C⊆mod A containing the projectives, let F_C consist of short exact sequences remaining exact under Hom_A(C,−), and let findim_F A=sup{pd_F M | M finite, pd_F M<∞}. Must rel.findim A=sup_C findim_F_C A be finite?',
    status='Historical question; uniform-quantifier audit needed',
    assessment='PDF pp. 44–45 define a supremum over C, not merely finiteness for each fixed relative exact structure. Proposition 6.1 states equivalence of the universal relative and ordinary finitistic-dimension conjectures, but the displayed Lemma 6.2 proof compares one fixed F with an endomorphism algebra depending on F. This initial audit has not verified the additional uniformity required by the printed definition; the claimed equivalence is not imported as proved/literature. See the source-image audit note.')

records[39].update(status='Resolved: proved/literature', assessment='Happel–Liu 1994, Lemma 1 (PDF p. 2, printed p. 372), proves over every Artin algebra that an indecomposable lies on a short cycle if and only if it is the middle of a short chain. Combining this with Reiten–Skowroński–Smalø Corollary 2.2(a) gives the asserted uniqueness. Jaworska–Malicki–Skowroński explicitly records the conclusion in arXiv:1112.3464v1, source lines 94–101. See RSS, HL and JMS. The earlier RSS short-chain corollary alone had an extra hypothesis, removed by HL.')
records[44].update(status='Resolved: proved/literature', assessment='Bautista–Brenner, On the number of terms in the middle of an almost split sequence, introductory theorem (PDF p. 1), proves the bound for every Artin algebra of finite representation type. The source image explicitly confirms n≤4, with multiplicities, and a projective-injective summand when n=4. See BB.')
records[45].update(status='Resolved: proved/literature', assessment='The Bautista–Brenner theorem gives at most four middle summands and a projective-injective summand if there are four. Hence at most three are nonprojective. Applying the same full Artin-algebra theorem to A^op proves the other half of β(A)≤3. See BB, PDF p. 1.')
records[58].update(status='Partial; full-scope status not certified', assessment='Enomoto, Relations for Grothendieck groups and representation-finiteness, arXiv:1806.07650v1, source lines 741–760, proves the converse for Gorenstein orders and for orders of finite global dimension. Lines 829–835 give finite type of the syzygy category under the general hypothesis. His remark explicitly leaves the unrestricted order case open at that source date. These extend the original Proposition 2.3 and the commutative results of Hiramatsu and Kobayashi; see ENR. No general settlement after that source was certified here.')

if (ROOT/'QUESTIONS.md').exists():
    raise SystemExit('Initial seed already exists; edit current dossiers rather than overwriting them.')
(ROOT/'status').mkdir(exist_ok=True)
header=f'# Maurice Auslander: questions and problems\n\nDate: {NOW}\nAgent: codex\n\n'
intro='''This catalog assumes familiarity with modules, Ext, almost split sequences and finite-dimensional algebras. Unless stated otherwise, A is an Artin algebra, modules are finitely generated left modules, τ=DTr, and [M] records composition multiplicities. Perpendicular categories use all positive Ext degrees. A finite-type subcategory has finitely many indecomposable isomorphism classes. Original ring and field hypotheses take precedence over these defaults.

The catalog includes questions posed by Maurice Auslander and coauthors, classical conjectures explicitly discussed in their papers, and one clearly labelled later attribution. It is an initial source-based extraction, not a claim that every question in every collected work has been found. The ARS book's terminal list remains in its existing thread. See [corpus](CORPUS.md), [reading audit](READING-AUDIT.md), [sources](SOURCES.md), and [pool crosswalk](RELATIONS.md).

“Historical question; current status not certified” records a genuine source question without asserting that it remains open today. Each full-scope or partial resolution is distinguished below and in the individual dossier. The date is an audit date, not certification of an exhaustive literature search through that date.

'''
questions=[header,intro]
status=['# Status of the Auslander question catalog\n\n',f'Date: {NOW}\nAgent: codex\n\n',intro,
    f'The first catalog contains **{len(records)} entries**, some grouping explicitly linked subquestions. Entry counts do not count independent conjectures or new campaign resolutions.\n\n',
    '| Question | Present assessment |\n|---|---|\n']
for r in records:
    sid=r['id']; source=files.get(r['source'])
    src=(f"[{r['source']}](CORPUS.md#{r['source'].lower()}), {source['title']}, {r['locator']}" if source else f"{r['source']}, {r['locator']}")
    questions.append(f"## {sid}: {r['title']}\n\n{r['statement']}\n\nSource: {src}.\n\n[Status dossier](status/{sid}.md): {r['status']}.\n\n")
    status.append(f"| [{sid}: {r['title']}](status/{sid}.md) | {r['status']} |\n")
    dossier=f"# {sid}: {r['title']}\n\nDate: {NOW}\nAgent: codex\n\nStatus: {r['status']}\n\n## Statement\n\n{r['statement']}\n\n## Source\n\n{src.replace('(CORPUS.md#','(../CORPUS.md#')}\n\n## Assessment\n\n{r['assessment']}\n\nSee [checked resolution sources and leads](../SOURCES.md) and the [reading audit](../READING-AUDIT.md) for evidence limits.\n"
    if r['related']:dossier+=f"\n## Related catalog entries\n\n{r['related']}. See the [crosswalk](../RELATIONS.md).\n"
    (ROOT/'status'/f'{sid}.md').write_text(dossier)
(ROOT/'QUESTIONS.md').write_text(''.join(questions).rstrip()+'\n')
(ROOT/'STATUS.md').write_text(''.join(status))
(ROOT/'QUESTIONS.json').write_text(json.dumps({'date':NOW,'agent':'codex','records':records},ensure_ascii=False,indent=2)+'\n')

rows=['# Benson corpus of Maurice Auslander and collaborators\n\n',f'Date: {NOW}\nAgent: codex\n\n',
'''All 98 PDFs in the 21 Maurice-related author folders found under the Benson archive's `maths-papers` and `maths-otherbooks` trees were copied into the local reference workspace. This yields **86 distinct authored works: 84 papers and two books**, after distinguishing nine duplicate-work copies, two proceedings contents-only files, and one Hartshorne paper filed in an Auslander folder. The 10 files in folders for other Auslanders were excluded and are listed below.

This is a complete import of those identified author folders, not a complete bibliography of Maurice Auslander and not a search for papers embedded in every anthology. Original files were left untouched. The [machine-readable manifest](CORPUS.json) records archive-relative paths, imported paths, checksums, page counts and text provenance. File handles label copies; duplicate handles do not imply distinct works.

Full text derivatives exist for 96 copies. The two exceptions are the redundant original scan AUS-F048, covered by its retyped copy, and the full ARS book AUS-F058, whose terminal question list already has a source-checked owning thread. OCR coverage means text is available, not that every formula was recognized correctly. Reading dispositions are in [READING-AUDIT.md](READING-AUDIT.md).

Titles below are normalized source/filename identities. Source bibliography, dates and exact locators for load-bearing mathematical claims are checked separately in [SOURCES.md](SOURCES.md) and the dossiers.

''']
for r in corpus['files']:
    aid=r['id'];annotations=[]
    if r.get('same_work_as'):annotations.append(f"same work as [{r['same_work_as']}](#{r['same_work_as'].lower()})")
    if r['authorship'] in ('related-misfile','editors-only-contents'):annotations.append(r['authorship'])
    annotations.append(r['kind'])
    rows.append(f"## {aid}\n\n**{r['title']}** — {', '.join(r['authors'])}. {'; '.join(annotations)}.\n\n[Imported PDF](../../{r['local']}) ({r['pages']} pages). ")
    if r.get('full_text'):rows.append(f"[Prepared text](../../{r['full_text']}). ")
    rows.append(f"Archive path: `{r['source']}`.\n\n")
rows.append('## Excluded other-Auslander files\n\n')
for r in corpus['excluded_files']:rows.append(f"- `{r['source']}`: {r['reason']}.\n")
(ROOT/'CORPUS.md').write_text(''.join(rows))
print('Wrote',len(records),'question dossiers and corpus inventory')
