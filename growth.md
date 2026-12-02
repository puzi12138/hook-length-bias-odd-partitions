# The growth of the last negative hook difference in odd partitions

**English** · [简体中文](growth.zh-CN.md) · [Counterexample at size 13](README.md) · [Exact signs and finite certificates](supplement.md)

Let $`L_{\rm neg}(k)`$ be the largest size at which cells of hook length $`k+1`$ outnumber those of hook length $`k`$ across all partitions into odd parts. For even $`k\ge10`$ this maximum exists. As $`k`$ tends to infinity through even values, we prove

```math
L_{\rm neg}(k)-k=\Theta\!\left(\frac{k^2}{(\log k)^2}\right).
```

The two bounds describe different parts of the sign pattern. Up to a sufficiently small constant times this scale, successive sizes above $`k`$ alternate strictly in sign, starting with a negative difference at $`k+1`$. Above a sufficiently large constant times the scale, every difference is strictly positive. The leading constant for the last negative size and the signs throughout the intervening range remain open.

The fixed-hook asymptotics of Craig, Locus Dawsey and Han imply eventual positivity for each fixed even $`k`$. The first supplement gives a terminating calculation of the last negative size for each even $`k\ge10`$. Here both bounds hold with absolute constants as $`k`$ varies. [Fixed-hook asymptotics, Theorems 1.4 and 5.6](https://arxiv.org/html/2311.15013v2) · [Effective cutoff and exact cases](supplement.md)

## A near-quadratic interval of alternating signs

Let $`H_h(n)`$ count the cells of hook length $`h`$ in all partitions of $`n`$ into odd parts, with repetitions allowed. The hook includes the marked cell, the cells to its right in its row, and the cells below it in its column. Write $`D_k(n)=H_k(n)-H_{k+1}(n)`$. Qu and Zang asked whether $`D_k(n)\ge0`$ for every even $`k\ge8`$ and every integer $`n\ge0`$ with $`n\ne k+1`$. [Qu and Zang, Conjecture 1.7](https://arxiv.org/html/2501.13753v1#S1.Thmthm7)

For positive even $`k`$ and integer $`s\ge1`$, let $`m=\lfloor s/2\rfloor`$. There are absolute constants $`C_0,C_1>0`$ such that $`k\ge C_0\sqrt{s+1}\log(s+2)`$ implies

```math
\left|D_k(k+s)-(-1)^s\frac{k}{2}p(m)\right|
\le C_1\sqrt{s+1}\log(s+2)\,p(m). \qquad (1)
```

Here $`p(m)`$ counts unrestricted partitions of $`m`$. Consequently, there is an absolute $`c>0`$ such that for every sufficiently large even $`k`$,

```math
(-1)^sD_k(k+s)>0
\qquad\left(1\le s\le\left\lfloor\frac{c k^2}{(\log k)^2}\right\rfloor\right).
```

Write $`L_{\rm neg}(k)=\max\{n:D_k(n)<0\}`$ whenever a negative value occurs. For fixed even $`k`$ the difference is eventually positive, since the leading constants in the fixed-hook asymptotics satisfy $`\alpha_k-\alpha_{k+1}=1/(2k(k+1))>0`$. Taking the largest odd $`s`$ in the displayed interval gives $`L_{\rm neg}(k)-k=\Omega(k^2/(\log k)^2)`$ as $`k`$ tends to infinity through the even integers. [Craig, Locus Dawsey and Han, Theorem 1.4](https://arxiv.org/html/2311.15013v2#S1.Thmtheorem4) · [Theorem 5.6](https://arxiv.org/html/2311.15013v2#S5.Thmtheorem6)

### The top-left cell

Let $`d=n-h`$ count the cells outside a marked hook and let $`Q(v)`$ count partitions of $`v`$ into odd parts. Both $`p`$ and $`Q`$ take value 1 at zero and vanish at negative indices. We use the classical estimates

```math
p(v)\asymp(v+1)^{-1}e^{\pi\sqrt{2v/3}},
\qquad Q(v)\asymp(v+1)^{-3/4}e^{\pi\sqrt{v/3}}.
```

In particular, $`Q(v)\ll(v+1)^{1/4}p(\lfloor v/2\rfloor)`$. For $`A=p`$ or $`Q`$ and $`0\le u\le v/2`$, these estimates give $`A(v-u)/A(v)\ll e^{-\gamma u/\sqrt{v+1}}`$ for some absolute $`\gamma>0`$. For $`u>v/2`$, monotonicity gives $`A(v-u)\le A(\lfloor v/2\rfloor)`$. [Hardy and Ramanujan, formula (1.41) and Section 7.1](https://ramanujan.sirinudi.org/Volumes/published/ram36.html) · [Qu and Zang, formula (3.9)](https://arxiv.org/html/2501.13753v1#S3.E9)

For a mark in the top-left cell, each lower row of odd length $`Y`$ contributes $`Y-1`$ cells outside the hook. Thus $`d=2m`$ is even. Replace each lower row of length at least 3 by $`(Y-1)/2`$ to obtain a partition $`\mu`$ of $`m`$. Let $`M`$ be its largest part and $`\ell`$ its number of parts, both zero for the empty partition. Each odd top-row length $`L`$ in $`[2M+1,h-\ell]`$ reconstructs one diagram, with $`h-\ell-L`$ lower rows of length 1. The resulting corner count, including empty intervals, is

```math
C_h(2m)=\sum_{\mu\vdash m}\max\left\{0,\left\lfloor\frac{h-\ell+1}{2}\right\rfloor-M\right\}.
```

Each summand differs from $`h/2`$ by at most $`M+(\ell+1)/2`$, even after taking the positive part. Conjugation gives $`M`$ and $`\ell`$ the same average. For $`T=B\sqrt{m+1}\log(m+2)`$, deleting a part of size $`v`$ gives $`\sum_{\mu\vdash m}M\le T p(m)+\sum_{v>T}v p(m-v)`$. The preceding ratio estimates bound this last sum by $`O(p(m))`$ for sufficiently large absolute $`B`$. Hence, uniformly in $`h\ge1`$,

```math
C_h(2m)=\frac h2p(m)+O\!\left(\sqrt{m+1}\log(m+2)\,p(m)\right),
\qquad C_h(2m+1)=0.
```

### A Lambert series for the first column below the top row

Let $`z`$ record $`d`$, put $`x=z^2`$, and write $`(a;x)_r=\prod_{i=0}^{r-1}(1-ax^i)`$. Use $`E(z)=1/(x;x)_\infty`$ for the generating function of even parts and $`O(z)`$ for that of odd parts. All products are formal power series.

Suppose the marked row has length $`2r+1`$ and has $`a\ge1`$ rows above it. Each upper row has odd length at least $`2r+1`$. Subtract $`2r+1`$ from each upper row and halve the remainders to get a partition with at most $`a`$ parts. Thus those rows contribute $`z^a x^{ra}/(x;x)_a`$. Equal lengths on either side of the mark are allowed. The mark is in row $`a+1`$, so equal rows cause no ambiguity. Each lower row longer than 1 contributes an even weight from 2 to $`2r`$. For fixed $`h`$, the leg length determines how many lower rows of length 1 to add. Relaxing the requirement that this number be nonnegative gives a coefficientwise upper bound for the series counting these marks.

```math
\sum_{a\ge1,\,r\ge0}\frac{z^a x^{ra}}{(x;x)_a(x;x)_r}
=E(z)\sum_{a\ge1}\frac{z^a}{1-x^a}. \qquad (2)
```

Indeed $`\sum_{r\ge0}y^r/(x;x)_r=1/(y;x)_\infty`$ by expansion in the number of parts. At $`y=x^a`$, the product $`(x;x)_a(x^a;x)_\infty`$ equals $`(1-x^a)(x;x)_\infty`$.

The coefficient of $`z^d`$ sums $`p((d-w)/2)`$ over $`w=a(2t+1)\le d`$ of the same parity as $`d`$, with $`a\ge1`$ and $`t\ge0`$. Write $`m_d=\lfloor d/2\rfloor`$. For $`w\le d/2`$, each term is $`O(p(m_d)e^{-uw})`$ with $`u=\gamma'/\sqrt{d+1}`$ for an absolute $`\gamma'>0`$. The sum of the exponential weights is bounded by

```math
\sum_{a\ge1}\frac{e^{-ua}}{1-e^{-2ua}}
\ll 1+u^{-1}\log(2+u^{-1}).
```

For $`a\le1/u`$ use $`1-e^{-2ua}\gg ua`$ and sum $`1/a`$ up to $`1/u`$. The remaining tail is geometric. For $`w>d/2`$ there are at most $`(d+1)^2`$ pairs $`(a,t)`$, each contributing at most $`p(\lfloor d/4\rfloor)`$. The partition estimates absorb this tail. The first column below the top row therefore contributes $`O(\sqrt{d+1}\log(d+2)\,p(m_d))`$ uniformly in $`h`$.

### Cancellation between adjacent columns

For a mark in column $`j\ge2`$, let $`b`$ lower rows reach that column, with odd lengths $`Y_1,\ldots,Y_b`$. The remaining lower rows are shorter than $`j`$. Let $`U`$ be the total length of the rows above the mark and $`V`$ that of the short lower rows. The marked row length $`L`$ and hook complement satisfy

```math
L=h+j-1-b,\qquad d=U+j-1+\sum_{i=1}^{b}(Y_i-1)+V.
```

First count data for a marked top row with $`U=0`$. Require $`L`$ to be odd and defer the inequalities $`L\ge j`$ and $`L\ge Y_i`$. In columns $`2r`$ and $`2r+1`$ the short rows have the same generating function $`T_r=1/(z;x)_r`$. The leg weights $`Y_i-1`$ are even and at least $`2r`$. Denote their generating functions with an even or odd number of parts by $`E_r`$ or $`I_r`$. The congruence $`b\equiv h+j\pmod 2`$ gives $`z^{2r-1}T_rE_r+z^{2r}T_rI_r`$ when $`h=k`$ is even. When $`h=k+1`$, interchange $`E_r`$ and $`I_r`$. At the common size $`k+s`$, the second count uses degree $`s-1`$. Multiplying its series by $`z`$ makes both odd-leg terms equal to $`z^{2r}T_rI_r`$, so they cancel. The difference for the relaxed data is

```math
J_s=[z^s]\sum_{r\ge1}z^{2r-1}(1-z^2)T_rE_r.
```

The coefficients of $`(1-z^2)T_r`$ are nonnegative because $`T_r`$ contains $`1/(1-z)`$. Thus replacing $`E_r`$ by $`E_r+I_r`$ gives an upper bound. Put $`F_r=T_r/(x^{r+1};x)_\infty`$ and $`T_0=1`$. Direct subtraction gives $`F_r-F_{r-1}=z^{2r-1}(1-z)T_r(E_r+I_r)`$. Since $`F_0=E(z)`$ and $`F_r`$ tends coefficientwise to $`O(z)`$, telescoping yields

```math
0\le J_s\le[z^s](1+z)(O(z)-E(z))\le 2Q(s).
```

### The cost of restoring the row-length conditions

To recover the actual count in columns $`j\ge2`$, add the genuine marks with a row above them and remove the relaxed data that violate a row-length condition. Both sets are empty when $`h\ge d`$. A row above the mark gives $`d\ge j-1+L+2b=h+2j-2+b>h`$. In the relaxed data, if $`b=0`$ then $`L=h+j-1\ge j`$. If $`b>0`$, a failure forces some $`Y_i>L`$, including when $`L<j`$. Oddness gives $`Y_i\ge L+2`$ and therefore $`d\ge j-1+(L+1)+2(b-1)=h+2j+b-3>h`$.

Suppose $`8\le h<d`$ and fix $`j,b`$. In either exceptional set replace each $`Y_i`$ by $`Y_i-2`$, retaining the short rows and any upper rows. The result is an odd-part partition of $`v=d-j+1-b`$. For a genuine mark, the parts at least $`L`$ recover exactly the upper rows, including those of length $`L`$. Their number gives the marked row index upon adding one. Among the rest, the largest $`b`$ parts recover the leg rows on adding 2 to each. Indeed, if $`w`$ is the least odd integer at least $`j`$, the shortened legs are at least $`w-2`$ and the short rows at most $`w-2`$. Equal parts at this boundary give the same two recovered multisets. For relaxed data there are no upper rows, so take the largest $`b`$ parts of the entire output. This inverse also works if $`L<j`$ or $`L<0`$.

If $`b\ge h/2`$, the entire encoded weight satisfies $`v\le d-h/2`$, giving at most $`Q(d-\lfloor h/4\rfloor)`$ images in each set. If $`b<h/2`$, then $`L=h+j-1-b>h/2`$ and $`L\ge j`$. A genuine mark in the exceptional set contributes an upper row of length at least $`L`$. An invalid relaxed choice has some $`Y_i>L`$, so its output contains $`Y_i-2\ge L`$. Deleting a largest part leaves weight at most $`d-\lfloor h/4\rfloor`$. Recording its size costs at most $`d+1`$ choices. Thus in each set both cases have the common bound $`(d+1)Q(d-\lfloor h/4\rfloor)`$ for fixed $`j,b`$. There are at most $`(d+1)^2`$ such pairs since $`j-1+2b\le d`$. The total number of exceptions is

```math
O\!\left((d+1)^3Q(d)\exp\!\left(-\frac{c_3h}{\sqrt{d+1}}\right)\right) \qquad (3)
```

for an absolute $`c_3>0`$, by the ratio estimate with $`u=\lfloor h/4\rfloor\le d/2`$. Choose $`C_0`$ so that $`C_0\log 2\ge8`$ and $`c_3C_0\ge4`$. When $`h\ge C_0\sqrt{d+1}\log(d+2)`$, (3) is $`O(p(m_d))`$ because $`Q(d)\ll(d+1)^{1/4}p(m_d)`$. For $`d=0`$ and throughout $`h\ge d`$ the exception count is zero.

Finally take $`(h,d)=(k,s)`$ and $`(k+1,s-1)`$. Exactly one complement has size $`2m`$, so the corner contributes the signed main term in (1), up to its stated error and at most $`p(m)/2`$ from replacing $`k+1`$ by $`k`$. Equation (2) bounds the other first-column marks. The remaining columns contribute $`J_s`$ plus a signed correction. Its absolute value is at most the sum of four exception counts, two for each parameter pair. Equation (3) bounds each count. The relaxed term satisfies $`J_s\le 2Q(s)`$ and $`2Q(s)\ll(s+1)^{1/4}p(m)`$. This proves (1). For fixed $`c>0`$, monotonicity in $`s`$ gives $`\sqrt{s+1}\log(s+2)\le(2\sqrt c+o(1))k`$ uniformly for $`1\le s\le c k^2/(\log k)^2`$. Choose $`2\sqrt c<\min\{1/C_0,1/(2C_1)\}`$. For all sufficiently large even $`k`$, (1) then applies and its error is strictly smaller than the main term in absolute value.

## The matching upper bound

We prove that $`D_k(n)>0`$ for every $`n\ge Bk^2/(\log k)^2`$ and every sufficiently large even $`k`$, with an absolute constant $`B`$. All logarithms are natural.

### A finite sum for the normalized hook-length difference

Write $`k=2r`$. Let $`Q(n)`$ count partitions into odd parts, and set $`S(n)=\sum_{j=0}^nQ(j)`$ and $`O(q)=\sum_{n\ge0}Q(n)q^n=\prod_{j\ge1}(1+q^j)`$. Use $`O(q)R_h(q)=\sum_{n\ge0}H_h(n)q^n`$ to define $`R_h`$, and write $`R=R_k-R_{k+1}`$. Put $`q=e^{-z}`$ and $`x=q^2`$. Denote the Gaussian binomial by $`\binom{a}{i}_{\!x}`$ and write $`(q;x)_i=\prod_{v=0}^{i-1}(1-qx^v)`$. Define

```math
B_A=\frac{q^A}{1-q^{2A}}=\frac1{2\sinh(Az)},\qquad w_i=\frac{1-q}{1-q^{2i+2}}.
```

```math
G(A,i)=q^{A+i}\binom{A-1}{i}_{\!x}(q;x)_i\qquad(0\le i\lt A).
```

To keep track of the indices, put $`X_i=G(k-i,i)`$, $`Y_i=G(k-1-i,i)`$ and $`Z_i=G(r,i)`$. Then the following identity holds.

```math
R=B_r-B_k-B_{k+1}+\sum_{i=0}^{r-1}\bigl(X_i-Y_i+w_i(X_i+Y_i-Z_i)\bigr).
```

For a marked cell with leg length $`b`$ and arm length $`2i`$, set $`A=b+i+1`$. The marked-hook generating function gives the normalized contribution

```math
F_{A,i}=x^i\binom{A-1}{i}_{\!x}\sum_{j=0}^i(-1)^j x^{\binom j2}\binom{i}{j}_{\!x}\frac{q^{A-i+j}}{1-x^{A-i+j}}.
```

To derive this formula, let $`d`$ be the smallest odd integer at least as large as the marked column index. The marked row has length $`d+2i`$. The $`b`$ lower rows reaching that column have lengths in $`d,d+2,\ldots,d+2i`$. Together with the marked row, they contribute $`q^{2i+d(b+1)}\binom{b+i}{i}_{\!x}`$. The remaining rows have length less than $`d`$ or at least $`d+2i`$, with all remaining rows of the marked length placed above the mark. Dividing out $`O(q)`$ leaves the factor $`\prod_{v=0}^{i-1}(1-q^d x^v)`$. Expand it by the finite $`q`$-binomial identity, then sum over $`d=1,3,\ldots`$ to obtain $`F_{A,i}`$ for the even arm. For an odd arm $`2i+1`$, the values of $`d`$ start at 3. The omitted $`d=1`$ term is $`G(A,i)`$, so the contribution is $`F_{A,i}-G(A,i)`$. [Craig, Locus Dawsey and Han, marked-hook generating function](https://arxiv.org/html/2311.15013v2#S2) · [Qu and Zang, Theorem 3.1](https://arxiv.org/html/2501.13753v1#S3)

We also have $`F_{A,0}=B_A`$ and $`F_{A,i}-F_{A,i+1}=w_iG(A,i)`$, the latter for $`0\le i\le A-2`$. In $`F_{A,i+1}`$, pair the term indexed by $`j+1`$ with the term of $`F_{A,i}`$ indexed by $`j`$. The ratio of the former numerator to the latter is $`-x^{j+1}(1-x^{A-i-1})/(1-x^{j+1})`$. Subtracting the former term from the latter introduces the factor $`(1-x^{A-i+j})/(1-x^{j+1})`$, which cancels the original denominator. Use $`\binom{i}{j}_{\!x}/(1-x^{j+1})=\binom{i+1}{j+1}_{\!x}/(1-x^{i+1})`$ and include the unpaired term of index zero. The finite $`q`$-binomial identity turns the resulting alternating sum into $`\prod_{v=0}^i(1-q^{-1}x^v)`$. Extracting its first factor gives the one-step identity.

Pair each even arm of $`R_k`$ of length $`2i`$ with the odd arm of $`R_{k+1}`$ of length $`2i+1`$. Subtracting the correction from the old odd arm gives $`X_i-Y_i`$. For $`0\le i\le r-2`$, the residual term $`F_{k-1-i,i}`$ of the old odd arm is two steps from the new even arm of length $`2(i+2)`$. These steps contribute $`w_iY_i+w_{i+1}G(k-1-i,i+1)`$. The three boundary terms give $`F_{r,r-1}-F_{k+1,0}-F_{k,1}`$. Expand them using the one-step identity, then shift the index in the second step. The added endpoint terms $`w_{r-1}Y_{r-1}`$ and $`-w_{r-1}Z_{r-1}`$ cancel, giving the stated finite sum. This includes the empty sum when $`r=1`$.

### Bounds on the coefficient circle

Take $`t=\pi/\sqrt{12n}`$, $`\rho=e^{-t}`$ and $`q=\rho e^{\mathrm i\theta}`$, so that $`z=t-\mathrm i\theta`$. Write $`K=kt`$ and initially assume $`K\le\log(1/t)/200`$. We consider $`t\to0`$, with $`k\ll t^{-1}\log(1/t)`$ throughout. Cauchy’s coefficient integral will use the bounds

```math
e^{nt}O(\rho)t^{3/2}\ll Q(n),
```

```math
\frac{|O(\rho e^{\mathrm i\theta})|}{O(\rho)}\le\exp\!\left[-c\min\!\left(\frac{\theta^2}{t^3},\frac1t\right)\right]\qquad(|\theta|\le\pi).
```

The first bound follows from $`\log O(\rho)\le t^{-1}\int_0^\infty\log(1+e^{-v})\,dv=\pi^2/(12t)`$ and the classical estimate $`Q(n)\asymp n^{-3/4}\exp(\pi\sqrt{n/3})`$. For the second, apply to each factor with $`0<u<1`$ the inequality $`\log(|1+ue^{\mathrm i\phi}|/(1+u))\le-u(1-\cos\phi)/4`$. With $`u=\rho^j`$, summing the geometric series gives

```math
\sum_{j\ge1}\rho^j(1-\cos j\theta)=\frac{\rho(1+\rho)(1-\cos\theta)}{(1-\rho)((1-\rho)^2+2\rho(1-\cos\theta))}.
```

Since $`1-\cos\theta\asymp\theta^2`$ for $`|\theta|\le\pi`$, this gives the required decay. On the central arc $`|\theta|\le t^{4/3}`$, a function bounded in modulus by $`\varepsilon`$, after multiplication by $`O(q)`$, contributes at most $`C\varepsilon Q(n)`$ to the coefficient integral because $`\int_{\mathbb R}e^{-c\theta^2/t^3}\,d\theta\ll t^{3/2}`$. [Hardy and Ramanujan, asymptotics for partitions into odd parts](https://ramanujan.sirinudi.org/Volumes/published/ram36.html)

Set $`I=\lfloor t^{-1/20}\rfloor`$. The product formula for the Gaussian binomial gives

```math
G(A,i)=q^{A+i}\prod_{v=1}^i\frac{1-q^{2v-1}}{1-q^{2v}}\prod_{j=A-i}^{A-1}(1-q^{2j}).
```

At the positive real point $`q=\rho`$, the first product is at most one. All terms of the finite sum have $`A\le k`$, so $`0\le G(A,i;\rho)\le(1-e^{-2K})^i`$. Moreover, $`O(q)G(A,i;q)`$ has nonnegative coefficients. Indeed, Euler’s identity gives $`O(q)=\prod_{j\ {\rm odd}}(1-q^j)^{-1}`$, and $`(q;x)_i`$ cancels its first $`i`$ odd factors. The Gaussian binomial also has nonnegative coefficients. Thus on the entire circle

```math
|O(q)G(A,i;q)|\le O(\rho)\exp(-i e^{-2K}).
```

For $`i>I`$, we have $`I e^{-2K}\gg t^{-1/25}`$. Even after allowing the weight bound $`|w_i|\le2/(1-\rho^2)\ll1/t`$ and summing $`O(k)`$ terms, the result divided by $`O(\rho)`$ is smaller than every fixed positive power of $`t`$. Cauchy’s integral therefore bounds the coefficient error from discarding these terms by $`O_a(t^a Q(n))`$, for every fixed $`a>0`$. Retain the terms with $`i\le I`$ and denote the resulting rational function by $`R^{\le I}`$. It includes all three $`B_A`$ terms.

On the rest of the circle, where $`|\theta|\ge t^{4/3}`$, we have $`|O(q)|/O(\rho)\le e^{-ct^{-1/3}}`$. For $`i\le I`$, the bound $`|G(A,i;q)|\le2^i\binom{A-1}{i}\le(2k)^I`$ holds, and each of the three $`B_A`$ has modulus $`O(1/t)`$. Since $`I\log(2k)=o(t^{-1/3})`$, the contribution of this arc to the coefficient of $`O(q)R^{\le I}(q)`$ is $`O_a(t^a Q(n))`$. The same bound holds for $`O(q)`$ multiplied by any comparison function of modulus $`O(1/t)`$.

### The range where $`K`$ is close to zero

Take $`0<K\le\eta`$, with the fixed constant $`\eta>0`$ to be chosen below. On the central arc, $`|z|\le2t`$. The bound $`|1-e^{-uz}|\le u|z|`$ and the nonnegative coefficients of the Gaussian binomial give

```math
|G(A,i;q)|\le\binom{A-1}{i}|z|^i\prod_{v=1}^i(2v-1)\le(2k|z|)^i.
```

Choose $`\eta`$ small enough that $`2k|z|\le1/2`$ and that $`|(2i+2)z|`$ is sufficiently small to give $`|w_i|\ll1/(i+1)`$. The sum of all terms with $`i\ge1`$ on the central arc is $`O(k|z|)`$. For $`i=0`$ we have $`G(A,0)=q^A`$ and $`w_0=1/(1+q)`$, and hence $`X_0-Y_0+w_0(X_0+Y_0-Z_0)=1/2+O(k|z|)`$. Also, $`B_A=1/(2Az)+O(A|z|)`$. Write $`\alpha=1/[2k(k+1)]`$. Since $`2r=k`$, the pole terms of the three $`B_A`$ combine to give $`\alpha/z`$. Thus on the central arc

```math
R^{\le I}(e^{-z})=\frac{\alpha}{1-e^{-z}}+\frac{1-\alpha}{2}+O(kt).
```

Here we used $`1/(1-e^{-z})=1/z+1/2+O(|z|)`$. The comparison function is $`O(1/t)`$ on the full circle. After multiplication by $`O(q)`$, its coefficient of degree $`n`$ is $`\alpha S(n)+(1-\alpha)Q(n)/2`$. For even $`k\ge2`$, the second summand is at least $`11Q(n)/24`$. The central and outer arc estimates give a total error of $`O(KQ(n))+O(tQ(n))`$, with constants uniform in a fixed small interval $`0<K\le\eta_0`$. First decrease $`\eta`$, then take $`t`$ sufficiently small. This gives $`D_k(n)>0`$.

### The range $`\eta\le K\le\log(1/t)/200`$

In this range $`r-1\ge I`$ for all sufficiently small $`t`$. Define $`g_i=\binom{2i}{i}/4^i`$. On the central arc, approximate $`X_i,Y_i`$ using $`A_0=k`$, and approximate $`Z_i`$ using $`A_0=r`$. Write $`v=e^{-A_0t}`$. For $`i\le I`$, we have

```math
G(A,i;q)=v g_i(1-v^2)^i+O\big((i+1)^2t+(i+1)Kt^{1/3}\big).
```

Indeed, $`|A-A_0|\le i+1`$ and $`k|\theta|\le Kt^{1/3}`$ give $`q^{A+i}=v+O((i+1)t+Kt^{1/3})`$. From $`1-e^{-y}=y(1+O(|y|))`$, the product of the first $`i`$ ratios in the product formula is $`g_i(1+O((i+1)^2t))`$. In the second product, each factor differs from $`1-v^2`$ by at most $`C((i+1)t+Kt^{1/3})`$. Its modulus is at most one plus the same error. Since $`I^2t+IKt^{1/3}=o(1)`$, all partial products that occur during replacement are bounded by an absolute constant. Telescoping over these $`i`$ factors gives the stated error. The same expansion yields $`w_i=(1+O((i+1)t))/(2(i+1))`$. Summing the replacement errors over the retained terms gives

```math
O(I^3t+I^2Kt^{1/3})=O(t^{1/6}).
```

We can replace $`B_r,B_k,B_{k+1}`$ by $`B(K/2),B(K),B(K)`$, respectively, where $`B(u)=1/(2\sinh u)`$. In the half-plane $`\Re u\ge\eta/2`$, the derivative $`B'`$ is bounded. The total error in these three replacements is $`O_\eta(t+Kt^{1/3})`$, within the preceding bound. Extend the model sums from $`i\le I`$ to infinity. As $`0\le 1-v^2\le1-e^{-2K}`$, the added geometric tail is bounded by $`e^{2K}\exp(-I e^{-2K})`$.

The two model terms in $`X_i-Y_i`$ cancel. To sum the remaining terms, integrate the generating function $`\sum_{i\ge0}g_i y^i=(1-y)^{-1/2}`$ once. For $`0<v<1`$, this gives

```math
\sum_{i\ge0}\frac{v g_i(1-v^2)^i}{2(i+1)}=\frac{v}{1+v}.
```

Let $`f(u)=1/(1+e^u)`$. The model sum with weights $`w_i`$ is therefore $`2f(K)-f(K/2)`$. The identity $`B(u)-f(u)=1/(e^{2u}-1)`$ gives

```math
B(K/2)-2B(K)+2f(K)-f(K/2)=f(K).
```

Consequently, the retained rational function satisfies $`R^{\le I}(q)=f(K)+O_\eta(t^{1/6})`$ on the central arc. The comparison term $`f(K)`$ is independent of $`\theta`$, so after multiplication by $`O(q)`$ its full coefficient is exactly $`f(K)Q(n)`$. Adding the errors from the central arc, the rest of the circle and the discarded tail gives the uniform estimate

```math
\frac{D_k(n)}{Q(n)}=\frac1{1+e^K}+O_\eta(t^{1/6}).
```

Since $`1/(1+e^K)\ge e^{-K}/2\ge t^{1/200}/2`$, the hook-length difference is strictly positive throughout this range for sufficiently small positive values of the circle parameter.

Finally, suppose that $`n\ge Bk^2/(\log k)^2`$ and that $`k`$ is sufficiently large. Then $`kt\le\pi\log k/\sqrt{12B}`$ and $`\log(1/t)\ge\log k-\log\log k+O(1)\ge(\log k)/2`$. Choosing the absolute constant $`B`$ sufficiently large gives $`kt\le\log(1/t)/200`$. The two ranges above now cover every such $`n`$. The lower bound gives, throughout $`1\le s\le c k^2/(\log k)^2`$, a negative difference at every odd offset $`s`$, namely $`D_k(k+s)<0`$. Combined with the strict positivity just proved, this yields the stated order of growth.
