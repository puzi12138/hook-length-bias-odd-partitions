# Estimates for adjacent normalized hook differences

**English** · [简体中文](increments-lemmas.zh-CN.md) · [The increment theorems](increments.md)

## Estimates on the coefficient circle

Let $`P(q)=\prod_{j\ge1}(1-q^j)^{-1}`$ and $`O(q)=P(q)/P(q^2)=\prod_{j\ge1}(1+q^j)`$. For even $`k=2r\ge2`$ the relation $`O(q)R(q)=\sum_{n\ge0}(H_k(n)-H_{k+1}(n))q^n`$ defines $`R`$. Throughout this section $`t\downarrow0`$, $`\rho=e^{-t}`$, $`L=\log(1/t)`$ and $`K=kt\le CL`$, with $`C\gt 0`$ fixed. Put $`d=t/L^4`$ and $`\delta=t^{3/2}L^2`$. On the coefficient circle write $`q=\rho e^{\mathrm i\theta}`$. In a disk about $`t`$ write $`u=e^{-z}`$. The subscript $`i`$ below is an integer.

### A cancellation in the marked-hook sum

Write $`x=q^2`$, $`(a;x)_i=\prod_{j=0}^{i-1}(1-ax^j)`$, and use the Gaussian binomial $`\binom{A}{i}_{\!x}=(x;x)_A/((x;x)_i(x;x)_{A-i})`$. Define

```math
B_A=\frac{q^A}{1-q^{2A}},\qquad
w_i=\frac{1-q}{1-q^{2i+2}},\qquad
G(A,i)=q^{A+i}\binom{A-1}{i}_{\!x}(q;x)_i \quad(0\le i\lt A).
```

