# Adjacent odd hook differences in partitions into odd parts

**English** · [简体中文](increments.zh-CN.md) · [Proofs of the estimates used below](increments-lemmas.md)

Let $`H_j(n)`$ count cells of hook length $`j`$ in all partitions of $`n`$ into odd parts, with repetitions allowed. A hook consists of its cell, the cells to its right in the same row and the cells below it in the same column. Write $`D_k(n)=H_k(n)-H_{k+1}(n)`$. For even $`k=2r\ge10`$, compare consecutive odd sizes above $`k`$ using the unrestricted partition number $`p(m)`$, with $`p(0)=1`$. Set

```math
V_r(m)=\frac{D_k(k+2m+1)}{p(m)},\qquad
\Delta V_r(m)=V_r(m+1)-V_r(m),\qquad m\ge0.
```

**Theorem 1.** Only finitely many pairs $`(k,m)`$ satisfy $`\Delta V_r(m)\le0`$. In particular, there is an absolute integer $`m_0`$ such that every even $`k\ge10`$ has $`\Delta V_r(m)\gt 0`$ at every $`m\ge m_0`$. For all sufficiently large even $`k`$, the whole sequence $`V_r(0),V_r(1),\ldots`$ is strictly increasing.

**Theorem 2.** The smallest increment across all hook lengths has a sharp asymptotic. Put

```math
\lambda=\frac{\pi^2}{12},\quad t=\sqrt{\frac{\lambda}{2m+1}},\quad
c_0=\sqrt{\frac{\pi}{8}},\quad g(v)=\frac{1}{1+e^{-v}},\quad
h(v)=\frac{g(v)}2-vg'(v).
```

Let $`v_*`$ be the positive solution of $`v_*\tanh(v_*/2)=1/2`$. As $`m\to\infty`$,

```math
\min_{r\ge5}\Delta V_r(m)
\sim \frac{c_0}{\lambda}h(v_*)t^{3/2}
\sim 0.06602903437\ldots\, m^{-3/4}.
```

A sequence of even hook lengths attains this asymptotic minimum if and only if $`kt\to v_*`$, equivalently $`k/\sqrt m\to1.627425104\ldots`$.

The sign of the increment and the sign of the hook difference are distinct questions. At $`(k,m)=(154,573)`$ the normalized value decreases between two positive hook differences. This example forces $`m_0\ge574`$. An explicit upper bound for the least $`m_0`$ is open. Separately, exact certificates determine the signs of $`D_k(n)`$ for every size $`n`$ and each of the 188 even parameters $`10\le k\le384`$. For each such $`k`$, the negative sizes are the consecutive odd sizes from $`k+1`$ to a last size $`L_k`$. The only zero with $`n\ge k`$ in these rows is $`H_{22}(45)=H_{23}(45)=756`$. The proof and the integer example appear below. The earlier supplements give the marked-cell generating function, the fixed-parameter calculation of the last negative size and its growth order as $`k`$ varies. [Marked cells and exact signs](supplement.md) · [Growth of the last negative size](growth.md)

## 1. A common integral for consecutive sizes

Write $`s=2m+1`$, $`L=\log(1/t)`$ and $`K=kt`$. Let

```math
P(q)=\prod_{j\ge1}(1-q^j)^{-1},\qquad
O(q)=\prod_{j\ge1}(1+q^j),\qquad
O(q)R(q)=\sum_{n\ge0}D_k(n)q^n .
```

Here $`O(q)`$ also counts partitions into odd parts. Throughout the proof, a prime on a function of $`z`$ denotes differentiation with $`k`$ held fixed. On the circle of radius $`e^{-t}`$ put $`z=t-\mathrm{i}\theta`$ and $`u=e^{-z}`$. For an integrable function on the right semicircle define

```math
\langle f\rangle=
\frac{e^{st}}{\pi p(m)}\int_{-\pi/2}^{\pi/2}
uP(u^2)e^{-\mathrm{i}s\theta}f(\theta)\,d\theta,\qquad
X=e^{-2\mathrm{i}\theta}.
```

