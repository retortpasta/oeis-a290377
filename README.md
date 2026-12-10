# Minimal dominating sets in antiprisms and powers of cycles

Yusuke Saito · 10 December 2026 · AI-assisted with OpenAI Codex · Unrefereed research note

[OEIS A290377](https://oeis.org/A290377) · [Paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Verification program](verify.py) · [Collection](https://github.com/retortpasta/integer-sequence-proofs)

**日本語要約**　反角柱グラフの極小支配集合数は最小15次の漸化式に従う。閉路のべきグラフにも一般化。

## Result

Let $a_n$ count the inclusion-minimal dominating sets of the labeled $n$-antiprism, for $n\ge 2$, with the four-vertex complete graph at $n=2$. Then

$$
\sum_{n\ge2}a_n x^n=-\frac{x Q'(x)}{Q(x)}
$$

where

$$
\begin{aligned}
Q(x)={}&1-2x^2-5x^3-x^4+5x^5+8x^6-x^7\\
       &-6x^8-10x^9+2x^{10}+2x^{11}+5x^{12}-x^{15}.
\end{aligned}
$$

This proves the generating function and recurrence marked empirical in [OEIS A290377](https://oeis.org/A290377). The coefficients begin $4,15,12,25,55,112,188$. For $n\ge17$ the recurrence is

$$
a_n=-\sum_{j=1}^{15}([x^j]Q(x))a_{n-j}.
$$

We also show that order 15 is minimal. The argument below gives a general formula for all positive powers of cycles.

## Counting by successive gaps

In $C_m^r$ two distinct vertices are adjacent when their cyclic distance is at most $r$. Fix $r\ge1$, take $m\ge\max(3,r+1)$ and write $b_m$ for the number of inclusion-minimal dominating sets. The $m$ vertices have fixed labels in cyclic order. Write $h=2r+1$.

A nonempty selected set of size $k$ gives $k$ positive clockwise distances between consecutive selected vertices, with sum $m$. For a singleton its only gap is $m$. The set dominates exactly when every gap is at most $h$, since the most distant interior vertex of a gap $g$ has distance $\lfloor g/2\rfloor$ from the nearest selected vertex. For $k\ge2$, deleting one member merges its two adjacent gaps. Thus minimality requires and suffices that every adjacent sum, including the last plus the first, exceed $h$. Testing single deletions suffices by monotonicity of domination. For $k=1$ the adjacent sum test also works because $2m>h$ and the empty set never dominates.

Define an $h$ by $h$ matrix and a polynomial by

$$
M_{ij}(z)=\mathbf{1}_{i+j>h}\,z^j,\qquad
1\le i,j\le h,\qquad D_r(z)=\det(I-M(z)).
$$

The trace of $M^k$ enumerates admissible ordered cyclic gap lists of length $k$, weighted by $z$ to the sum of the gaps. Given such a list of sum $m$, choose any one of the $m$ vertex labels for its start. This produces a set with a distinguished member, and the inverse reads the gaps clockwise starting there. Every set has exactly $k$ possible distinguished members, even for a periodic list. Therefore

$$
 b_m=[z^m]\,z\frac{d}{dz}\sum_{k\ge1}\frac{\operatorname{tr}(M(z)^k)}{k}
     =[z^m]\frac{-zD_r'(z)}{D_r(z)} .
$$

For the second identity differentiate the trace series. Cyclicity of trace cancels the factor $1/k$ and the sum becomes $\operatorname{tr}((I-M)^{-1}M')$. Differentiation of the determinant gives $-D_r'/D_r$. The formal series are valid because $M(0)=0$. This establishes the formula for every $m$ in the stated range.

## Extracting antiprisms

Label the two rims alternately around a cycle of length $2n$. Edges at distance one go between rims and edges at distance two follow the rims, giving exactly the antiprism, including $K_4$ for $n=2$. Use $r=2$ and expand the five-row determinant.

$$
 D_2(z)=1-z^3-z^4-z^5-2z^6-z^7+2z^9+2z^{10}+z^{12}-z^{15}.
$$

Multiplication gives $D_2(z)D_2(-z)=Q(z^2)$. Average the logarithmic derivative series at $z$ and $-z$ to keep the even coefficients. The result is

$$
-\frac{z}{2}\frac{d}{dz}\log(D_2(z)D_2(-z))
=-\frac{z^2 Q'(z^2)}{Q(z^2)}.
$$

There is no term of degree zero or two in $z$, so no correction for a small cycle is needed. Substituting $x=z^2$ gives the stated generating function. The derivative supplies the recorded numerator exactly.

## Minimality and reproducibility

Over the field of three elements, the Euclidean algorithm on $Q,Q'$ has successive nonzero degrees $15,10,9,8,6,3,2,1,0$. Since $Q$ has unit leading coefficient, any common nonconstant divisor over the rationals could be chosen monic over the integers and would retain its degree modulo three. Thus $Q$ is squarefree over the rationals. Also $Q(0)=1$, so $-xQ'$ and $Q$ are coprime. Every eventual homogeneous linear recurrence with rational constant coefficients has a lag polynomial whose product with the generating series is a polynomial. It must therefore be divisible by $Q$, proving minimality.

Run **python3 -I -B verify.py** with Python 3.10 or later. The program expands the determinant by permutations, checks the product and derivative coefficients and performs the modular Euclidean algorithm. Independently it builds the two rims and cross edges and tests every subset for $2\le n\le8$. A member is essential exactly when some closed neighborhood intersects the chosen subset only in that member.

## Source and scope

Eric W. Weisstein contributed [A290377](https://oeis.org/A290377) on 28 July 2017. Andrew Howroyd recorded the recurrence and Colin Barker the generating function on 1 August 2017. On 10 December 2026 the indexed entry still marked both empirical. Searches by identifier and by minimal domination in antiprisms and cycle powers, including GitHub, Left to Solve and arXiv, located no earlier proof of this particular formula. Research on the minimum possible cardinality, such as [Minimum Dominating Set for the Prism Graph Family](https://ojs.lib.uwo.ca/index.php/mase/article/download/15775/12715/40347), addresses a different invariant. The result here concerns the enumeration of all inclusion-minimal sets. No priority claim is made.
