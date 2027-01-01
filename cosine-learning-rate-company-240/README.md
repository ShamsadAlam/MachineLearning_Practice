# cosine-learning-rate: Adobe case

Intermediate | problemset | dl-training-theory | learning-rate-schedules | adobe

Adobe-inspired model-training pipeline changes its learning rate over the course of a training schedule. You need to calculate the cosine-decayed learning rate at a requested training step so the scheduler matches the experiment configuration.

Compute the cosine-annealed learning rate at step `t` of `T`: $\eta_{\min}+\tfrac12(\eta_{\max}-\eta_{\min})\big(1+\cos(\pi t/T)\big)$. Note the argument order `(t, T, lr_max, lr_min)`. `t` is not clamped, so for $t>T$ the cosine starts rising again.

Implement `solve(t,T,lr_max,lr_min)`.

**Returns.** Return the learning rate as a Python float. `T` must be positive.

### Examples

**Example 1**

Input:

```python
solve(5, 10, 0.1, 0.0)
```

Output:

```text
0.05
```

**Example 2**

Input:

```python
solve(0, 10, 0.1, 0.01)
```

Output:

```text
0.1
```

**Example 3**

Input:

```python
solve(10, 10, 0.1, 0.01)
```

Output:

```text
0.01
```