Since $`qP(q^2)`$ has only odd powers, extracting the coefficients of degrees $`s`$ and $`s+2`$ gives $`\langle1\rangle=1`$ and $`\langle X\rangle=e^{-2t}p(m+1)/p(m)\gt 0`$. Fold the coefficient integral for $`q^{-k}O(q)R(q)`$ onto the same semicircle. The parity of $`k`$ and $`s`$ gives

```math
A=A_+-A_-,\qquad
A_\pm(z)=\frac{e^{(k+1)z}O(\pm u)R(\pm u)}{2P(u^2)} .
```

At the same radius the two normalized coefficients are $`\langle A\rangle`$ and $`\langle XA\rangle/\langle X\rangle`$. Consequently

```math
\Delta V_r(m)=
\frac{\langle XA\rangle-\langle X\rangle\langle A\rangle}
     {\langle X\rangle}. \qquad (1)
```

A constant term in the multiplier cancels exactly in (1). To identify the first term that survives, take $`\delta=t^{3/2}L^2`$. The modular transformation

```math
P(e^{-2z})=\left(\frac{z}{\pi}\right)^{1/2}
e^{\lambda/z-z/12}P(e^{-2\pi^2/z})
```

gives the limiting Gaussian $`e^{-\lambda y^2}`$ on writing $`\theta=t^{3/2}y`$. The linear phase cancels because $`s=\lambda/t^2`$. On the entire semicircle, the modulus of the partition product divided by its positive radial value is at most

```math
\exp\!\left(-\sum_{j\ge1}e^{-2jt}(1-\cos(2j\theta))\right)
\le \exp\!\left(-c\min\{t^{-1},\theta^2/t^3\}\right).
```

The first bound keeps the first term in the logarithmic expansion of each factor. The second sums a geometric progression. After normalizing by the zeroth Gaussian integral, the integral of $`|\theta|^a`$ against the absolute value of the kernel is $`O_a(t^{3a/2})`$. Dominated convergence gives $`\langle X\rangle=1+o(1)`$ and

```math
\sigma^2=\langle\theta^2\rangle-\langle\theta\rangle^2
\sim\frac{t^3}{2\lambda}.
```

Fix $`C\gt 0`$. For $`K\le CL`$, the folded coefficient integrals outside $`|\theta|\le\delta`$ are $`O_M(t^M)`$ for every fixed $`M`$. For $`K\le L/64`$ one may also discard the entire contribution from the arc at the negative real axis. The estimates concern the original products $`O(\pm u)R(\pm u)`$. Passing to the present normalization costs at most powers of $`1/t`$, since $`e^K\le t^{-C}`$, $`O(e^{-t})/P(e^{-2t})=O(t^{-1/2})`$ and the central integration width is of order $`t^{3/2}`$. The product estimates on the rest of the circle are proved in the companion note. [Circle estimates](increments-lemmas.md)

Let $`A_0=A_+`$ when the negative arc can be discarded and $`A_0=A_+-A_-`$ otherwise. Expanding $`X=1-2\mathrm{i}\theta+O(\theta^2)`$ and $`A_0(t-\mathrm{i}\theta)=A_0(t)-\mathrm{i}\theta A_0'(t)+O(\theta^2\sup|A_0''|)`$ on the central arc yields

```math
\begin{aligned}
\langle XA\rangle-\langle X\rangle\langle A\rangle
={}&-2\sigma^2 A_0'(t)\\
&+O\!\left(t^{9/2}\left(|A_0'(t)|
  +\sup_{|z-t|\le\delta}|A_0''(z)|\right)\right)+O_M(t^M).
\end{aligned}\qquad (2)
```

One may extend $`A_0`$ by the constant $`A_0(t)`$ outside the central arc in this computation. The first nonzero term is the covariance of the two linear terms. Each remaining product uses at least the third absolute moment. Thus it suffices for strict positivity that $`-A_0'(t)\gg t^{-3/2}`$ and $`\sup|A_0''|\ll L^b(-A_0'(t))/t`$ for some fixed $`b`$.

## 2. Contribution from the positive real axis

Put $`d=t/L^4`$. The central arc lies inside the disk $`|z-t|\le d/2`$ for small $`t`$. Dividing the modular expansions of $`O(e^{-z})`$ and $`P(e^{-2z})`$ gives, on the larger disk $`|z-t|\le d`$,