With $`G_i=G(k-i,i)`$ and $`\widetilde G_i=G(k-1-i,i)`$, the marked-hook formula gives the following starting identity. [Derivation from marked cells](growth.md#a-finite-sum-for-the-normalized-hook-length-difference)

```math
R=B_r-B_k-B_{k+1}
 +\sum_{i=0}^{r-1}\bigl[G_i-\widetilde G_i+
 w_i\{G_i+\widetilde G_i-G(r,i)\}\bigr].
```

For every $`A\ge1`$, $`B_A-\sum_{i=0}^{A-1}w_iG(A,i)=q^{2A}/(1-q^{2A})`$. Indeed, $`\binom{A-1}{i}_{\!x}/(1-x^{i+1})=\binom{A}{i+1}_{\!x}/(1-x^A)`$. Substituting $`j=i+1`$ writes the left side as $`B_A\sum_{j=0}^{A}\binom{A}{j}_{\!x}q^j(q^{-1};x)_j`$. The identity $`\sum_{j=0}^{A}\binom{A}{j}_{\!x}a^{A-j}(a;x)_j=1`$ follows by induction on $`A`$. In the Gaussian recurrence $`\binom{A+1}{j}_{\!x}=x^j\binom{A}{j}_{\!x}+\binom{A}{j-1}_{\!x}`$, the two contributions to the former $`j`$th summand have factors $`ax^j`$ and $`1-ax^j`$. Take $`a=q^{-1}`$. Applying the resulting cancellation at $`A=r`$ and combining with $`-B_k`$ gives

```math
R(q)=\frac{q^{2k}}{1-q^{2k}}-B_{k+1}
 +\sum_{i=0}^{r-1}\bigl[(1+w_i)G_i+(w_i-1)\widetilde G_i\bigr].
 \qquad\text{(A1)}
```

### Suppression away from the two real points

Let $`\phi=\mathrm{dist}(\theta,\pi\mathbb Z)`$, $`|\theta|\le\pi`$. For each fixed $`M\gt 0`$ we have

```math
\frac{|O(q)R(q)|}{O(\rho)}\ll_{C,M}t^M
\quad\begin{cases}
 \phi\ge\delta, &K\le CL,\\[2pt]
 \pi/2\le|\theta|\le\pi, &K\le L/64.
\end{cases}
\qquad\text{(A2)}
```

For $`v=A-i-1\ge0`$, cancellation of the first $`i`$ odd-part factors gives

```math
O(q)G(A,i)=q^{A+i}\binom{i+v}{i}_{\!q^2}
       \prod_{j\ge i}(1-q^{2j+1})^{-1},
```

```math
G(A,i)=q^{A+i}E_i(q)\prod_{j=v+1}^{v+i}(1-q^{2j}),
 \quad E_i(q)=\frac{(q;q^2)_i}{(q^2;q^2)_i}.
```

The first product representation has nonnegative coefficients. The second gives $`0\le G(A,i;\rho)\le1`$, as all its ratios and factors are at most one at $`\rho`$. For $`N\asymp1/t`$ consecutive indices and every real $`\beta`$ we use

```math
\sum_{j=1}^{N}\bigl(1-\cos(\beta+2j\theta)\bigr)
 \ge N-\left|\frac{\sin(N\phi)}{\sin\phi}\right|
 \gg N\min(1,N^2\phi^2).
```

The quotient is interpreted by continuity. For small $`N\phi`$ use the quadratic expansion of the sine ratio. On compact intervals of positive $`N\phi`$ use $`|\sin y|\lt y`$ and $`\phi/\sin\phi\to1`$. For large $`N\phi`$ use $`\sin\phi\ge2\phi/\pi`$.

If $`i\le1/t`$, retain the consecutive odd parts $`a\in[2i+2/t,2i+4/t]`$ in the infinite tail. Here $`\rho^a`$ stays in a compact subinterval of $`(0,1)`$. Squaring $`(1-\rho^a)/|1-q^a|`$ shows that the modulus of each factor divided by its radial value is at most $`\exp[-c(1-\cos(a\theta))]`$. All other factors are bounded by their radial values. The sine bound gives a factor $`\exp[-c\min(1/t,\phi^2/t^3)]`$. If $`i\gt 1/t`$ and $`v\le1/t`$, start at $`j=v+1`$ and take the first $`\lfloor1/(2t)\rfloor`$ radial factors $`1-\rho^{2j}`$. For small $`t`$ each is at most $`1-e^{-4}`$. This gives $`O(e^{-c/t})`$ on the whole circle by coefficient nonnegativity.

Suppose $`i,v\gt 1/t`$. Take independent Bernoulli variables indexed by $`0\le j\lt i+v`$ with odds $`y x_0^j`$, where $`x_0=\rho^2`$ and $`y=x_0^{1-i}(1-x_0^i)/(1-x_0^{v+1})`$. Write $`N_0`$ for the number of successes and $`S`$ for the sum of their indices. Conditional on $`N_0=i`$, the characteristic function of $`S`$ at $`2\theta`$ has modulus $`|\binom{i+v}{i}_{\!q^2}|/\binom{i+v}{i}_{\!x_0}`$. This follows by summing over $`i`$-subsets, whose weight enumerator is $`x^{i(i-1)/2}\binom{i+v}{i}_{\!x}`$. The ratio $`\Pr(N_0=l)/\Pr(N_0=l-1)`$ equals $`yx_0^{l-1}(1-x_0^{i+v-l+1})/(1-x_0^l)`$. It decreases with $`l`$ and equals one at $`l=i`$. Thus $`\Pr(N_0=i)\ge1/(i+v+1)`$.

On $`|j-i|\le1/(4t)`$ the success probabilities $`p_j`$ lie in $`[c,1-c]`$. Fourier inversion for $`N_0=i`$ adds a common phase $`\beta`$. For these indices $`|1-p_j+p_je^{\mathrm i(\beta+2j\theta)}|\le\exp[-c'(1-\cos(\beta+2j\theta))]`$. The sine bound and the conditioning probability bound the Gaussian ratio by $`(i+v+1)\exp[-c\min(1/t,\phi^2/t^3)]`$.

For the separate rational terms in (A1), use the distinct-part product. The inequality $`|1+ae^{\mathrm i\gamma}|/(1+a)\le e^{-a(1-\cos\gamma)/4}`$ for $`0\le a\le1`$ and a geometric sum give

```math
\frac{|O(q)|}{O(\rho)}
 \le\exp[-c\min(1/t,\theta^2/t^3)],\qquad
 \sum_{j\ge1}\rho^j(1-\cos j\theta)=
 \frac{\rho(1+\rho)(1-\cos\theta)}
 {(1-\rho)((1-\rho)^2+2\rho(1-\cos\theta))}.
```

The rational terms and $`w_i`$ are $`O(1/t)`$ on the circle. Since $`k=O_C(L/t)`$, on $`\phi\ge\delta`$ the total polynomial loss is absorbed by $`e^{-cL^4}`$. To finish the second line of (A2), only $`\pi-|\theta|\lt \delta`$ remains. For $`i\le1/t`$, every retained odd part has $`a\delta=o(1)`$, hence $`1-\cos(a\theta)\ge1`$. For $`i\gt 1/t`$ we have $`A\le k`$, so in the range $`K\le L/64`$ the radial product gives $`G(A,i;\rho)\le\exp(-i e^{-2K})\le\exp(-t^{-31/32})`$. This proves both estimates.

### The positive real point

Write $`s=2m+1`$. Since $`k`$ is even, the odd projection of $`q^{-k}O(q)R(q)`$ divided by $`qP(q^2)`$ has multiplier $`A_+(z)-A_-(z)`$, where

```math
A_\pm(z)=\frac{e^{(k+1)z}O(\pm u)R(\pm u)}{2P(u^2)},
```

```math
A_+(z)=c_0 z^{-1/2}e^{(k+9/8)z}R(u)(1+O(e^{-c/t})),
 \quad c_0=\sqrt{\pi/8}. \qquad\text{(A3)}
```

The second relation holds on $`|z-t|\le t/4`$ with the square root positive at $`t`$. Indeed, eta inversion gives $`P(e^{-z})=(z/(2\pi))^{1/2}\exp(\pi^2/(6z)-z/24)P(e^{-4\pi^2/z})`$. Apply it at $`z`$ and $`2z`$, using $`O(u)/P(u^2)=P(u)/P(u^2)^2`$. Both transformed products differ from one by $`O(e^{-c/t})`$. [Dedekind eta transformation, DLMF 23.18.5](https://dlmf.nist.gov/23.18#E5)

The base kernel also decays on the half-circle. In the logarithm of $`P(\rho^2)/|P(\rho^2e^{2\mathrm i\theta})|`$ retain the terms of first order from each geometric factor. The resulting lower bound is $`\sum_{j\ge1}\rho^{2j}(1-\cos(2j\theta))`$, so the geometric-sum estimate above applies with $`2t,2\theta`$ for $`|\theta|\le\pi/2`$. At $`t=\sqrt{\lambda/s}`$, $`\lambda=\pi^2/12`$, eta inversion and $`\theta=t^{3/2}y`$ give $`p(m)\asymp e^{st}P(\rho^2)t^{3/2}`$. Indeed the linear phase from $`\lambda/(t-\mathrm i\theta)`$ cancels $`-s\theta`$, leaving the Gaussian $`e^{-\lambda y^2}`$ in the scaled integral, with an integrable Gaussian bound for $`|\theta|\le t`$ and an exponentially small remainder. In particular $`e^{(s+k)t}O(\rho)/p(m)\ll_C t^{-C-2}`$, so (A2) retains arbitrary-power accuracy after coefficient normalization.

**The pole for small $`K`$.** Set $`\alpha=1/(2k(k+1))`$ and $`c_k=1/2+(k+9/8)\alpha`$. For a sufficiently small absolute $`\eta\gt 0`$ and $`K\le\eta`$,

```math
\begin{aligned}
 R(e^{-z})&=\alpha/z+1/2+O(K) &&(|z-t|\le t/4),\\
 -A_+'(t)&=c_0t^{-3/2}\bigl(3\alpha/(2t)+c_k/2+O(K)\bigr),\\
 \sup_{|z-t|\le\delta}|A_+''(z)|
 &\ll t^{-5/2}(1+\alpha/t).
\end{aligned}\qquad\text{(A4)}
```

Use the original finite sum before (A1). Gaussian binomial positivity and $`|1-e^{-jz}|\le j|z|`$ give $`|G(A,i)|\le\binom{A-1}{i}|z|^i\prod_{j=1}^i(2j-1)\le(2k|z|)^i`$. Also $`|w_i|\ll1/(i+1)`$. Thus the terms with $`i\ge1`$ contribute $`O(K)`$. Since $`w_0=1/(1+u)`$ and $`G(A,0)=u^A`$, the term at $`i=0`$ contributes $`1/2+O(K)`$. The expansion $`B_A=1/(2Az)+O(A|z|)`$ shows that the three terms $`B_r-B_k-B_{k+1}`$ contribute $`\alpha/z+O(K)`$. Multiplying by $`e^{(k+9/8)z}`$ gives $`\alpha/z+c_k+O(K)`$ since $`\alpha k^2t=O(t)`$. Cauchy's estimates on the disk of radius $`t/4`$ give the derivatives in (A4), and choosing $`\eta`$ small yields $`-A_+'(t)\gg t^{-3/2}(1+\alpha/t)`$.

For the next two ranges take $`|z-t|\le d`$. Uniformly in $`i`$ we have $`|E_i(u)|\ll(1+\min(i,1/t))^{-1/2}`$. At $`\rho`$, for $`j\le1/t`$ compare the $`j`$th ratio with $`(2j-1)/(2j)`$. The logarithmic derivative of $`(1-e^{-y})/y`$ is bounded on $`0\le y\le2`$, so the ratio of the two quantities is $`1+O(t)`$. Multiply the ratios and use $`a_i=4^{-i}\binom{2i}{i}\ll(i+1)^{-1/2}`$. The later real ratios are at most one. To pass to the disk, put $`f_z(b)=b/(e^{bz}-1)`$. Then $`\partial_z\log E_i(u)`$ is the sum of $`f_z(2j-1)-f_z(2j)`$. Its absolute value is bounded by $`\int_0^\infty|\partial_b f_z(b)|\,db=O(1/t)`$. The derivative of $`y/(e^y-1)`$ is bounded at zero and decays exponentially, up to a linear factor, uniformly along these rays. Integrating from $`t`$ to $`z`$ proves the disk bound. Also, for $`1\le j\le k`$, $`|1-u^{2j}|\le\exp(-c|u|^{2j})`$ since $`2j|\Im z|=O_C(L^{-3})`$.

**The range $`\eta\le K\le L/64`$.** Put $`g(v)=e^v/(1+e^v)`$. Uniformly in this range,

```math
\begin{aligned}
 e^{kz}R(u)&=g(kz)+O_\eta(t^{5/8-1/64}) &&(|z-t|\le d),\\
 -A_+'(t)&=c_0t^{-3/2}\{g(K)/2-Kg'(K)+o(1)\},\\
 \sup_{|z-t|\le\delta}|A_+''(z)|&\ll_\eta t^{-5/2}L^8 .
\end{aligned}\qquad\text{(A5)}
```

Set $`I=\lfloor t^{-1/8}\rfloor`$. For every $`G(A,i)`$ in the original finite sum, its last product has modulus at most $`\exp(-ci e^{-2K})`$. This follows from $`j\le k`$ and $`k|\Re z-t|=o(1)`$. As $`I e^{-2K}\gg t^{-3/32}`$, even allowing $`O(k/t)`$ for the term count and weights, the sum over $`i\gt I`$ is smaller than every fixed positive power of $`t`$. Since $`K\ge\eta`$, for small $`t`$ we have $`I\le r-1`$. For $`i\le I`$ model $`G_i,\widetilde G_i`$ with $`v_0=e^{-kz}`$ and $`G(r,i)`$ with $`v_0=e^{-rz}`$. The product formula gives

```math
G(A,i)=v_0 a_i(1-v_0^2)^i+O((i+1)^2t),\qquad
w_i=\frac{1+O((i+1)t)}{2(i+1)}.
```

Indeed, $`u^{A+i}=v_0+O((i+1)t)`$, and expansion of $`1-e^{-y}`$ at zero gives $`E_i(u)=a_i(1+O((i+1)^2t))`$. Every last-product factor differs from $`1-v_0^2`$ by $`O((i+1)t)`$, with both moduli at most one. Telescoping over the factors proves the replacement. The total error is $`O(t(I+1)^3)=O(t^{5/8})`$. The model extends to infinity with negligible tail since $`|1-v_0^2|\le\exp(-c e^{-2K})`$. Integrating $`\sum a_j y^j=(1-y)^{-1/2}`$ gives $`\sum_{j\ge0} v_0a_j(1-v_0^2)^j/(2(j+1))=v_0/(1+v_0)`$, with the square root continuous from positive $`v_0`$.

The unweighted models cancel. Write $`f(v)=1/(1+e^v)`$ and $`b(v)=1/(2\sinh v)`$. The weighted models sum to $`2f(kz)-f(rz)`$. Since $`B_{k+1}=b(kz)+O_\eta(t)`$ and $`b(v)-f(v)=1/(e^{2v}-1)`$, adding $`b(rz)-2b(kz)`$ gives exactly $`f(kz)`$. Multiplication by $`e^{kz}`$ costs at most $`O(t^{-1/64})`$. This proves the first line of (A5). Cauchy estimates on the disk of radius $`d`$ give its derivative consequences using (A3). In particular $`Kg'(K)/g(K)=K/(1+e^K)\lt 1/3`$, since $`1+e^K-3K`$ has minimum $`4-3\log3\gt 0`$.

**The range $`L/64\le K\le CL`$.** Here the positive-point approximation and its derivatives are

```math
\begin{aligned}
 e^{kz}R(u)&=1+O_C(t^{1/1024}) &&(|z-t|\le d),\\
 -A_+'(t)&=(c_0/2+o(1))t^{-3/2},\\
 \sup_{|z-t|\le\delta}|A_+''(z)|&\ll_C t^{-5/2}L^8 .
\end{aligned}\qquad\text{(A6)}
```

For $`0\le i\lt r`$ let $`b_i=k-2i-1\ge1`$, and put

```math
U_i=\prod_{j=b_i+1}^{b_i+i}(1-u^{2j}),\qquad
 U_i^*=\prod_{j=b_i}^{b_i+i-1}(1-u^{2j}).
```

At $`q=u`$ we have $`G_i=u^k E_i(u)U_i`$ and $`\widetilde G_i=u^{k-1}E_i(u)U_i^*`$. For $`i\ge1`$,

```math
U_i-U_i^*=u^{2b_i}(1-u^{2i})
       \prod_{j=b_i+1}^{b_i+i-1}(1-u^{2j}).
```

This difference is $`O(t)`$ uniformly. Put $`v=|u|^{2b_i}`$. For $`i\le1/t`$ the shared product is $`O(e^{-civ})`$ and $`|1-u^{2i}|\ll it`$. For $`i\gt 1/t`$ its first $`\lfloor1/(2t)\rfloor`$ factors give $`O(e^{-cv/t})`$. At $`i=0`$ the difference is zero. Since $`u^{-1}=1+O(t)`$, after taking $`u^k`$ out of (A1) the unweighted differences together contribute $`O(t\sum_i|E_i(u)|)=O(\sqrt t(1+K))`$.

For the weighted sums take $`N=\lfloor t^{-1/256}\rfloor`$. We have $`|w_i|\ll t+1/(i+1)`$. Using the bound for $`E_i(u)`$ separately below and above $`1/t`$ bounds the combined tail $`i\gt N`$ by $`O(N^{-1/2}+\sqrt t(1+K))`$. For $`i\le N`$ every power in $`U_i,U_i^*`$ has modulus $`O(t^{1/32})`$, since its exponent is at least $`2(k-2N-1)`$ and $`e^{-2K}\le t^{1/32}`$. Thus both products are $`1+O(Nt^{1/32})`$. As in (A5), $`E_i(u)=a_i(1+O((i+1)^2t))`$ and $`w_i=(1+O((i+1)t))/(2(i+1))`$. Each weighted model sums to $`\sum_{i\ge0}a_i/(2(i+1))=1`$ with a tail $`O(N^{-1/2})`$. The separate rational terms after division by $`u^k`$ are $`u^k/(1-u^{2k})-u/(1-u^{2k+2})=-1+O(t+e^{-K})`$. Adding these errors proves the first line of (A6). Cauchy estimates on $`|z-t|\le d`$ and (A3) give the other two lines.

### The negative real point and its lattice sum

Assume $`L/64\le K\le CL`$ and $`|z-t|\le d`$. Write $`(a;x)_\infty=\prod_{j\ge0}(1-ax^j)`$ and set

```math
V_i(z)=\frac{(u^{2i+2};u^2)_\infty}{(-u^{2i+1};u^2)_\infty},
 \qquad w_i^-=\frac{1+u}{1-u^{2i+2}}.
```

At $`q=-u`$ the product factors satisfy $`O(-u)E_i(-u)=P(u^2)V_i(z)`$. Since $`k`$ is even, evaluating (A1) gives

```math
A_-(z)=T(z)+\frac{e^z}{2}\sum_{i=0}^{r-1}
   V_i(z)\bigl[(1+w_i^-)U_i+e^z(1-w_i^-)U_i^*\bigr].
 \qquad\text{(A7)}
```

Here $`T`$ is the contribution of the two separate rational terms, and $`T(z)=O_C(e^{-c/t})`$. To see this, write $`O(-u)/O(u)=\prod_{a\ {\rm odd}}(1-u^a)/(1+u^a)`$. Choose a constant $`D\gt 2C+10`$. For $`a\le DL/t`$ the phases of $`u^a`$ are $`O_D(L^{-3})`$, so all these ratios have modulus at most one. For odd $`a\in[1/t,2/t]`$ each has modulus bounded away from one. Beyond $`DL/t`$ the total absolute change of the product logarithm is $`O(\sum_{a\gt DL/t}|u|^a)=o(1)`$. This gives exponential decay. All other factors in $`T`$ grow at most polynomially in $`1/t`$ by (A3)'s eta quotient and $`K\le CL`$.

Define for $`0\le i\lt r`$

```math
X_i(z)=\frac{e^{-2iz}}{z},\qquad
 Z_i(z)=\frac{e^{-2(k-2i)z}}{2z},\qquad
 F_i(z)=X_i(z)+Z_i(z),\qquad h_i(z)=e^{-F_i(z)}.
```

Hold $`\mathcal I=\{0\le i\lt r:F_i(t)\le L^2\}`$ fixed while $`z`$ varies in the disk. Then

```math
A_-(z)=\sum_{i\in\mathcal I} h_i(z)+O_C(L^5)
 \qquad (|z-t|\le d). \qquad\text{(A8)}
```

First, all indices satisfy $`|V_iU_i|+|V_iU_i^*|\ll_C e^{-c F_i(t)}`$. For $`V_i`$, the first $`\lfloor1/(2t)\rfloor`$ even numerator factors contribute at most $`e^{-cX_i(t)}`$. Their powers have moduli $`\gg e^{-2it}`$. Up to exponent $`DL/t`$ the other numerator factors have modulus at most one and the denominator factors have modulus at least one. The remaining infinite tail has bounded modulus by the same geometric estimate used for $`T`$. If $`i\ge1/t`$, the first $`\lfloor1/(2t)\rfloor`$ factors of either finite product contribute at most $`e^{-c Z_i(t)}`$. If $`i\lt 1/t`$, then $`X_i(t)\ge e^{-2}/t`$ and $`Z_i(t)\le1/(2t)`$, so the bound from $`V_i`$ suffices. Since $`|w_i^-|\ll1/t`$, the omitted indices contribute $`O_C(Lt^{-2}e^{-cL^2})`$ in total.

For $`i\in\mathcal I`$, both $`|u|^{2i}`$ and $`|u|^{2b_i}`$ are $`O_C(tL^2)`$ on the disk. Expanding the product logarithms to first order, the geometric sums for $`-\log V_i`$ and $`-\log U_i`$ are respectively

```math
\frac{u^{2i+2}+u^{2i+1}}{1-u^2},\qquad
\frac{u^{2(b_i+1)}(1-u^{2i})}{1-u^2}.
```

The first differs from $`X_i(z)`$ by $`O(tL^2)`$. In the second, replacing $`1/(1-u^2)`$ by $`1/(2z)`$ costs $`O(tL^2)`$ and dropping the upper endpoint costs $`O(tL^4)`$, giving $`Z_i(z)`$. For $`U_i^*`$ the first-order sum has the extra factor $`u^{-2}=1+O(t)`$, within the same error. The sum of all squared moduli in each logarithmic remainder is $`O((tL^2)^2/t)=O(tL^4)`$. Thus each of $`V_iU_i,V_iU_i^*`$ equals $`h_i(z)(1+O_C(tL^4))`$. We have $`w_i^-=2+O(tL^2)`$, $`e^z=1+O(t)`$ and $`|h_i(z)|\le1`$, since the arguments of $`X_i(z),Z_i(z)`$ are $`O_C(L^{-3})`$. Each retained summand in (A7), including its prefactor, has main coefficient $`(3-1)/2=1`$ and absolute error $`O_C(tL^4)`$. There are at most $`k/2=O_C(L/t)`$ such summands. This proves (A8).

Finally put $`B=\sum_{i\in\mathcal I}h_i'(t)`$, with $`B=0`$ for an empty set. We have

```math
\begin{aligned}
 h_i'(t)&=h_i(t)\big[(2i+1/t)X_i(t)+(2(k-2i)+1/t)Z_i(t)\big]\gt 0,\\
 A_-'(t)&=B+O_C(L^9/t),\\
 \sup_{|z-t|\le\delta}|A_-''(z)|
 &\ll_C (L^4/t) B+L^{13}/t^2 .
\end{aligned}\qquad\text{(A9)}
```

To verify the second-derivative bound, call the positive bracket in (A9) $`b`$. Throughout the disk the moduli of $`X_i,Z_i`$ remain comparable to their real values and each exponential rate is $`O_C(L/t)`$. Direct differentiation therefore gives $`|F_i'(z)|\ll b`$ and $`|F_i''(z)|\ll_C(L/t)b`$. For retained indices, $`b\ll_C L^3/t`$ and hence $`|F_i(z)-F_i(t)|\ll bd=O_C(1/L)`$. Consequently $`|h_i''(z)|\ll_C h_i(t)(b^2+(L/t)b)\ll_C(L^3/t)h_i'(t)`$. The error in (A8) is analytic because its index set is fixed. Cauchy estimates bound its first derivative at $`t`$ by $`O_C(L^5/d)`$, and its second derivative on the smaller disk $`|z-t|\le\delta\lt d/2`$ by $`O_C(L^5/d^2)`$. These bounds give (A9). In particular, (A6) and (A9) imply $`-(A_+-A_-)'(t)\gg_C t^{-3/2}+B`$, uniformly even when the values of the two multipliers are close.

## The stable range

Write $`p_m=p(m)`$ for the ordinary partition number, with $`p_0=1`$ and $`p_j=0`$ for $`j\lt0`$. Put $`k=2r`$, $`V_r(m)=D_{2r}(2r+2m+1)/p_m`$ and $`\Delta V_r(m)=V_r(m+1)-V_r(m)`$. We prove, for all integers $`m\ge0`$ and $`r\ge m+2`$, that $`\Delta V_r(m)\gt0`$. We also prove the following estimate as $`m\to\infty`$, uniformly for $`r\ge C\sqrt{m+2}\log(m+2)`$ with a sufficiently large absolute constant $`C`$.

```math
\Delta V_r(m)\sim\frac{3}{8a}\frac{\log m}{\sqrt m},
\qquad a=\frac{\pi}{\sqrt6}. \qquad (\mathrm{S1})
```

### The convolution from marked cells

Let $`h`$ be the marked hook length and $`d=n-h`$ the number of cells outside it. At $`n=2r+2m+1`$ the pairs $`(h,d)`$ are $`(2r,2m+1)`$ and $`(2r+1,2m)`$. Write $`P(x)=\sum_{m\ge0}p_mx^m`$, $`O(z)=\sum_{d\ge0}Q(d)z^d`$ for the generating functions of ordinary and odd-part partitions, and $`x=z^2`$. We use $`(u;x)_j=\prod_{v=0}^{j-1}(1-ux^v)`$. We separate the counts by the position of the mark. [Marked-cell decomposition](growth.md)

**The top left cell.** Delete the top row, subtract one from every lower row and halve the remaining lengths. The complement always has even size. At $`d=2m`$ this gives an ordinary partition $`\mu\vdash m`$. If $`M,\ell`$ are the largest part and length of $`\mu`$, both zero for the empty partition, the odd top-row length ranges from $`2M+1`$ to $`h-\ell`$. For $`h=2r+1`$ the count is therefore $`\sum_{\mu\vdash m}(r+1-M-\lceil\ell/2\rceil)_+`$. First use the summand without the positive part. Write $`\ell_m=\sum_{\mu\vdash m}\ell`$ and let $`o_m`$ count the ordinary partitions of weight $`m`$ and odd length. By conjugation $`\sum_{\mu\vdash m}M=\ell_m`$, so the corner contributes $`-(r+1)p_m+(3\ell_m+o_m)/2`$ to the relaxed difference.

**The rest of the first column.** Let $`u\ge1`$ be the number of upper rows and $`2v+1`$ the marked row length. Write the upper row lengths as $`2U_j+1`$, where $`U_j\ge v`$. The lower rows longer than one have lengths $`2w_j+1`$ with $`1\le w_j\le v`$. Their number $`e`$ must satisfy $`2v+1+e\le h`$. The hook length fixes the number of lower ones. Dropping the inequality gives the complement series

```math
\sum_{u\ge1,\,v\ge0}\frac{z^u x^{uv}}{(x;x)_u(x;x)_v}
=P(x)\sum_{u\ge1}\frac{z^u}{1-x^u}.
```

Here summing in $`v`$ gives $`(x^u;x)_\infty^{-1}`$. If $`C_m`$ denotes the coefficient of degree $`2m+1`$ minus that of degree $`2m`$, separating odd and even $`u`$ gives

```math
\frac{\sum_{m\ge0}C_mx^m}{P(x)}
=\sum_{v\ge0}\frac{x^v-x^{2v+1}}{1-x^{2v+1}}.
```

**Columns beyond the first.** First place the mark in the top row, drop the upper bound on lower row lengths, and allow the marked row length $`L=h+j-1-b`$ even when $`L\lt j`$. Here $`j`$ is the column, $`b`$ the leg length, and $`L`$ must be odd. Columns $`2i,2i+1`$ have the same short rows, with series $`T_i=(z;x)_i^{-1}`$. Each leg row contributes an even weight at least $`2i`$ outside the hook. The number of leg rows has parity $`b\equiv h+j\pmod2`$. In the difference at a common size the two odd-leg-count terms cancel. The even-leg-count terms differ by the factor $`1-z^2`$. With $`J_s`$ denoting the resulting difference at offset $`s`$, we obtain

```math
\begin{aligned}
2\sum_{s\ge0}J_s z^s
&=\sum_{i\ge1}z^{2i-1}(1-z^2)T_i
 \left(\frac1{(x^i;x)_\infty}+\frac1{(-x^i;x)_\infty}\right)\\
&=(1+z)(O(z)-P(x))+(1-z)(O(z)-S(x)),
\qquad S(x)=\frac1{(-x;x)_\infty}.
\end{aligned}
```

For the second line telescope $`f_i^\pm=(\pm x;x)_i/(z;x)_i`$ using $`f_i^\pm-f_{i-1}^\pm=z^{2i-1}(1\mp z)(\pm x;x)_{i-1}T_i`$. Since $`[x^m]S(x)=p_m-2o_m`$, the odd coefficient is $`J_{2m+1}=Q(2m+1)-o_m`$.

Adding the three contributions gives $`p_m(F_m-r)`$ for the relaxed difference, where

```math
p_m F_m=-p_m+\frac32\ell_m-\frac12o_m+C_m+Q(2m+1)
=\sum_{u=0}^m b_u p_{m-u}. \qquad (\mathrm{S2})
```

To specify the weights, let $`\tau(u),\tau_o(u)`$ count positive divisors and odd positive divisors, respectively. Set $`T_j=j(j+1)/2`$. We have $`b_0=1`$ and, for $`u\ge1`$,

```math
b_u=\tfrac32\tau(u)-\tau_o(u)+\tau(2u+1)
+\sum_{j\ge0:\,T_j=2u+1}1
+\tfrac12\sum_{j\ge1:\,j^2=u}(-1)^j. \qquad (\mathrm{S3})
```

Indeed, after division by $`P(x)`$ the total number of parts contributes $`\tau(u)`$. In the positive terms of the series for $`C_m`$ the equality $`u=v+(2v+1)w`$ is equivalent to $`2u+1=(2v+1)(2w+1)`$. The negative terms count odd divisors of $`u`$. The Jacobi and Gauss identities $`S(x)/P(x)=\sum_{j\in\mathbb Z}(-1)^j x^{j^2}`$ and $`O(z)/P(z^2)=\sum_{j\ge0}z^{T_j}`$ give the square and triangular terms. In particular $`b_u\ge2`$ for $`u\ge1`$ and $`b_u\le7\sqrt u`$ for $`u\ge26`$, by $`\tau(v)\le2\sqrt v`$.

### Restoring the conditions on row lengths

For all $`r\ge1,m\ge0`$ the preceding model satisfies

```math
\left|D_{2r}(2r+2m+1)-p_m(F_m-r)\right|
\ll (m+1)^4p_{m-r}. \qquad (\mathrm{S4})
```

A corner summand needs truncation only if $`M+\lceil\ell/2\rceil\gt r+1`$. Delete the first row and column of $`\mu`$. This removes $`M+\ell-1\ge r`$ cells. Recording $`M,\ell`$ recovers the diagram, and the error per diagram is $`O(m+1)`$.

In the rest of the first column a violation gives $`2v+e\ge h`$, hence $`v\ge1`$. Remove one largest upper half-length $`U`$ and subtract one from each of the $`e`$ lower half-lengths. The residual ordinary partition has weight $`(d-u)/2-U-e\le m-r`$, because $`U\ge v`$ and $`v+e\ge h/2`$. For given $`u,v,e,U`$, the remaining upper parts are at least $`v`$, while the lower ones are smaller. Missing zeros are fixed by the recorded lengths. There are $`O((m+1)^4)`$ choices of data.

For $`j\ge2`$ there are two corrections, a genuine mark with an upper row and a relaxed top row violating a length condition. In each case shorten every leg row by two and retain the upper and short rows. This encodes an odd-part partition of weight $`d-j+1-b`$. In the genuine case its parts at least $`L`$ are precisely the upper rows. Of the remaining parts the largest $`b`$ recover the legs, since a shortened leg is at least as large as every short row. Equal parts at the cut cause no ambiguity. In the relaxed case use the largest $`b`$ of all parts. In either case a largest encoded part $`y`$ is at least $`L`$. This follows from an upper row in the genuine case and from an overlong leg row in the relaxed case. Indeed, when $`L\lt j`$ there must be a leg, and its odd length is at least $`L+2`$. Deleting $`y=L+2v`$ leaves weight

```math
w=d-h-2(j-1+v)\le 2(m-r)+1.
```

For each fixed $`j,b,y`$, deletion is injective within each of the two classes. Moreover, $`Q(w)\le(w+1)p_{\lfloor w/2\rfloor}`$ for $`w\ge0`$ by recording the number of odd parts, subtracting one from each, and halving. There are $`O((m+1)^3)`$ triples. These estimates give (S4), including exact equality with the relaxed model for $`m\lt r`$.

### Strict increase at every stable index

Set $`\alpha_j=p_{j+1}/p_j`$. Subtract the two convolutions in (S2) to get

```math
p_{m+1}(F_{m+1}-F_m)
=b_{m+1}+\sum_{j=0}^{m-1}b_{m-j}p_j(\alpha_j-\alpha_m). \qquad (\mathrm{S5})
```

The partition numbers are log-concave at indices $`n\ge26`$. Direct computation gives $`\alpha_{26}=215/174\lt1958/1575=\min_{1\le j\le25}\alpha_j`$. Thus for $`m\ge26`$ every summand with $`j\ge1`$ is nonnegative and $`\alpha_m\lt5/4`$. The possible loss at $`j=0`$ is $`b_m(\alpha_m-1)\lt35`$. For $`26\le m\lt100`$ use $`b_m\le7\sqrt m`$. For $`m\ge100`$, log-concavity gives $`(m-26)\log\alpha_m\le\log p_{m+1}\le 2a\sqrt{m+1}`$, so $`\log\alpha_m\lt4/\sqrt m`$ and $`\alpha_m-1\le\alpha_m\log\alpha_m\lt5/\sqrt m`$. The partition bound follows by minimizing $`ny+\pi^2/(6y)`$ in $`p_n\le e^{ny}P(e^{-y})\le\exp(ny+\pi^2/(6y))`$. The last inequality bounds the sum of the decreasing function $`-\log(1-e^{-x})`$ by its integral. [DeSalvo and Pak, Theorem 1.1](https://arxiv.org/pdf/1310.7982)

The positive contribution of $`1\le j\le12`$ is at least $`2(p_{13}-p_1-(\alpha_m-1)\sum_{j=1}^{12}p_j)\ge 2(100-271/4)=129/2`$. This exceeds the loss. For $`0\le m\le25`$, set $`A_m=p_mF_m`$ in (S2). The minimum of $`A_{m+1}p_m-A_mp_{m+1}`$ is 1, at $`m=1`$. All the finite values used here can be reproduced by starting with $`c_0=1,c_1=\cdots=c_{27}=0`$ and, for each $`v=1,\ldots,27`$, replacing $`c_j`$ by $`c_j+c_{j-v}`$ in increasing order $`j=v,\ldots,27`$. The final values are $`p_j=c_j`$. Substitution in (S2)–(S3) gives the first six cross-products $`3,1,5,16,26,38`$. Thus $`F_{m+1}\gt F_m`$ for every $`m\ge0`$. Equation (S4) is exact at both indices when $`r\ge m+2`$, proving strict increase there.

### Size of the increment

Summing (S3) up to $`X`$ gives

```math
\sum_{1\le u\le X}b_u=\frac32X\log X+O(X). \qquad (\mathrm{S6})
```

The sums of $`\tau(u)`$ and $`\tau_o(u)`$ have leading terms $`X\log X`$ and $`X\log X/2`$, as follows by fixing the divisor and summing the integer parts. For $`\tau(2u+1)`$ both factors are odd. Fixing the first odd factor $`d\le2X+1`$ leaves $`(2X+1)/(2d)+O(1)`$ choices for the second, up to the single product 1. Thus its sum also has leading term $`X\log X/2`$, with error $`O(X)`$ in all three sums.

DeSalvo and Pak proved $`\log\alpha_{j-1}-\log\alpha_j\sim a/(2j^{3/2})`$. Since $`\alpha_j\to1`$ by log-concavity and the partition bound, summing to infinity gives $`\log\alpha_j\sim a/\sqrt j`$. Therefore for each fixed $`B\ge1`$, the following estimates hold uniformly in $`1\le u\le B\sqrt m`$. [DeSalvo and Pak, Corollary 3.1](https://arxiv.org/pdf/1310.7982)

```math
\frac{p_{m-u}}{p_m}=e^{-au/\sqrt m}(1+o(1)),
\qquad
\alpha_{m-u}-\alpha_m=\frac{au}{2m^{3/2}}(1+o(1)).
```

The first estimate sums the log ratios across $`u`$ steps, and the second sums their differences. For $`B\sqrt m\lt u\le m/2`$ the same estimates give upper bounds $`O(e^{-cu/\sqrt m})`$ and $`O(u/m^{3/2})`$ for an absolute $`c\gt0`$. In (S5) divided by $`p_{m+1}`$, apply (S6) in blocks of length $`\sqrt m`$ to bound this tail by $`O((1+B)^2e^{-c'B}\log(m)/\sqrt m)`$ with $`c'\gt0`$. Terms with $`u\gt m/2`$ are exponentially small up to a polynomial factor, since $`p_{\lfloor m/2\rfloor}/p_m\ll e^{-c\sqrt m}`$. The extra term $`b_{m+1}/p_{m+1}`$ obeys the same bound. Partial summation of (S6) gives

```math
\sum_{u\ge1}u b_u e^{-au/\sqrt m}\sim\frac{3}{4a^2}m\log m.
```

Taking $`m\to\infty`$ and then $`B\to\infty`$ in (S5) yields $`F_{m+1}-F_m\sim3\log(m)/(8a\sqrt m)`$. Finally, the log-ratio estimate gives $`p_{m-r}/p_m\ll e^{-c r/\sqrt{m+1}}`$ for $`0\le r\le m`$. For example, $`\log\alpha_j\ge c/\sqrt{m+1}`$ for all sufficiently large $`j\le m`$, and the finitely many remaining steps only affect the absolute constant. Hence (S4) divided by $`p_m`$ is $`O((m+2)^{-2})`$ at both adjacent indices once $`r\ge C\sqrt{m+2}\log(m+2)`$, by increasing $`C`$ to cover $`m+1`$. This proves (S1). For the radius $`t=\pi/\sqrt{12(2m+1)}`$ it also gives $`\Delta V_r(m)/t^{3/2}\to+\infty`$ uniformly in that range.
