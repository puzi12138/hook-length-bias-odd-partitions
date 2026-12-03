# Exact negative intervals for even $`10\le k\le384`$

[简体中文](increments-finite.zh-CN.md) · [Uniform growth of adjacent differences](increments.md)

Let $`D_k(n)=H_k(n)-H_{k+1}(n)`$, where $`H_h(n)`$ counts cells of hook length $`h`$ over all partitions of $`n`$ into odd parts. For each of the 188 even integers $`10\le k\le384`$, the complete negative set is $`k+1,k+3,\dots,L_k`$. Every $`n\lt k`$ gives zero. Among $`n\ge k`$, the only zero in these rows is $`(k,n)=(22,45)`$, where both hook counts equal 756. All remaining values are positive. The table gives the first and last negative index, the number of negative indices, the values at $`L_k,L_k+2`$, and all zeros at or above $`k`$. For example, $`L_{258}=1855`$ and $`L_{384}=3559`$. [All 188 rows](increments-signs.tsv)

## The finite series and its positive tail

Put $`k=2r`$, $`O(q)=\prod_{j\ge1}(1+q^j)`$ and $`O(q)R(q)=\sum_{n\ge0}D_k(n)q^n`$. For $`i=0,\ldots,r-1`$ define

```math
U_a=\frac{q^a}{1-q^{2a}},\qquad w_i=\frac{1-q}{1-q^{2i+2}},\qquad
G(a,i)=q^{a+i}\binom{a-1}{i}_{q^2}\prod_{j=1}^{i}(1-q^{2j-1}).
```

Write $`X_i=G(k-i,i)`$, $`Y_i=G(k-1-i,i)`$ and $`Z_i=G(r,i)`$. The paired marked-hook formula gives the input rational function

```math
R=U_r-U_k-U_{k+1}+\sum_{i=0}^{r-1}
       \bigl[X_i-Y_i+w_i(X_i+Y_i-Z_i)\bigr].
```

The Gaussian binomial $`\binom{u}{i}_x`$ is $`\prod_{j=1}^i(1-x^{u-i+j})/(1-x^j)`$. This identity connects the arithmetic below to the original hook counts. [Derivation of the paired formula](growth.md)

Take $`J=385`$, $`S(q)=\prod_{j=1}^J(1+q^j)`$ and $`V(q)=S(q)R(q)=\sum v_nq^n`$. Each $`S w_i G(a,i)`$ is a polynomial. At $`q=1`$ the numerator contains $`1-q`$. At a root of odd order $`d\gt 1`$ dividing $`2i+2`$, one has $`d\mid i+1`$ and $`d\le2i-1`$, so the odd product in $`G`$ contains $`1-q^d`$. At a root of even order $`d\mid2i+2`$, $`S`$ contains $`1+q^{d/2}`$. These cover all the simple roots of the denominator. Also, $`U_r-q^k/(1-q^k)=q^r/(1+q^r)`$, whose denominator divides $`S`$. It follows that the difference between $`V`$ and

```math
S(q)\left(\frac{q^{2k}}{1-q^{2k}}-\frac{q^{k+1}}{1-q^{2k+2}}\right)
```

is a polynomial of degree at most $`N_k=J(J+1)/2+\lceil k(k+1)/3\rceil`$. Indeed, $`\deg X_i=k+2(k-1)i-3i^2\le\lceil k(k+1)/3\rceil`$, the other two degrees are at most $`\deg X_i`$, and $`w_i`$ is proper.

Let $`A_d(j)`$ be the number of subsets of $`\{1,\ldots,J\}`$ with sum congruent to $`j\bmod d`$. For all $`n\gt N_k`$ we now have

```math
v_n=A_{2k}(n)-A_{2k+2}(n-k-1).
```

The two arguments have opposite parities. Every pair of residue classes with those parities occurs because $`\gcd(2k,2k+2)=2`$. The verifier computes both subset tables by successively adding each table to its cyclic shift by the new part. For each row and each $`p\in\{0,1\}`$ it checks that the following integer is strictly positive.

```math
\min_{a\equiv p\ (2)}A_{2k}(a)
-\max_{b\equiv1-p\ (2)}A_{2k+2}(b).
```

This checks the entire infinite periodic tail.

## From prefix sums to all hook differences

The verifier computes $`v_0,\ldots,v_{N_k}`$, checks $`v_n=0`$ below $`k`$, and checks every prefix sum for nonnegativity. Let $`B_k`$ be the last $`n\ge k`$ with $`v_n\le0`$. The positive tail above makes $`B_k`$ a finite quantity.

At index $`e`$ create $`|v_e|`$ labels of its sign. Match each negative label at $`e`$ to a distinct, previously unused positive label at $`f\lt e`$. The prefix condition guarantees that these labels exist. In $`O R=V\prod_{j\gt J}(1+q^j)`$, a negative label contributing at $`n\gt B_k`$ carries a nonempty partition of $`n-e`$ into distinct parts greater than $`J`$. Increase its largest part by $`e-f`$ and use its matched positive label. The image has the same total weight. The label determines the increment, and the new largest part is unique, so this is an injection. At least one positive label at $`n`$ itself remains with the empty partition. Thus $`D_k(n)\gt 0`$ for every $`n\gt B_k`$. Direct expansion of $`O R`$ through $`B_k+2`$ gives the signs, zeros and endpoint values in the table.

## Exact integer verification

For truncation at degree $`N`$, the script substitutes $`q=b=2^{8w}`$ modulo $`b^{N+1}`$. If all coefficients to be read have absolute value below $`b/2`$, adding $`(b/2)\sum_{j=0}^N b^j`$ gives an unambiguous digit for each signed coefficient. To bound the core coefficients, put $`T_h=\sum_i2^i\binom{h-i}{i}\le2^h`$, by $`T_0=T_1=1`$ and $`T_h=T_{h-1}+2T_{h-2}`$. The sums of the absolute coefficients of the three polynomial families are bounded in total by $`T_{k-1},T_{k-2},3^{r-1}`$, respectively. A coefficient of $`w_iG`$ is bounded by twice the sum of the absolute coefficients of $`G`$. Hence

```math
\bigl|[q^n]R\bigr|\le3+3T_{k-1}+3T_{k-2}+2\cdot3^{r-1}\lt 2^{k+3}.
```

Multiplication by $`S`$ adds a factor of at most $`2^J`$ to the bound. The script takes $`8w\ge J+k+5`$. For the actual differences it uses $`b\gt 2N[q^N]O`$. A diagram of size $`n`$ has at most $`n`$ hooks of either specified length, and the odd-part partition counts increase weakly by adjoining a part 1.

Place the script and table in the same directory and run `python increments-verify.py`. The Python 3 standard library suffices. The default recurrence evaluates the marked-hook sum across hook lengths. For an independent termwise evaluation of a selected row, run `python increments-verify.py --direct --from-k 22 --through 22`. The option `--examples-only` checks the 756-hook equality by listing the odd-part diagrams of size 45 and reproduces the decreasing normalized step at $`k=154,m=573`$ by both hook recurrences. [Verification script](increments-verify.py) · [Endpoint table](increments-signs.tsv)