```math
A_+(z)=c_0z^{-1/2}e^{9z/8}e^{kz}R(e^{-z})
       \bigl(1+O(e^{-c/t})\bigr). \qquad (3)
```

**Small $`K`$.** For $`K\le\eta`$, with $`\eta\gt 0`$ a sufficiently small fixed constant, the finite marked-hook sum gives $`R(e^{-z})=\alpha/z+1/2+O(k|z|)`$ on $`|z-t|\le t/4`$, where $`\alpha=1/(2k(k+1))`$. The higher terms of the exponential multiplying its pole contribute $`O(\alpha k^2t)=O(t)`$. Hence

```math
e^{(k+9/8)z}R(e^{-z})
=\frac{\alpha}{z}+\frac12+(k+9/8)\alpha+O(K).
```

Formula (3) also holds on this disk by the same modular transformations. Cauchy's estimates on a smaller disk bound the first two derivatives of the remainder by $`O(K/t)`$ and $`O(K/t^2)`$. Differentiating (3) gives

```math
-A_+'(t)\gg t^{-3/2}(1+\alpha/t),\qquad
\sup_{|z-t|\le\delta}|A_+''(z)|\ll t^{-5/2}(1+\alpha/t).
```

These estimates include fixed $`k`$ and $`m\to\infty`$. The positive contribution of the pole will also be needed for the minimum. [Small-parameter expansion](growth.md)

**Moderate $`K`$.** On $`\eta\le K\le L/64`$ the finite sum gives, uniformly on $`|z-t|\le d`$,

```math
e^{kz}R(e^{-z})=g(kz)+O_\eta(t^{5/8-1/64}).
```

For the disk version, truncate the sum over the arm index $`j`$ at $`I=\lfloor t^{-1/8}\rfloor`$. The ratio of consecutive odd and even factors has modulus at most one, since $`|1-e^{-vz}|`$ increases on $`0\le v\le2k+2`$. The remaining product is $`O(e^{-cj e^{-2K}})`$. The tail past $`I`$ is smaller than every power of $`t`$. In the retained terms the accumulated replacement error is $`O(t(I+1)^3)`$. The model sum follows by integrating the series for $`(1-y)^{-1/2}`$ once. Multiplication by $`e^{kz}`$ costs $`O(t^{-1/64})`$. [Finite sum and its model](growth.md) · [Uniform disk estimates](increments-lemmas.md)

Using Cauchy's estimates inside the disk in (3), we obtain

```math
-A_+'(t)=c_0t^{-3/2}\bigl(h(K)+o(1)\bigr),\qquad
\sup_{|z-t|\le\delta}|A_+''(z)|\ll t^{-5/2}L^8. \qquad (4)
```

Here $`Kg'(K)/g(K)=K/(1+e^K)\lt 1/3`$. Indeed the minimum of $`1+e^K-3K`$ is $`4-3\log3\gt 0`$. It follows that $`h(K)\gt g(K)/6`$, uniformly bounded away from zero for $`K\ge0`$. For any compact subinterval of $`(0,\infty)`$, the moderate-parameter estimate applies by choosing $`\eta`$ smaller than its lower endpoint.

**Logarithmic $`K`$.** On $`L/64\le K\le CL`$ the corresponding disk estimate is

```math
e^{kz}R(e^{-z})=1+O_C(t^{1/1024}). \qquad (5)
```

The unweighted difference of the two finite products in the marked-hook sum is $`O(\sqrt t(1+K))`$ after summation. Truncating each weighted sum at $`N=\lfloor t^{-1/256}\rfloor`$ costs $`O(N^{-1/2}+\sqrt t(1+K))`$. For $`j\le N`$, the factors with exponents at least $`2(k-2N-1)`$ have product $`1+O(Nt^{1/32})`$. The remaining factor and weight are $`4^{-j}\binom{2j}{j}(1+O((j+1)^2t))`$ and $`(1+O((j+1)t))/(2(j+1))`$. The two limiting weighted sums each equal one. The separate rational terms contribute $`-1+O(t+e^{-K})`$ after division by $`e^{-kz}`$. These errors imply (5), including on the boundary used for differentiation. [Product identities and tails](increments-lemmas.md)

It now follows from (3), (5) and Cauchy's estimates that

