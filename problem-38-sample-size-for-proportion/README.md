# Sample Size for Proportion

Beginner | problemset | data-stats-for-ds | experiment-design

Estimate the sample size needed **per group** to detect a difference between two proportions $p_1$ and $p_2$ with a two-sided test, using $z_{\alpha/2}=1.96$ (5% significance) and $z_\beta=0.84$ (80% power).

Implement `solve(p1, p2)`.

**Returns.** Return an `int`, rounded up. Both rates must lie in $[0,1]$ and must differ; otherwise `ValueError` is raised.

### Examples

**Example 1**

Input:

```python
solve(0.1, 0.15)
```

Output:

```text
685
```

**Example 2**

Input:

```python
solve(0.5, 0.6)
```

Output:

```text
387
```
