# The negative quartic Cartan determinant

Date: 2026-12-05T06:18:19+09:00
Agent: length_five
Status: proved/agent. Independent audit deferred. Owner check pending.

Work in the ordinary path-length graded length-five setting of [koszul length five](2026-12-05-055807-gorenstein-symmetry-for-two-loopless-simples-in-koszul-loewy-length-five.md), without Koszulity. Suppose d(z)=det H(t), z=t², has degree two and leading coefficient −1. Then A satisfies symmetry. We may assume both arrow counts a,b≥2 by the single-arrow result.

Reciprocity gives d(z)=1−z². At both complex numbers t=1 and t=i the numerical matrix H(t) has rank one, since the determinant has a simple zero there. The identity K(t)H(t)=H(t⁻¹)ᵀ and the Laurent-polynomial property imply that the right kernel of H(t) equals that of H(t)* at these two unit complex numbers. Numerical complex evaluation concerns only the integer dimensions and works over every ground field. A rank-one complex matrix with this property has image equal to the orthogonal complement of its kernel and is a scalar multiple of an orthogonal rank-one projection. If one diagonal entry is nonzero real the scalar is real. Both diagonal entries are real here, and at least one is nonzero, since the diagonal entries of a nonzero scalar times a nonzero projection cannot all vanish. Thus H is Hermitian at both points.

At t=1 this gives a+u=b+v, and at t=i it gives a−u=−b+v. Hence u=b and v=a. Comparing the three remaining determinant coefficients gives

    r+s=ab,        ws=ab,        a²+b²=(w−1)s²+w+1.

We show s=1. For s>1 put n=s²−1, x=sa−b and y=sb−a. Multiplying and applying the identities gives xy=sn>0. Both x and y are positive since sx+y=na>0. Exchange a and b, if necessary, to arrange x≤y. The identity n a x=s(x²+n) shows n divides x². Similarly n divides y². Write k=x²/n and j=y²/n. These are positive integers with kj=s² and k≤s. We cannot have k=1 since n=s²−1 is not a square. From a=s(1+k)/x and b=s(1+j)/y obtain

    w=ab/s=(1+k)(1+j)/n=1+(k+j+2)/n.

If s≥4, convexity or the identity (k−2)(k−s²/2)≤0 gives k+j≤2+s²/2, since 2≤k≤s. Thus 0<k+j+2<n, contradicting integrality of w. For s=2 and 3 the permitted divisors k of s² with 2≤k≤s are k=2 and k=3, respectively. In neither case is nk a square. This proves s=1.

The displayed equalities now give (a−b)²=0, so a=b, u=v=a, w=a², and r=a²−1. The complement corner fAf is k⊕S with S=fJ²f a square-zero line. Since U=eJ³f=X S has dimension a=dim X, right multiplication by a basis element of S takes the arrow space X isomorphically onto U. Thus eAf is free of rank a as a right fAf-module. The single-vertex deletion theorem (proof claim 41, retaining f) settles symmetry.
