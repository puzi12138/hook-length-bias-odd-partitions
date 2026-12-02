# Hook differences in odd partitions

**English** · [简体中文](supplement.zh-CN.md) · [Counterexample at size 13](README.md)

The second supplement determines the growth order of the last negative size as $`k`$ increases through even values. [Matching lower and upper bounds](growth.md)

Let $`H_h(n)`$ count cells of hook length $`h`$ among all partitions of $`n`$ into odd parts, with repetitions allowed. Write $`D_k(n)=H_k(n)-H_{k+1}(n)`$. Qu and Zang proved $`D_k(n)\ge0`$ away from $`n=k+1`$ for $`k=4,6`$, and asked whether the same holds for every even $`k\ge8`$. We prove it for $`k=8`$ and give a counterexample for every even $`k\ge10`$. For the latter parameters we study the last size at which the difference is negative. [Qu and Zang, Theorems 1.5–1.6 and Conjecture 1.7](https://arxiv.org/html/2501.13753v1#S1)

## A counterexample for every even index from ten onward

Take $`n=k+3`$ with $`k\ge4`$ even. If the marked cell is in column $`j`$, the cells outside its hook consist of the $`j-1`$ cells to its left, all rows above it, all but one cell in each lower row reaching column $`j`$, and every cell of the shorter lower rows. This partitions the two or three cells outside a hook of length $`k+1`$ or $`k`$ as follows.

| Hook length | Column 1 | Column 2 | Column 3 | Column 4 | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| $`k`$ | 3 | 1 | 0 | 1 | 5 |
| $`k+1`$ | $`k/2`$ | 0 | 1 | 0 | $`k/2+1`$ |

In column 1 the contribution outside the hook from each lower row is even. For three outside cells the upper rows have total size 1 or 3. Size 1 forces every row to have length 1 and gives only one outside cell. For size 3 the upper rows are $`(3)`$ or $`(1,1,1)`$ and the lower rows all have length 1. The marked row can have length 1 or 3 in the first case, and length 1 in the second. For two outside cells, either the upper rows are $`(1,1)`$ and the whole diagram is a column, or the marked cell is at the top. In the latter case exactly one lower row has length 3 and the others have length 1. The marked row has odd length from 3 through $`k-1`$.

In columns $`j\ge2`$ an upper row would already take the outside count to at least four. A lower row reaching the mark is possible within this budget only for $`j=2`$ and three outside cells, with a single lower row of length 3. The resulting size would be even. Thus the mark is in the top row and all lower rows have length less than $`j`$. With three outside cells the possibilities are column 2 in $`(n-2,1,1)`$ and column 4 in $`(n)`$. With two outside cells only column 3 in $`(n)`$ is possible. This proves the table and gives

```math
D_k(k+3)=4-\frac{k}{2}.
```

## A rational function for marked cells

Let $`Q(n)`$ count odd partitions, equivalently partitions into distinct parts. Let $`O(q)`$ be their generating function and let $`R_h`$ be the normalized marked-cell series.

```math
O(q)=\prod_{s\ge1,\ s\ {\rm odd}}(1-q^s)^{-1}=\prod_{s\ge1}(1+q^s).
```

```math
O(q)R_h(q)=\sum_{n\ge0}H_h(n)q^n.
```

The rational formula used below is an arm-length form of the generating function of Craig, Locus Dawsey and Han. Write $`G(u,v)`$ for the Gaussian binomial with upper index $`u`$, lower index $`v`$ and base $`q^2`$. Fix arm length $`a`$, leg length $`b=h-1-a`$, and put $`t=\lfloor a/2\rfloor`$, $`s=1+2(a\bmod 2)`$. If the marked row has length $`L`$, the smallest odd length reaching its column is $`c=L-2t`$. Thus $`c`$ ranges over $`s,s+2,\ldots`$. The following expression is summed over these finitely many arm lengths. [Craig, Locus Dawsey and Han, Section 2](https://arxiv.org/html/2311.15013v2#S2) · [Qu and Zang, Theorem 3.1](https://arxiv.org/html/2501.13753v1#S3)

```math
R_h(q)=\sum_{a=0}^{h-1}G(b+t,t)\sum_{j=0}^{t}
\frac{(-1)^j G(t,j)\,q^{2t+s u+j(j-1)}}{1-q^{2u}},
\quad u=b+1+j.
```

Indeed, subtract $`c`$ from each of the $`b`$ lower rows reaching the mark and divide by 2. Their residual diagram fits a rectangle of height $`b`$ and width $`t`$, with weight enumerator $`G(b+t,t)`$ in base $`q^2`$. The rows above the mark have lengths at least $`L`$, and the remaining lower rows have lengths below $`c`$. Dividing these two unrestricted row factors by $`O(q)`$ leaves the product below. The specified marked row and the baseline lengths of the legs contribute $`q^{2t+c(b+1)}`$.

```math
\prod_{i=0}^{t-1}(1-q^{c+2i})
=\sum_{j=0}^{t}(-1)^j q^{cj+j(j-1)}G(t,j).
```

Summing over $`c`$ gives the displayed denominator. Equal rows cause no ambiguity because their positions above or below the marked row are specified. All denominators have $`1\le u\le h`$.

## Finite certificates and exact signs for $`8\le k\le20`$

The signs of $`D_k(n)=H_k(n)-H_{k+1}(n)`$ can be determined for every $`n`$ in each of the seven even cases below. Write $`R_h`$ for the normalized hook generating function from the preceding section. Euler’s identity expresses the odd-part generating function as $`\prod_{j\ge1}(1+q^j)`$. For a chosen $`m`$, set

```math
T_m(q)=\prod_{j\gt m}(1+q^j),\qquad V(q)=(R_k(q)-R_{k+1}(q))\prod_{j=1}^{m}(1+q^j).
```

Then $`\sum_{n\ge0}D_k(n)q^n=VT_m`$. In particular, $`D_k(n)=v_n`$ for $`0\le n\le m`$, where $`v_n=[q^n]V`$.

For each row we give a period $`p`$ such that $`K=(1-q^p)V`$ is a polynomial of degree $`d`$. To check this, clear the denominators of $`R_k`$ and $`R_{k+1}`$ with $`C=\prod_{i=1}^{k+1}(1-q^{2i})`$. Multiply $`C(R_k-R_{k+1})`$ by $`(1-q^p)\prod_{j=1}^{m}(1+q^j)`$ and divide by $`C`$ in $`\mathbb Z[q]`$. The remainder is zero in each case. Starting with $`v_n=0`$ for $`n\lt 0`$, the quotient gives the recurrence

```math
v_n=[q^n]K+v_{n-p}.
```

Thus $`v_{n+p}=v_n`$ for every $`n\ge d`$. The block from $`d`$ through $`d+p-1`$ repeats, so the signs of all coefficients of $`V`$ are determined by a finite calculation. The divisions and coefficient checks can be reproduced with the [arithmetic verifier](verify.py).

**Passing from $`V`$ to the hook counts.** Write $`t_s=[q^s]T_m`$. For $`s\ge1`$, every partition counted by $`t_s`$ is nonempty and has distinct parts greater than $`m`$. Increasing its largest part by one gives an injection into the objects counted by $`t_{s+1}`$. Hence for $`n\gt e`$,

```math
[q^n]\,q^{e-1}(1-q)T_m=t_{n-e+1}-t_{n-e}\ge0.
```

In all seven cases the negative coefficients of $`V`$ occur at isolated indices $`e\le m`$. Write $`E`$ for these indices and $`c_e=-v_e`$. The finite checks give $`v_{e-1}\ge c_e`$. In

```math
W=V-\sum_{e\in E}c_e\,q^{e-1}(1-q),
```

the coefficient at $`e`$ becomes zero and the coefficient at $`e-1`$ stays nonnegative. The pairs are disjoint, so every coefficient of $`W`$ is nonnegative. If $`n\gt m`$, the injection makes every separated term nonnegative at degree $`n`$, and the constant term of $`T_m`$ is one. It follows that $`D_k(n)\ge[q^n]W=v_n`$. In particular, strict positivity of $`v_n`$ in this range gives strict positivity of the hook difference.

### The eight- and nine-hook counts

| Quantity | Exact value |
| --- | --- |
| $`(m,p,d)`$ | $`(11,9,99)`$ |
| $`v_0,\ldots,v_7`$ | All zero |
| $`(v_8,v_9,v_{10},v_{11})`$ | $`(4,-3,4,0)`$ |
| $`\min_{12\le n\le99}v_n`$ | 1 |
| $`(v_{99},\ldots,v_{107})`$ | $`(13,14,14,13,15,15,14,15,15)`$ |

Here $`E=\{9\}`$ and $`v_8+v_9=1`$. The interval minimum and the repeating block give $`v_n\gt 0`$ for all $`n\ge12`$. Consequently $`D_8(9)=-3`$, equality holds exactly for $`0\le n\le7`$ and $`n=11`$, and $`D_8(n)\gt 0`$ at every other index.

### The six even hook lengths from 10 to 20

For each $`k`$ in the table take $`m=2k+1`$. The last column is the smallest coefficient in one repeating block of $`V`$. The negative indices of $`D_k`$ are exactly $`k+1,k+3,\ldots,\ell(k)`$. Equality holds exactly for $`0\le n\lt k`$, and every remaining coefficient is strictly positive.

| $`k`$ | $`\ell(k)`$ | $`D_k(\ell(k))`$ | $`p`$ | $`d`$ | Terminal minimum |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 10 | 15 | −1 | 55 | 323 | 9,530 |
| 12 | 19 | −2 | 39 | 416 | 107,524 |
| 14 | 23 | −3 | 105 | 610 | 1,278,224 |
| 16 | 29 | −4 | 17 | 669 | 15,790,320 |
| 18 | 33 | −5 | 171 | 988 | 200,933,914 |
| 20 | 39 | −7 | 105 | 1106 | 2,617,884,420 |

For each row, the recurrence gives $`v_0=\cdots=v_{k-1}=0`$. On $`k\le n\le d+p-1`$ the verifier finds no zeros and finds negative coefficients precisely at the stated indices. The minimum of $`v_{e-1}+v_e`$ over these indices is 1 in every row. The positive terminal minimum extends these checks to all $`n`$. Since $`\ell(k)\le m`$, the initial coefficients of $`VT_m`$ give all the listed negative values, including the value at $`\ell(k)`$. Above $`m`$, the injection and $`v_n\gt 0`$ give $`D_k(n)\gt 0`$.

## Finitely many negative differences for each fixed even hook length

### Finiteness from the known asymptotic formula

Craig, Locus Dawsey and Han prove that $`H_h(n)/M(n)\to\alpha_h`$ for each fixed $`h\ge1`$, where

```math
M(n)=\frac{3^{1/4}}{2\pi n^{1/4}}\exp\!\left(\pi\sqrt{n/3}\right),

```

```math
\alpha_h=\frac{A_h+A_{h-1}}2,
\qquad A_h=\sum_{v=\lfloor h/2\rfloor+1}^{h}\frac1v .
```

Here $`A_0=0`$. For $`k=2r`$, subtracting the two constants gives

```math
\alpha_k-\alpha_{k+1}
=\frac{A_{k-1}-A_{k+1}}2
=\frac12\left(\frac1r-\frac1{2r}-\frac1{2r+1}\right)
=\frac1{2k(k+1)}.
```

Consequently $`D_k(n)\sim M(n)/(2k(k+1))`$ as $`n\to\infty`$ with $`k`$ fixed. In particular $`D_k(n)\gt 0`$ for all sufficiently large $`n`$. Both assertions are direct corollaries of the published asymptotic and its harmonic-number formula. [Craig, Locus Dawsey and Han, Theorem 1.4](https://arxiv.org/html/2311.15013v2#S1) · [Theorem 5.6](https://arxiv.org/html/2311.15013v2#S5)

### A computable cutoff by a weight-preserving injection

**Theorem.** For every even $`k\ge2`$, the following finite calculation returns an integer $`U(k)`$ such that $`D_k(n)\gt 0`$ for every $`n\ge U(k)`$. Thus all negative differences can be found by exact coefficient extraction in the range $`0\le n\lt U(k)`$.

Put $`R=R_k-R_{k+1}`$ and take $`L`$ to be twice the least common multiple of $`1,\ldots,k+1`$. Every denominator in the arm-length formula is of the form $`1-q^{2u}`$ with $`1\le u\le k+1`$, so $`P(q)=(1-q^L)R(q)`$ is a polynomial with integer coefficients.

**Computing the increment.** At $`q=1`$, $`G(v,w)`$ becomes $`\binom vw`$ and $`(1-q)/(1-q^{2u})\to1/(2u)`$. The contribution of arm $`a`$ to $`\lim_{q\to1}(1-q)R_h(q)`$ is therefore

```math
\begin{aligned}
&\frac12\binom{b+t}{t}\sum_{j=0}^t\frac{(-1)^j\binom tj}{b+1+j}
\\[2pt]
&=\frac12\binom{b+t}{t}\int_0^1x^b(1-x)^t\,dx
=\frac1{2(b+t+1)}.
\end{aligned}
```

The first equality integrates the binomial expansion. For the second, integration by parts gives $`I(b,t)=tI(b+1,t-1)/(b+1)`$ for $`t\ge1`$ and $`I(b,0)=1/(b+1)`$, hence $`I(b,t)=b!t!/(b+t+1)!`$. The two arm lengths $`a=2t`$ and $`a=2t+1`$ give $`b+t+1=h-t`$ and $`h-1-t`$, respectively. Summing over all admissible arms gives $`(A_h+A_{h-1})/2`$. Since $`(1-q^L)/(1-q)\to L`$, we obtain the positive integer

```math
g=P(1)=\frac{L}{2k(k+1)}.
```

**Computing all negative labels.** Write $`C(q)=R(q)/(1-q)=\sum_{n\ge0}c_nq^n`$, with $`c_n=0`$ for $`n\lt 0`$. If $`d=\deg P`$, the identity $`(1-q^L)C=P/(1-q)`$ gives

```math
c_n=c_{n-L}+\sum_{j=0}^{\min(n,d)}[q^j]P \quad(n\ge0).
```

Compute through $`d+L-1`$. For each $`d\le r\lt d+L`$ the entire progression is $`c_{r+mL}=c_r+mg`$ for $`m\ge0`$. These progressions and the finite prefix give the complete set $`E=\{i\ge0:c_i\lt 0\}`$ and its total number of labels $`W=\sum_{i\in E}(-c_i)`$. Now take $`N=1+\max(\{0\}\cup\{n\ge0:c_n\le W\})`$. The second set is finite and is calculated from the same progressions. Thus $`N\ge1`$ and $`c_m\ge W+1`$ for every $`m\ge N`$.

**Transferring the bound to the hook counts.** Let $`\mathcal A`$ be the positive integers with all powers of two removed, including $`1=2^0`$. Binary expansion of the multiplicity of an odd part $`v`$ identifies a partition into odd parts with a set of distinct positive integers $`2^av`$. Removing the factors associated with $`v=1`$ removes $`\prod_{a\ge0}(1+q^{2^a})=(1-q)^{-1}`$. It follows that

```math
\sum_{n\ge0}D_k(n)q^n=C(q)\prod_{j\in\mathcal A}(1+q^j).
```

Set $`S(N)=\sum_{j\in\mathcal A,\,j\lt N}j`$. If $`E`$ is empty take $`U(k)=N`$. Otherwise take

```math
U(k)=\max\{N,\ 1+\max E+S(N)\}.
```

Give the pairs $`(i,\ell)`$ with $`i\in E`$ and $`1\le\ell\le-c_i`$ distinct numbers $`1,\ldots,W`$. At any positive coefficient $`c_m`$ use the local labels $`1,\ldots,c_m`$. At weight $`n\ge U(k)`$, a negative contribution consists of a pair $`(i,\ell)`$ and a finite subset $`T\subset\mathcal A`$ whose elements sum to $`n-i`$. Since $`n-i\gt S(N)`$, the largest element $`j`$ of $`T`$ satisfies $`j\ge N`$. Delete $`j`$, change the index from $`i`$ to $`m=i+j`$, and at index $`m`$ use the number assigned to $`(i,\ell)`$. This label exists because $`m\ge N`$. The total weight is preserved. The output label recovers $`(i,\ell)`$, the output index recovers $`j=m-i`$, and adjoining $`j`$ recovers $`T`$. This proves injectivity.

At index $`n`$ the empty subset with label $`W+1`$ gives a positive contribution outside the image, since $`n\ge N`$ and every image label is at most $`W`$. This also proves strict positivity when $`E`$ is empty. To obtain the exact negative set, expand the displayed product through degree $`U(k)-1`$. Only factors with $`j\lt U(k)`$ contribute in that range.

## An alternating band of offsets

There are absolute constants $`\eta\gt 0`$ and $`K`$ such that every even $`k\ge K`$ satisfies

```math
(-1)^sD_k(k+s)\gt 0
\qquad (1\le s\le\eta k^{4/5},\ s\in\mathbb Z).
```

Thus the difference is strictly negative at every odd offset in this interval and strictly positive at every even offset. The proof uses an exact recurrence along each diagonal of fixed offset.

### A bijection with a fixed number of cells outside the hook

Write $`A_h(d)=H_h(h+d)`$, where $`d`$ counts the cells outside the marked hook. Let $`p(m)`$ count all partitions of $`m`$, including $`p(0)=1`$. For $`d\ge0`$ and $`h\ge\max(1,d)`$,

```math
A_{h+2}(d)-A_h(d)=
\begin{cases}
p(m),&d=2m,\\ 0,&d=2m+1.
\end{cases}
```

Number rows from the top and columns from the left, starting at 1. Suppose the mark lies in column $`j`$ of a row of length $`L`$. Of the rows below it, let $`b`$ reach column $`j`$, with lengths $`s_1,\ldots,s_b`$. Let $`U`$ be the total length above the marked row and $`T`$ the total length of the lower rows shorter than $`j`$. Counting the hook and its complement gives

```math
\begin{aligned}
h&=L-j+1+b,\\ d&=U+(j-1)+\sum_{a=1}^{b}(s_a-1)+T.
\end{aligned}
```

If $`j\ge2`$ and there is a row above the mark, then $`U\ge L`$ and every leg row has length at least 3. Hence $`d\ge L+j-1+2b\gt h`$. Under the stated hypothesis, every mark with $`j\ge2`$ therefore lies in the first row.

Map each object counted by $`A_h(d)`$ into those counted by $`A_{h+2}(d)`$. If $`j=1`$, append two rows of length 1 at the bottom. If $`j\ge2`$, lengthen the first row by two cells. Keep the mark at its original coordinates. Both operations preserve odd row lengths and increase the size and the marked hook length by two. The column distinguishes the two images, and removing the added cells recovers the input on each image.

To describe the full target, write $`h'=h+2`$, so $`h'\ge3`$ and $`h'\ge d+2`$. If $`j\ge2`$, the mark is again in the first row. For $`b=0`$, we have $`L-2\ge j`$ by $`h'\ge3`$, and every lower row is shorter than $`j`$. For $`b\ge1`$, equality of the first two row lengths would give

```math
\begin{aligned}
d&\ge j-1+(L-1)+2(b-1),\\ d-h'&\ge 2j+b-5\ge0.
\end{aligned}
```

This contradicts $`h'\ge d+2`$. The first row is therefore at least two cells longer than the second, which reaches column $`j`$. In both cases one may shorten the first row by two while keeping a valid mark and partition.

For $`j=1`$, let $`e`$ and $`u`$ count the rows below the mark of length at least 3 and of length 1, respectively. If a row lies above the mark, then $`d\ge L+2e`$ and $`h'=L+e+u`$. Consequently $`u\ge h'-d+e\ge2`$. Exactly the targets with $`u\ge2`$ can be reversed by deleting two bottom rows of length 1. The remaining targets have their mark at $`(1,1)`$ and $`u\in\{0,1\}`$.

For these remaining objects, $`d`$ is the sum of the lower row lengths minus one per row. It is even, say $`d=2m`$. Replacing each lower row of length $`s_a\ge3`$ by $`(s_a-1)/2`$ gives a partition $`\mu`$ of $`m`$. Conversely, restore the rows $`2\mu_i+1`$ and write $`\ell`$ for their number. Choose the largest odd $`L\le h'-\ell`$ as the top row and append $`u=h'-\ell-L`$ ones. If $`\mu`$ is nonempty with largest part $`M`$, then $`M+\ell-1\le m`$. Thus $`2M+\ell-1\le2m\le h`$ and $`h'-\ell\ge2M+1`$. The chosen top row covers every restored row. For empty $`\mu`$ the same construction uses $`\ell=0`$. The mark at $`(1,1)`$ now has hook length $`h'`$ and exactly $`d`$ cells outside its hook. This inverse accounts for each of the $`p(m)`$ additional objects once and proves the recurrence.

### Bounding the initial value

Let $`Q(d)`$ count partitions of $`d`$ into odd parts, with $`Q(0)=1`$. We claim that an absolute constant $`C`$ gives

```math
A_h(d)\le C(d+1)Q(d)
\qquad(d\ge0,\ 1\le h\le d+3).
```

First fix $`j\ge2`$ and $`b`$. They determine $`L=h+j-1-b`$. Let $`w`$ be the smallest odd integer at least $`j`$. Record the upper rows and the short lower rows at full size, replace each leg row of length $`s_a`$ by $`s_a-2`$, and omit the marked row. The resulting odd parts sum to $`d-(j-1)-b`$ by the complement count above.

Each output part at least $`L`$ comes from an upper row. The shortened leg rows have odd lengths from $`w-2`$ to $`L-2`$, and the short lower rows have length at most $`w-2`$. The only overlap is at $`w-2`$. After identifying all leg parts longer than $`w-2`$, assign just enough copies of $`w-2`$ to bring the leg count to $`b`$. This recovers every row and the position of the mark, even when $`L=w`$. With $`t=j-1+b`$, at most $`t+1`$ pairs $`(j,b)`$ give the same $`t`$. The contribution of these columns is at most

```math
\sum_{t=0}^{d}(t+1)Q(d-t).
```

In column 1, fix the odd marked row length $`L\le h`$, so the leg count is $`h-L`$. For $`L=1`$, record the upper rows, since every lower row has length 1. For $`L\ge3`$, retain all upper rows, encode each lower row of length $`s_a\ge3`$ by the pair $`(s_a-2,1)`$, and discard the lower ones. The output is an odd-part partition of $`d`$. Parts at least $`L`$ are upper rows. Each part from 3 to $`L-2`$ restores one leg row of length at least 5. If there are $`v`$ such parts and $`m_1`$ ones in the output, then $`(m_1-v)/2`$ is the number of leg rows of length 3. Fill the remaining leg positions with ones. This gives at most $`Q(d)`$ choices per $`L`$ and at most $`hQ(d)`$ in column 1.

The classical partition estimates give the following bounds for $`m\ge1`$. Here $`\asymp`$ means that the ratio stays between two absolute positive constants. [Hardy and Ramanujan, formula (1.41) and Section 7.1](https://ramanujan.sirinudi.org/Volumes/published/ram36.html) · [Qu and Zang, formula (3.9)](https://arxiv.org/html/2501.13753v1#S3.E9)

```math
\begin{aligned}
Q(m)&\asymp m^{-3/4}e^{\pi\sqrt{m/3}},\\ p(m)&\asymp m^{-1}e^{\pi\sqrt{2m/3}}.
\end{aligned}
```

For $`d\ge1`$ and $`0\le t\le d/2`$, the first bound gives $`Q(d-t)/Q(d)\le C_1e^{-c_1t/\sqrt d}`$, since $`\sqrt d-\sqrt{d-t}\ge t/(2\sqrt d)`$. Summing the weighted geometric series costs $`(1-e^{-c_1/\sqrt d})^{-2}=O(d)`$. For $`t\gt d/2`$, monotonicity of $`Q`$ by adjoining a one gives a total of at most $`O(d^2Q(\lfloor d/2\rfloor))=O(Q(d))`$. Together with the column 1 bound and $`h\le d+3`$, this proves the claim. When $`d=0`$, only column 1 can contribute.

### From the recurrence to the sign

For an integer offset $`s\ge1`$, let $`k_0`$ be the smallest positive even integer at least $`s`$ and put $`B_k(s)=(-1)^sD_k(k+s)`$. Since $`D_k(k+s)=A_k(s)-A_{k+1}(s-1)`$, apply the recurrence to both terms. Exactly one complement size is even. For every even $`k\ge k_0`$, iteration gives

```math
B_k(s)=B_{k_0}(s)
       +\frac{k-k_0}{2}\,p(\lfloor s/2\rfloor).
```

The two initial pairs $`(h,d)=(k_0,s),(k_0+1,s-1)`$ satisfy $`1\le h\le d+3`$. The estimate just proved bounds $`|B_{k_0}(s)|`$ by $`C_2(s+1)Q(s)`$. The partition estimates also give

```math
\frac{Q(s)}{p(\lfloor s/2\rfloor)}=O((s+1)^{1/4}).
```

Indeed, $`s-2\lfloor s/2\rfloor`$ is 0 or 1, so the exponential factors have bounded ratio. The powers in front give $`s^{1/4}`$. It follows that $`k-k_0\gt C_3(s+1)^{5/4}`$ suffices for $`B_k(s)\gt 0`$, for an absolute $`C_3`$. Since $`k_0\le s+1`$, choosing $`\eta`$ sufficiently small yields the asserted band simultaneously for every $`1\le s\le\eta k^{4/5}`$ when $`k`$ is large.

For every sufficiently large even $`k`$, take the largest odd $`s\le\eta k^{4/5}`$. Then $`D_k(k+s)\lt 0`$ and $`s\gt \eta k^{4/5}-2`$. The last negative index $`\ell(k)`$ therefore satisfies

```math
\ell(k)-k=\Omega(k^{4/5})
\qquad(k\to\infty,\ k\ {\rm even}).
```
