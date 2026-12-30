# North–south dynamics on the Hom profiles of a wild quiver

Date: 2026-12-20T14:56:36+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let Q be any finite connected acyclic wild quiver over an algebraically
closed field of arbitrary characteristic. Use finite representations
(left modules with arrows acting forward). Write x for the dimension
vector of X, |X| for total dimension, and hom for k-dimension of Hom.
Take the [compactification by normalized incoming Hom](./2026-12-20-145434-translation-on-limits-of-hom-dimensions.md).
Here we can follow all tests at once, including those which themselves
grow with the module under observation.

## Results

Let Φ be the Coxeter action of τ on dimension vectors. Write ρ>1 for
its spectral radius, and v₊,v₋ for its positive unit-sum eigenvectors
with eigenvalues ρ and 1/ρ. For the Euler form put

    α(x)=⟨x,v₊⟩,       β(x)=⟨v₋,x⟩,       D=⟨v₋,v₊⟩>0.

In particular α(Φx)=α(x)/ρ and β(Φx)=ρβ(x).

**Theorem 1.** There is a constant C depending only on Q such that
for all regular modules X,Y, including decomposable ones,

    hom(X,Y) ≤ C α(x) β(y).                                         (1)

Consequently for some 0<q<1, uniformly in these two modules and n≥0,

    |ρ^(−n) hom(X,τⁿY) − α(x)β(y)/D| ≤ C' qⁿ |X| |Y|.               (2)

For each fixed pair one even has eventual equality
hom(X,τⁿY)=⟨x,Φⁿy⟩. The estimate (2) concerns simultaneous variation
of *both* modules. Neither must be a brick, rigid, or general in its
representation variety.

**Theorem 2.** There are exactly two fixed points at infinity.
On indecomposable test modules M they are

    h₊(M) = max(0,⟨m,v₊⟩),      h₋(M) = max(0,⟨m,v₋⟩).              (3)

Extend by addition over summands. Their size factors are ρ and 1/ρ.
Off any neighborhood of h₋ the forward iterates on ∂ converge
uniformly to h₊. The reversed assertion also holds. In fact the
convergence is exponentially fast even for the distance

    d(h,g)=sup_{M≠0} |h(M)−g(M)| / |M|.

We do not assert compactness for this stronger distance. The same
conclusions hold on the closed convex hull of ∂ with projectivized
translation. In particular two different profiles of the same
dimension direction can occur in the middle without producing any
additional recurrent points.

## 1. Classical inputs and signs

Let C₀ have the indecomposable projective columns. Then
⟨x,y⟩=yᵗ C₀⁻¹ x and Φ=−C₀ᵗC₀⁻¹, preserving the Euler form.
We use the following classical results.

