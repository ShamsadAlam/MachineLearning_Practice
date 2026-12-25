# majority-bag-vote: Airbnb case

Beginner | problemset | classical-ml-trees-ensembles | bagging | airbnb

Airbnb-inspired listing-quality model uses several bootstrap-trained classifiers that may disagree on a prediction. You need to aggregate their class votes deterministically so the team has a reliable majority-vote baseline.

`predictions` holds the class predicted by each bootstrap-trained classifier for **one** sample. Return the most frequent class; if several classes tie, return the smallest.

Implement `solve(predictions)`.

**Returns.** Return the winning class as a Python `int`. Classes are non-negative integers.

### Examples

**Example 1**

Input:

```python
solve([0, 1, 1, 0, 1])
```

Output:

```text
1
```

**Example 2**

Input:

```python
solve([2, 0, 2, 0, 1])
```

Output:

```text
0
```
