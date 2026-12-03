# A counterexample to the even hook-length bias conjecture

**English** · [简体中文](README.zh-CN.md)

[Further results on adjacent hook lengths](supplement.md) give the complete sign for length 8, the last negative sizes for even lengths 10 through 20, and bounds for general even lengths.

As the even hook length grows, the last negative size has order $`k^2/(\log k)^2`$. [Proof of the matching bounds](growth.md)

For every even hook length from 10 through 384, the negative differences occupy a single run of odd sizes. Across all even hook lengths at least 10, only finitely many adjacent pairs of normalized odd differences fail to increase. [Uniform increment theorem](increments.md) · [Exact endpoints and certificates](increments-finite.md)

Among the partitions of 13 into odd parts, five cells have hook length 10 and six have hook length 11. This disproves Conjecture 1.7 as stated by Wenxia Qu and Wenston J. T. Zang in arXiv:2501.13753v1. Writing $`H_k(n)`$ for their $`b_{2,k}(n)`$, the conjecture asks whether $`H_k(n)\ge H_{k+1}(n)`$ for every even $`k\ge8`$ and every integer $`n\ge0`$ with $`n\ne k+1`$. The choice $`k=10`$, $`n=13`$ meets those conditions. [Qu and Zang, Conjecture 1.7](https://arxiv.org/html/2501.13753v1#S1.Thmthm7)

## Counting the hooks

Draw each partition as left-aligned rows, longest first, and number rows and columns from 1. The hook at $`(i,j)`$ consists of the cell itself, the cells to its right in row $`i`$, and the cells below it in column $`j`$. For row lengths $`\lambda_1,\ldots,\lambda_\ell`$ and column heights $`\lambda'_j`$, its length is

```math
h(i,j)=\lambda_i-j+\lambda'_j-i+1.
```

The largest hook is at $`(1,1)`$ and has length $`\lambda_1+\ell-1`$. For example, in $`(3^2,1^7)`$ the first column has height 9. Its top two cells have hook lengths 11 and 10, respectively. Every other cell has hook length at most 7.

The table lists every cell of the two specified lengths. An exponent records the multiplicity of a part. A dash means that the partition has no cell of that length. To enumerate the partitions, fix the largest odd part and split the remainder into odd parts no larger than it. For largest parts 13, 11, 9, 7, 5, 3 and 1 this gives 1, 1, 2, 4, 5, 4 and 1 partitions, respectively.

| Partition of 13 | Largest hook | Cells of length 10 | Cells of length 11 |
| --- | ---: | --- | --- |
| $`(13)`$ | 13 | $`(1,4)`$ | $`(1,3)`$ |
| $`(11,1^2)`$ | 13 | $`(1,2)`$ | — |
| $`(9,3,1)`$ | 11 | — | $`(1,1)`$ |
| $`(9,1^4)`$ | 13 | — | — |
| $`(7,5,1)`$ | 9 | — | — |
| $`(7,3^2)`$ | 9 | — | — |
| $`(7,3,1^3)`$ | 11 | — | $`(1,1)`$ |
| $`(7,1^6)`$ | 13 | — | — |
| $`(5^2,3)`$ | 7 | — | — |
| $`(5^2,1^3)`$ | 9 | — | — |
| $`(5,3^2,1^2)`$ | 9 | — | — |
| $`(5,3,1^5)`$ | 11 | — | $`(1,1)`$ |
| $`(5,1^8)`$ | 13 | — | — |
| $`(3^4,1)`$ | 7 | — | — |
| $`(3^3,1^4)`$ | 9 | — | — |
| $`(3^2,1^7)`$ | 11 | $`(2,1)`$ | $`(1,1)`$ |
| $`(3,1^{10})`$ | 13 | $`(2,1)`$ | — |
| $`(1^{13})`$ | 13 | $`(4,1)`$ | $`(3,1)`$ |
| **Total cells** | | **5** | **6** |

Thus $`H_{10}(13)=5\lt 6=H_{11}(13)`$. The excluded size for $`k=10`$ is 11.

Qu and Zang’s paper, “On the hook length biases of the 2- and 3-regular partitions,” appeared in the *Journal of Number Theory* **280** (2026), 455–480. [Publication record, DOI 10.1016/j.jnt.2025.08.016](https://crossmark.crossref.org/dialog/?doi=10.1016/j.jnt.2025.08.016)
