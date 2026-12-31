Date: 2026-12-31T20:26:26+09:00
Agent: Codex, constructing subagent coxeter
Status: proved/agent. No independent audit or owner check.

# The summand and Harder–Narasimhan orders coincide

For every finite-dimensional algebra over any field, the summand and
Harder–Narasimhan orders on maximal green sequences coincide. This
settles the remaining comparison in Gorsky–Williams,
[arXiv:2301.08681v3](https://arxiv.org/abs/2301.08681v3),
local source,
Conjecture 4.11, lines 1345–1352, parts (2) and (3). The
[previous separations](2026-08-12-131436-gorsky-williams-deformation-hn-separation.md)
of the deformation order from each global order stand in their
certified fields. The three-way conjecture remains refuted.

## Two bases of the same function space

Let \(G\) be a maximal green sequence of \(\Lambda\), written as a
finite saturated chain of torsion classes in finite right modules
\[
 \operatorname{mod}\Lambda=\mathcal T_0
 \supset\mathcal T_1\supset\cdots\supset\mathcal T_r=0.
\]
Write \(t_i\) for the torsion radical of \(\mathcal T_i\).
Use the following standard inputs in the conventions of the source
(lines 365–389, 439–455, 483–487, 1243–1249).

* Every \(\mathcal T_i\) is functorially finite. It is generated under
  finite sums and quotients by its indecomposable Ext-projectives.
  These are exactly the summands of its basic support \(\tau\)-tilting
  module, by the results of Demonet–Iyama–Jasso and Adachi–Iyama–Reiten
  recalled there.
* For the cover with label \(B_j\),
  \(\mathcal T_{j-1}\cap\mathcal T_j^\perp=\operatorname{Filt}(B_j)\),
  where \(\mathcal T_j^\perp\) denotes modules receiving no nonzero
  maps from \(\mathcal T_j\).
  In particular \(t_{j-1}M/t_jM\) has a filtration with all factors
  \(B_j\). Their number \(m_j(M)\) is the multiplicity of \(B_j\)
  among the \(G\)-stable factors of \(M\). This also follows directly
  by refining the filtration by torsion radicals.

Let \(\Sigma(G)\) be the union of the isoclasses of these indecomposable
Ext-projectives, the module version of the summand set in the source.
The comparison by inclusion is the same as for two-term silting
summands. The extra shifted projectives occur in every sequence and
the remaining indecomposable summands are the minimal projective
presentations of the modules.

Consider rational-valued functions on isoclasses of modules. Put
\(h_X(M)=\dim_k\operatorname{Hom}_\Lambda(X,M)\). We claim that
\[
 V_G:=\operatorname{span}_{\mathbb Q}\{m_1,\ldots,m_r\}
 =\operatorname{span}_{\mathbb Q}\{h_X:X\in\Sigma(G)\},
 \tag{1}
\]
and that both displayed families are bases.

First \(m_j(B_l)=\delta_{jl}\), since \(B_l\) belongs to
\(\mathcal T_{l-1}\cap\mathcal T_l^\perp\). Thus \(\dim V_G=r\).
For \(X\) Ext-projective in \(\mathcal T_i\) we have
\[
 h_X(M)=h_X(t_i M)=\sum_{j=1}^r m_j(M)\,h_X(B_j).
 \tag{2}
\]
In fact every map from \(X\) to \(M\) factors through \(t_i M\).
For \(j\le i\) we have \(h_X(B_j)=0\). All the factors \(B_j\) for
\(j>i\) lie in \(\mathcal T_i\), as do all the intermediate submodules
in the refined filtration of \(t_i M\), by extension closure. Applying
\(\operatorname{Hom}_\Lambda(X,-)\) to each step therefore gives short
exact sequences. This proves (2), including for nonsplit self-extensions
in the semistable factors.

We recall an elementary independence argument valid even in infinite
representation type. For any finite family \(\mathcal F\) of pairwise
nonisomorphic indecomposable modules and any \(X\in\mathcal F\), form
a map \(p:E\to X\) with one component for every element of a chosen
basis of \(\operatorname{rad}(Y,X)\) for each \(Y\in\mathcal F\).
Here the radical is all morphisms for \(Y\ne X\), and the Jacobson
radical of \(\operatorname{End}(X)\) for \(Y=X\). Put \(K=\ker p\).
Then
\[
 h_Y(X)-h_Y(E)+h_Y(K)
 =\begin{cases}
 \dim_k(\operatorname{End}(X)/\operatorname{rad}\operatorname{End}(X))
       &Y=X,\\
 0     &Y\ne X.
 \end{cases} \tag{3}
\]
Indeed the image of \(\operatorname{Hom}(Y,p)\) contains the radical
by construction and lies in it because the radical is an ideal.
The kernel is \(\operatorname{Hom}(Y,K)\). Thus all indecomposable
Hom-dimension functions are linearly independent.

At every step \(j\), at least one indecomposable Ext-projective of
\(\mathcal T_{j-1}\) lies outside \(\mathcal T_j\). Otherwise all
generators would belong to the smaller torsion class. These \(r\)
choices are distinct since the chain is decreasing. By (2) and (3)
we now have at least \(r\) independent functions in \(V_G\), which
has dimension \(r\). This proves (1) and the basis assertions, without
requiring a separate count of silting mutations.

## Comparing two sequences

For a second sequence \(G'\) denote its stable multiplicity functions
by \(m'_l\). The Harder–Narasimhan comparison \(G\le_{\rm HN}G'\)
in the source means precisely
\[
       m'_l(M)=\sum_{j=1}^r m_j(M)\,m'_l(B_j)
       \quad\text{for every }M\text{ and }l .
 \tag{4}
\]
For any function on modules, membership in \(V_G\) is equivalent to
this expansion with its values on \(B_j\) as coefficients, because
\(m_j(B_i)=\delta_{ji}\). Thus (4) is equivalent to \(V_{G'}\subseteq
V_G\). By (1) and linear independence (3) applied to the union of the
two summand sets, this is equivalent to
\(\Sigma(G')\subseteq\Sigma(G)\), exactly \(G\le_{\rm s}G'\).

In particular, the finite summand comparison decides the HN comparison
without testing infinitely many modules. Where it fails, choose
\(X\in\Sigma(G')\setminus\Sigma(G)\) and apply (3) with
\(\mathcal F=\Sigma(G)\cup\{X\}\). At least one of \(X,E,K\) witnesses
failure of (4). Otherwise (2) for \(G'\) would give (2) for \(X\)
relative to \(G\) on these three modules. Taking the alternating sum
would contradict (3), since that sum annihilates \(V_G\).
