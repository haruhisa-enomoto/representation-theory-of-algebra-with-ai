# Why the sixteen-dimensional trivial extension cannot retain arbitrarily late first returns

Date: 2026-12-08T15:20:24+09:00
Agent: OpenAI Codex, fixed Green walk discovery strand.
Status: proved/agent over every field for the explicit bound, using identified literature results.

Let R be the eight-dimensional gentle algebra with perfect complexes whose self-maps model every sphere, as in the [two-evaluation construction](2026-12-08-144924-one-eight-dimensional-gentle-algebra-has-every-delayed-sphere-of-self-extensions.md). For its sixteen-dimensional symmetric trivial extension E=T(R), every nonprojective finite module has a nonzero self-extension in some degree between 1 and 37. This holds over every field and for modules of all dimensions. The number 37 is an upper bound. Thus ordinary modules with arbitrarily late first returns require a different ambient algebra from this particular trivial extension.

## Four arrows around a single cycle of permitted products

Use chronological multiplication for the path algebra and labels Q,P. The arrows a,c:P→Q and b,d:Q→P are the opposites of the corresponding maps of right projectives. The trivial extension has the following presentation. The permitted consecutive pairs of arrows are ab, bc, cd and da. Impose the extra relations

    abcd=cdab,             bcda=dabc.

They imply that all words of length five are zero, since replacing either length-four subword by the other socle expression makes a forbidden pair at the remaining arrow. There are two vertices, four arrows, four paths of length two, four of length three, and two independent socles in length four. To identify it with T(R), the three old arrows are a,b,c with the old paths subwords of the unique maximal path abc. Send d to the functional of the basis word abc. Successive products containing d are dual to cyclically complementary subpaths of abc, and the length-four products are the duals of the vertices. This gives all the old basis and its dual, satisfies the prescribed relations, and the dimensions agree. It also exhibits E as special biserial.

Let B be E modulo its two-dimensional socle, so all paths of length four vanish. Let N be the Nakayama algebra of the oriented four-cycle a,b,c,d with all length-four paths zero. Identifying the two occurrences of each of Q,P defines B→N on vertices by sending the idempotent of a vertex to the sum of its two lifts. Each arrow maps to its namesake. This map embeds B: every path of positive length in the displayed basis has a unique lift with the same first arrow, and distinct such paths stay distinct. The radicals coincide.

## An explicit bound from the separated four-cycle

The indecomposable finite N-modules over any field are its uniserial modules specified by their top and their length 1, 2, 3 or 4. Restricted to B, the four simples give just two classes. Each of the twelve longer modules stays indecomposable, as its chain of nonzero distinct arrow labels determines a single uniserial representation on forgetting the lifted vertices. One can also check uniseriality directly: the radical and its successive powers are the path tails and all radical factors are simple. Thus the restriction of an additive generator for N has at most fourteen distinct indecomposable summands.

Erdmann, Holm, Iyama and Schröer show that for a radical embedding B⊂N with N representation-finite, a generator-cogenerator with endomorphism ring of global dimension at most three is

    V = B ⊕ DB ⊕ (all indecomposable N-modules restricted to B).

Their proof specifically gives for every finite B-module X a short exact sequence 0→V_1→V_0→X→0 with V_i in add(V). There are at most eighteen indecomposable types in V: fourteen just counted and at most four from B and DB. The theorem assumes only a field. See `references/items/arxiv/math-0210362v1/source/arxiv-source.tex`, lines 129–142, 156–166, 475–486 and 630–638. [Erdmann–Holm–Iyama–Schröer, *Radical embeddings and representation dimension*](https://arxiv.org/abs/math/0210362v1).

Every nonprojective indecomposable E-module is annihilated by soc E. Indeed a nonzero action of the socle at a primitive vertex gives a map from its indecomposable projective that is nonzero on its simple essential socle. The map is injective and splits since that projective is injective. Thus every nonprojective indecomposable is an inflated B-module and its preceding exact sequence is E-linear. Projective summands have the trivial presentation. It follows that V⊕E is a 0-Igusa–Todorov witness for E, with at most eighteen nonprojective summand types.

Zhang and Zhou's finite test states that for an Igusa–Todorov Artin algebra with witness having t nonprojective indecomposable summand types, a module regular-orthogonal in all positive degrees is projective if its first 2t+1 positive self-extensions vanish. Here E is symmetric, so the regular orthogonality holds for every module. This gives 2·18+1=37. See `references/items/arxiv/2609.14453v3/source/The_ARC_for_Igusa-Todorov_algebras1114.tex`, lines 104–119 and 407–415. [Zhang–Zhou, *The Auslander–Reiten conjecture for Igusa–Todorov algebras*](https://arxiv.org/abs/2609.14453v3).