```math
-A_+'(t)=(c_0/2+o(1))t^{-3/2},\qquad
\sup_{|z-t|\le\delta}|A_+''(z)|\ll t^{-5/2}L^8 . \qquad (6)
```

## 3. Derivatives on the negative real axis

Keep $`L/64\le K\le CL`$. For each integer $`0\le j\lt k/2`$ define

```math
X_j(z)=e^{-2jz}/z,\qquad
Z_j(z)=e^{-2(k-2j)z}/(2z),
```

```math
H_j^*=X_j(t)+Z_j(t),\qquad f_j(z)=e^{-X_j(z)-Z_j(z)}.
```

At the real center $`t`$, select $`\mathcal I=\{j:H_j^*\le L^2\}`$. Keep this set fixed while differentiating. We first prove the uniform absolute approximation

```math
A_-(z)=\sum_{j\in\mathcal I} f_j(z)+O_C(L^5),
\qquad |z-t|\le d. \qquad (7)
```

To see the coefficient of each retained term, put $`b=k-2j-1`$ and set

```math
\begin{aligned}
U_j&=\prod_{a=b+1}^{b+j}(1-u^{2a}),&
U'_j&=\prod_{a=b}^{b+j-1}(1-u^{2a}),\\
W_j&=\prod_{\ell\ge0}\frac{1-u^{2j+2+2\ell}}{1+u^{2j+1+2\ell}},&
w_j^-&=\frac{1+u}{1-u^{2j+2}}.
\end{aligned}
```

In this display $`U'_j`$ denotes the shifted product. Substituting $`q=-u`$ in the marked-hook identity and cancelling $`u^kP(u^2)`$ against the normalization leaves the summand

```math
\frac{e^z}{2}\,W_j\big[(1+w_j^-)U_j+e^z(1-w_j^-)U'_j\big].
```

The two separate rational terms, after normalization, are exponentially small on this disk. The product bound $`|W_jU_j|+|W_jU'_j|\ll e^{-cH_j^*}`$ makes the total outside $`\mathcal I`$ smaller than every power of $`t`$. For $`j\in\mathcal I`$ both products equal $`f_j(z)(1+O(tL^4))`$. This follows by taking logarithms of their factors and bounding the sum of the squares of the small arguments. Also $`w_j^-=2+O(tL^2)`$ and $`e^z=1+O(t)`$. The phases of $`X_j(z),Z_j(z)`$ are $`O((1+K)d/t)=o(1)`$, so $`|f_j(z)|=O(1)`$. The leading coefficient is $`(3-1)/2=1`$. There are $`O(L/t)`$ possible indices, each with absolute error $`O(tL^4)`$. This proves (7). [Negative-axis product estimates](increments-lemmas.md)

Every retained term contributes a derivative of the same sign. Indeed,

```math
f_j'(t)=f_j(t)
\big[(2j+1/t)X_j(t)+(2(k-2j)+1/t)Z_j(t)\big]\gt 0. \qquad (8)
```

Throughout the disk, $`|X_j(z)|\ll X_j(t)`$ and $`|Z_j(z)|\ll Z_j(t)`$. Their sum changes by $`O(H_j^*(1+K)d/t)=O(1/L)`$, giving $`|f_j(z)|\ll f_j(t)`$. Two differentiations, followed by (8) and $`H_j^*\le L^2`$, yield

```math
|f_j''(z)|
\ll f_j(t)(H_j^*+(H_j^*)^2)(1+K)^2/t^2
\ll (L^4/t) f_j'(t).
```

Let $`B=\sum_{j\in\mathcal I}f_j'(t)\ge0`$. Cauchy's estimates applied to the analytic error in (7) give

```math
A_-'(t)=B+O(L^9/t),\qquad
\sup_{|z-t|\le\delta}|A_-''(z)|
\ll (L^4/t)B+L^{13}/t^2.
```

Since $`L^9/t=o(t^{-3/2})`$, (6) implies $`-A_0'(t)\gg t^{-3/2}+B`$ and $`\sup|A_0''|\ll L^{13}(-A_0'(t))/t`$. The error in (2) is $`O(\sqrt t\,L^{13})+o(1)`$ times the magnitude of its leading term. The same bound suffices in the two smaller ranges of $`K`$ by Section 2. Thus $`\Delta V_r(m)\gt 0`$ uniformly for $`K\le CL`$ once $`m`$ is sufficiently large. This covers the sizes where the two contributions to $`D_k(n)`$ are close enough to cancel.