* The hereditary trisection into preprojectives P, regulars R and
  preinjectives I has no maps from a later class to an earlier one.
  The regulars are preserved by both translations, which there preserve
  Hom by the stable–costable equivalence. Equivalently use the derived
  translate, which sends projectives to the corresponding injectives
  shifted by −1. See Lenzing, [Hereditary categories](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/tilting.pdf#page=132),
  Handbook of Tilting Theory, Theorem 8.3 and Example 2.9
  (local derivative handbook-tilting-hereditary-infinity, PDF pp. 120–121,
  132–133). Use the opposite quiver if using right modules.
  For nonprojective indecomposable X,
  dim Ext¹(X,Y)=hom(Y,τX), by the projective resolution of length one.
* The two extreme eigenvalues are simple, strictly separated in modulus
  from the remaining spectrum and have strictly positive eigenvectors.
  See Ringel and de la Peña–Takane as recalled in Lee–Li–Mills–Schiffler–Seceleanu,
  [arXiv:1803.08459v1](https://arxiv.org/abs/1803.08459v1),
  LLMSS_final.tex lines 973–1017 and 1034–1042, with these very matrices.
* We use Takane's nonvanishing in the form recorded by Herschend–Minamoto,
  [arXiv:2402.08162v3](https://arxiv.org/abs/2402.08162v3),
  Quiver-Heisenberg-Algebras-arXiv-3rd.tex lines 4365–4379, 4686–4691,
  10656–10680, 10803–10814 and 10849–10855. Over ℂ the weight for Φ⁻ᵗ
  of eigenvalue ρ is nonzero on every indecomposable dimension vector.
  Its line is that of α, since αΦ=ρ⁻¹α. Use the opposite quiver and
  duality for β. To pass to any algebraically closed field we only
  need Kac's characteristic independence of the set of indecomposable
  vectors, as stated by Hubery, [arXiv:math/0203195v2](https://arxiv.org/abs/math/0203195v2),
  arxiv-source.tex lines 93–109. These are real numerical forms, even
  in positive characteristic.

Indeed α is positive on P by projective evaluation and negative on I
by ΦP_i=−I_i in vector notation. D is positive by taking the limit of
ρ^(−n)Φ^(−n)p_i, a strictly positive multiple of v₋ by the cited
asymptotic or simplicity and α(p_i)>0. On R both α and β are strictly
positive. The limits of ρ^(−n)Φ^(±n)x are respectively
β(x)v₊/D and α(x)v₋/D, nonnegative by regularity and nonzero for
indecomposables by Takane. Dually β is positive on I and negative on P.
For the use of these forms as slopes compare Hille–de la Peña,
[Distinguished slopes for quiver representations](https://www.smm.org.mx/boletin_anterior/v7/n1.pdf#page=8),
p. 73, opening page. We use no slope classification.

## 2. A bound for a fixed target, then a bound for size

Fix a regular Y. Every nonzero submodule of Y has positive α since it
has no preinjective summand. There are only finitely many possible
submodule vectors, so α(L)≥c_Y |L| for all such L and some c_Y>0.

For a regular X divide by the intersection of the kernels of all maps
to Y and call the quotient W. Its kernel also has no preinjective
summand. Filter W by successively imposing the kernels of a basis of
these maps. All factors embed in Y. Hence

    c_Y |W| ≤ α(W) ≤ α(X),       hom(X,Y) ≤ |W| |Y|.

Dually hom(Y,X) ≤ C_Y β(X). This use of the *whole* space of maps
is important. A bound on one image alone need not control its dimension
as a space of maps.

We next show, with a constant independent of the modules, that

    |X| ≤ C₀' (α(X)+β(X))                     for X regular.           (4)

Choose a positive integral vector z with (E+Eᵗ)z strictly negative in
every coordinate, where E=C₀⁻ᵗ. Such vectors exist by approximating a
positive Perron vector of the undirected adjacency matrix, whose
spectral radius exceeds two. For the latter inequality one can also
use the isotropic v₊: positive semidefiniteness would put it in the
kernel of E+Eᵗ, forcing Φv₊=v₊.

There is a regular module Z of vector z. For completeness, for a
nontrivial split z=u+w put t_i=u_i/z_i and B=E+Eᵗ. Direct expansion gives

    uᵗ B w = Σ_i t_i(1−t_i) z_i (Bz)_i
              − Σ_{arrows i→j} z_i z_j (t_i−t_j)² < 0.

Strictness uses connectedness. Choosing complementary subspaces at
every vertex and arbitrary block diagonal arrows gives a parameter
space of dimension dim Rep(z)+uᵗBw for representations with this split.
A general representation is therefore indecomposable. Its negative
Euler square excludes P and I, which have square one.

For X regular, −xᵗ B z dominates a positive multiple of |X|. On
the other hand it is bounded above by

    dim Ext¹(X,Z)+dim Ext¹(Z,X) = hom(τ⁻Z,X)+hom(X,τZ).

The fixed-module estimates on the right give (4).

## 3. Balancing the two variables

For nonzero regular X use slope s(X)=β(X)/α(X). Call X semistable
here if each nonzero regular submodule has slope at most s(X).
Each regular module has a filtration with regular semistable factors.
Indeed take a regular submodule U of maximal slope and then maximal
dimension among those. Its quotient has no preprojective summand.
If the quotient had a nonzero preinjective summand, the inverse image
would still be regular: it is a submodule of X, and neither U nor that
summand has maps to preprojectives. Its β would increase and its α
decrease, a contradiction. Continue with the regular quotient.

If X,Y are semistable regulars and X→Y is nonzero, its image is regular
as a quotient of X and submodule of Y. Its kernel has no preinjective
summand. Since any preprojective summand of the kernel has negative β
and positive α, the kernel satisfies β≤s(X)α. Subtracting shows
s(X)≤s(image)≤s(Y).

Choose an integer j with 1≤ρ^(2j)s(Y)<ρ². Both translated modules
satisfy β≤ρ²α and the translated Y also satisfies α≤β. By (4),

    hom(X,Y) = hom(τʲX,τʲY) ≤ |τʲX| |τʲY|
             ≤ 2 (C₀')² (1+ρ²) α(X)β(Y).

No preservation of semistability is needed for this step. Sum the
bounds over pairs of filtration factors by left exactness to get (1).

In particular the error in replacing hom(X,τⁿY) by the Euler pairing
is nonnegative and bounded by

    hom(τⁿY,τX) ≤ C ρ^(1−n) α(Y) β(X).                              (5)

It vanishes eventually for fixed X,Y by integrality. For (2), divide
by ρⁿ and use the spectral gap for Φ to replace ρ^(−n)Φⁿ by
v₊ β / D in operator norm. Take q<1 strictly larger than ρ^(−2) and than |λ|/ρ for each
eigenvalue λ other than ρ.

## 4. Passing to infinity

Read the vector x of a profile h from h(P_i) at the indecomposable
projectives. It has sum one on the normalized boundary. Translation
before normalization acts on x by Φ since we escape the projectives.
A boundary profile is a limit of regulars or a limit along a
transjective end, since these are finitely many alternatives.

For the preprojective end the vector tends to v₋. Only preprojectives
can map into it. For a fixed preprojective test M the extension term
vanishes eventually by directedness, giving (3). Dually on the
preinjective end the vector tends to v₊. Every fixed preinjective
test eventually gives zero, and on P and R the answer is the Euler
pairing. These are the two displayed points. Equivalently the assertions
about fixed transjective tests follow by translating until the earlier
test is projective or injective and using the trisection.

For a regular limit the values on P and I are again ⟨m,x⟩ and zero.
On every regular test M we have

    0 ≤ h(M) ≤ C α(M) β(x),
    0 ≤ h(M) − ⟨m,x⟩ ≤ C ρ β(M) α(x).                              (6)

The first bound is (1), the second uses Ext¹(M,X)=D Hom(X,τM)
up to the vector-space duality. The same inequalities hold on the two
ends by (3), increasing C if needed. Thus (6) holds throughout B,
the closed convex hull of ∂. In particular, all limits over v₊ or v₋
are unique, even in B. More quantitatively, each distance to its
endpoint is bounded by a constant times the distance of its dimension
vector to that endpoint vector, since the Euler form is bounded on
unit vectors and α(v₊)=β(v₋)=0.

The forms α and β are nonnegative on the cone over B and (4) extends
there after increasing the constant for the two ends. If β(x)=0,
apply (4) to Φⁿx. Then |Φⁿx|=O(ρ^(−n)). The simple eigenvalue of
smallest modulus is 1/ρ, so x is on the v₋ ray, by Jordan form.
Likewise α(x)=0 only on the v₊ ray. This argument rules out spurious
fixed points even when the Coxeter matrix has further expanding
eigenvalues.

Outside any open neighborhood of h₋, compactness gives β(x)≥ε>0.
The spectral estimate now gives uniform exponential convergence of
Φⁿx/|Φⁿx| to v₊, hence by (6) the asserted convergence in d.
Reverse translation gives the other assertion. The eigenvalues on
the two profiles follow by taking the mass at A.

The proof also gives a bound for shape at *finite* distance. For regular
X one has |τⁿX| comparable to ρⁿβ(X)+ρ^(−n)α(X) with constants
depending only on Q for every integer n. Thus the smallest dimension
on its orbit is comparable to √(α(X)β(X)). For regular pairs the
last n with Hom(τⁿX,Y) nonzero satisfies
ρⁿ ≤ C α(X)β(Y) whenever such n occurs, by (1).
