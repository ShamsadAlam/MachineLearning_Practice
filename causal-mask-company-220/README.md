# causal-mask: Razorpay case

Beginner | problemset | transformer-llm | transformer-architecture | razorpay

Razorpay-inspired transaction-sequence model must not allow a prediction at position t to inspect events that occur later in the sequence. You need to construct the causal attention mask that blocks those future positions.

Build the lower-triangular boolean mask of size $n\times n$: entry $(i,j)$ is `True` when position $i$ may look at position $j$, i.e. $j\le i$.

Implement `solve(n)`.

**Returns.** Return an $n\times n$ boolean NumPy array.

### Examples

**Example 1**

Input:

```python
solve(3)
```

Output:

```text
[[True, False, False], [True, True, False], [True, True, True]]
```

**Example 2**

Input:

```python
solve(1)
```

Output:

```text
[[True]]
```