## 4. Uniformity in the hook length

The stable comparison, derived by counting the cells outside the marked hook, has three consequences used here. First, there is a strictly increasing sequence $`F_m`$ such that $`V_r(m)=F_m-r`$ whenever $`r\ge m+1`$. Second, $`\Delta V_r(m)\gt 0`$ whenever $`r\ge10\sqrt{m+1}\,[1+\log(m+2)]`$. Third, for $`a=\pi/\sqrt6`$ and a sufficiently large absolute $`C_1`$,

```math
\Delta V_r(m)\sim\frac{3}{8a}\,\frac{\log m}{\sqrt m}
\qquad\bigl(r\ge C_1\sqrt{m+2}\log(m+2)\bigr)
```

uniformly as $`m\to\infty`$. These statements follow from the stable convolution with ordinary partitions and an exponentially small estimate for the diagrams excluded by its boundary conditions. [Stable comparison and its asymptotic](increments-lemmas.md)

Because $`1/t=\sqrt{(2m+1)/\lambda}`$ and $`L=\tfrac12\log((2m+1)/\lambda)`$, fix $`C`$ large enough that $`K\gt CL`$ implies both quantitative stable hypotheses for all sufficiently large $`m`$. Sections 1–3 cover $`K\le CL`$, so a single $`m_0`$ works for every $`k`$. For each $`m\lt m_0`$, all $`r\ge m+2`$ give the same strictly positive increment $`F_{m+1}-F_m`$. Hence the possible exceptions occupy a finite rectangle in $`(r,m)`$. This proves Theorem 1.

At size $`k+1`$, a hook covering the diagram can have any odd first-row length from 1 to $`k+1`$, with every subsequent row of length 1. This gives $`H_{k+1}(k+1)=r+1`$. A hook missing exactly one cell starts either in the second row of the single column or the second column of the single row. Indeed a corner hook leaves an even number of cells outside it, and elsewhere the single outside cell must lie above the mark or to its left. Thus $`H_k(k+1)=2`$ and $`D_k(k+1)=1-r\lt 0`$. Each fixed even $`k`$ is eventually positive. Strict increase along a whole row therefore forces its negative odd sizes to form an initial segment and permits at most one odd zero after that segment. [Eventual positivity for fixed hook lengths](supplement.md)

## 5. The sharp minimum

Divide $`\Delta V_r(m)`$ by $`c_0t^{3/2}/\lambda`$. If $`K`$ stays in a compact subinterval of $`(0,\infty)`$, equations (1), (2) and (4) give $`h(K)+o(1)`$ for the resulting quotient. We check the two ends of the parameter range to justify taking a minimum over all $`k`$.

If $`K\to0`$, the small-parameter expansion gives

```math
\frac{-A_+'(t)}{c_0t^{-3/2}}
=\frac{3\alpha}{2t}+\frac14+\frac{(k+9/8)\alpha}{2}
+O(K)+o(1).
```

The pole and its constant correction have nonnegative contributions. The transfer in (2) has relative error $`o(1)`$ uniformly even when $`\alpha/t`$ grows. Thus the liminf of the quotient is at least $`1/4`$.

If $`K\to\infty`$ and $`K\le L/64`$, (4) gives the limit $`1/2`$. On $`L/64\le K\le CL`$, (6) gives $`1/2+o(1)`$ from the positive axis, and (7)–(8) add a nonnegative leading contribution. The derivative of their aggregate error is $`o(t^{-3/2})`$. The liminf is again at least $`1/2`$. Finally, for $`K\gt CL`$ the stable asymptotic in Section 4 gives a quotient tending to infinity, since $`(\log m)/\sqrt m`$ divided by $`t^{3/2}`$ tends to infinity.

Differentiation gives

```math
h'(v)=g'(v)\big(v\tanh(v/2)-1/2\big).
```

