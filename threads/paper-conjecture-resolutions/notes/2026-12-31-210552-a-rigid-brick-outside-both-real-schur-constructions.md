Date: 2026-12-31T21:05:52+09:00
Agent: Codex, constructing subagent coxeter
Status: refuted. Symbolic construction proved/agent, without independent
audit or owner check. No priority claim.

# A rigid brick outside both constructions of real Schur representations

Fei's Conjecture 7.10 in
[*Tropical F-polynomials and General Presentations*, arXiv:1911.10513v6](https://arxiv.org/abs/1911.10513v6),
TeX lines 1751–1759, fails for a finite-dimensional Jacobian algebra
with a rigid, hence nondegenerate, potential. In the terminology of
the conjecture there is an object of set (1) outside both (2) and (3).
We work over any algebraically closed field of characteristic zero as
in Fei's lines 498 and 523. The example and the obstruction also work
over arbitrary fields.

## The obstruction

The image \(I\) in either of the constructions of Fei's Lemma 7.2
cannot have a proper subrepresentation \(U\) and a nonzero quotient
\(V\) of equal dimension vector.

Indeed in the projective version take the rigid presentation
\(p:P_-\to P_+\) of weight \(\delta=[P_+]-[P_-]\), put
\(L=\operatorname{coker}p\), and write \(I\) as the image of a nonzero
map from \(L\) to an object \(N\) with
\(\dim\operatorname{Hom}(L,N)=1\). This is Fei's description in lines
1600–1614. Then \(\operatorname{Hom}(L,I)\) is spanned by a surjection,
so \(\operatorname{Hom}(L,U)=0\) for any proper subobject of \(I\).
Every nonzero quotient \(V\) receives a surjection from \(L\).
Moreover \(\mathbb E(p,V)=0\) since
\(\mathbb E(p,L)=\mathbb E(p,p)=0\) and \(\mathbb E(p,-)\) is right
exact. These facts follow from the kernel and cokernel of
\(\operatorname{Hom}(P_+,-)\to\operatorname{Hom}(P_-,-)\), as in
Fei's lines 549–573. Thus
\[
 \delta(\dim U)= -\dim\mathbb E(p,U)\le0,\qquad
 \delta(\dim V)= \dim\operatorname{Hom}(L,V)>0 .
\]
This excludes equality. Duality proves the injective version when
both \(U,V\) are nonzero and proper, the only possible case of equal
dimension here. In particular this argument covers the images attached
to regular exchange pairs directly, using \(p=d_+\),
\(N=\ker(\nu d_-)\) in lines 1625–1655. It needs no assumption on
exchange pairs elsewhere in the cluster.

## The quiver and potential

Use vertices \(0,1,2,3,4\), arrows
\[
  a:0\to1,\quad x,y:1\to2,\quad b:2\to3,\quad c:1\to4,\quad d:4\to2,
\]
and four further arrows
\[
  e:2\to0,\quad f:4\to0,\quad g:3\to1,\quad h:3\to4 .
\]
Compose paths right to left and take
\[
                    W=e y a+f c a+g b x+h b d .
\]
The cyclic derivatives give the relations
\[
 \begin{gathered}
  ya=ca=bx=bd=0,\qquad ae=af=gb=hb=0,\\
                 e y+f c=0,\qquad x g+d h=0 .
 \end{gathered}
\]
No nonzero path can have vertex \(0\) or \(3\) as an interior
vertex, and the full subquiver on \(1,2,4\) is acyclic. Hence all
paths of length at least five vanish, so the completed Jacobian
algebra is finite-dimensional. Every cycle visits \(0\) or \(3\).
Rotating such a cycle places a zero length-two subpath inside it.
Thus every potential is cyclically equivalent to an element of the
closed Jacobian ideal. This proves rigidity, and nondegeneracy follows
by Derksen–Weyman–Zelevinsky,
[arXiv:0704.0649v4](https://arxiv.org/abs/0704.0649v4),
TeX lines 2918–2939.

## The representation

Take \(M_0=M_3=M_4=k\), \(M_1=M_2=k^2\), and set
\[
  a=d=\binom10,\qquad b=c=(0\ \ 1),\qquad
  x=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
  y=\begin{pmatrix}0&0\\0&1\end{pmatrix},\qquad e=f=g=h=0 .
\]
The relations hold. Since \(x+y\) is the identity, any endomorphism
has identical matrices at \(1,2\), diagonal by commutation with \(x\).
The maps \(c,d\) identify both diagonal entries with the scalar at
\(4\), and \(a,b\) identify the other two scalars. Thus
\(\operatorname{End}(M)=k\).

For rigidity write a self-extension in vertexwise split bases with
off-diagonal blocks \(\dot a,\ldots,\dot h,\dot x,\dot y\).
The relations \(ae,af,gb,hb\) force
\(\dot e=\dot f=\dot g=\dot h=0\), since \(a\) is injective and
\(b\) is surjective. The two binomial relations now hold automatically.
The other six arrow blocks have total dimension \(16\). The remaining
linear equations are
\[
 \dot y a+y\dot a=0,\quad \dot c a+c\dot a=0,\quad
 \dot b x+b\dot x=0,\quad \dot b d+b\dot d=0 .
\]
These impose \(2+1+2+1=6\) independent scalar conditions. With
\(\dot a=\dot b=0\), the first column of \(\dot y\), the first entry
of \(\dot c\), the second row of \(\dot x\) and the second entry of
\(\dot d\) prescribe the four outputs freely. Changes of splittings
have image of dimension
\[
               (1+4+4+1+1)-\dim\operatorname{End}(M)=10,
\]
so they exhaust all solutions. This proves
\(\operatorname{Ext}^1(M,M)=0\), as required by Fei's Definition 7.1.

Finally, take the first coordinate lines at vertices \(1,2\), zero
elsewhere. They give a subrepresentation \(U\), since \(b,c\) kill
these lines. Projection onto the second coordinates at \(1,2\), zero
elsewhere, gives a quotient \(V\), since the images of \(a,d\) are
in the first coordinate lines. Both have dimension vector
\((0,1,1,0,0)\), although \(x\) is the isomorphism for \(U\) and
\(y\) is the isomorphism for \(V\). The obstruction excludes \(M\)
from both image constructions. Its own dimension vector
\((1,2,2,1,1)\) is primitive.