The factor $`v\tanh(v/2)`$ increases from zero to infinity on the positive half-line. Thus $`h`$ has a unique minimum there. Also $`h(1)\lt h(0)=1/4`$, and Section 2 gives $`h(v_*)\gt 0`$. Taking the even integer nearest $`v_*/t`$ attains the asymptotic value $`h(v_*)`$ of the normalized quotient, since adjacent choices of $`K`$ are $`2t`$ apart. The bounds at zero and infinity and the limit on each compact interval now force $`K\to v_*`$ for every sequence attaining that minimum. Conversely, the compact-interval limit gives the same asymptotic for any such sequence. The exact minimum exists for each $`m`$ by the constancy for $`r\ge m+2`$. This proves Theorem 2. The decimal coefficient in its statement is $`(c_0/\lambda)h(v_*)(\lambda/2)^{3/4}`$, and the limiting ratio $`k/\sqrt m`$ is $`v_*\sqrt{2/\lambda}`$.

## 6. The finite sign certificates and an exceptional increment

For each even $`10\le k\le384`$ let $`L_k`$ denote its last negative size. The certificates give, for all $`n\ge0`$,

```math
D_k(n)\lt 0\quad\Longleftrightarrow\quad
n\in\{k+1,k+3,\ldots,L_k\}.
```

All $`n\lt k`$ have $`D_k(n)=0`$ because a hook cannot be longer than the whole diagram. Among the remaining sizes the sole zero is $`(k,n)=(22,45)`$, immediately after $`L_{22}=43`$. Some further endpoints are $`L_{258}=1855`$, $`L_{320}=2637`$ and $`L_{384}=3559`$.

Here is how a finite computation proves the assertion about an infinite row. Choose an integer $`J`$ and write

```math
S_J(q)=\prod_{a=1}^J(1+q^a),\qquad
v_n=[q^n]S_J(q)R(q),\qquad
T_J(q)=\prod_{a\gt J}(1+q^a).
```

Then $`D_k(n)=[q^n]\,T_J(q)\sum_{e\ge0}v_e q^e`$. Suppose $`v_n\gt 0`$ for all $`n\gt B`$ and $`\sum_{e=0}^j v_e\ge0`$ for $`0\le j\le B`$. Treat each negative unit at degree $`e`$ as a label, and assign it a distinct earlier positive unit at some degree $`f\lt e`$. The prefix condition guarantees that every negative unit receives a match. At total degree $`n\gt B`$, the negative label accompanies a nonempty distinct-part partition of $`n-e`$ with parts greater than $`J`$. Increase its largest part by $`e-f`$ and use the assigned positive label. This preserves total degree. The positive label recovers the negative one, and the largest part is still unique, giving an injection. At least one positive unit of degree $`n`$ remains available with the empty partition, proving $`D_k(n)\gt 0`$ throughout the tail.

The accompanying verifier uses one product with $`J=385`$ for all 188 rows. It computes the least coefficient in the periodic tail and checks the finite prefixes and the genuine hook differences with exact integer arithmetic. The table gives every endpoint, the values at the last negative size and the next odd size, and every zero at or above the hook length. [Finite sign proof](increments-finite.md) · [Complete table](increments-signs.tsv) · [Verifier](increments-verify.py)

For an exceptional **increment**, take $`k=154`$ and $`m=573`$. The two odd sizes are 1301 and 1303. Direct coefficient extraction gives

| Quantity | Value |
| --- | ---: |
| $`D_{154}(1301)`$ | 477750402693347705978963 |
| $`D_{154}(1303)`$ | 503163940414307857832411 |
| $`p(573)`$ | 114721795630860408658491 |
| $`p(574)`$ | 120824433490320564237125 |

The two hook differences are positive. Comparing their normalized values by cross multiplication gives the strict reversal

```math
p(573)D_{154}(1303)-p(574)D_{154}(1301)
=-51014167606254748975270486590379783449574 .
```

This both proves $`m_0\ge574`$ and forces any uniform even starting hook length for whole-row strict increase to be at least 156. The remaining sign question is whether an odd size with nonnegative difference can ever be followed by an odd size with negative difference. Any such step must have $`k\ge386`$ by the finite sign certificates, $`m\lt m_0`$ by Theorem 1 and $`k\le2m+2`$ by the stable adjacent comparison. The full list of exceptional increments and an explicit upper bound for $`m_0`$ remain undetermined.
