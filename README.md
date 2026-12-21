# Awesome Scala

Preserve error positions in a batch import.

## Decision

Using flatMap with toIntOption can silently drop a rejected row. Use zipWithIndex and produce an Either for each value when the operator needs every bad row number. Compare an early exit with collecting all failures.

## Reading path

1. [Compare Option and Either](https://docs.scala-lang.org/scala3/book/fp-functional-error-handling.html)
2. [Represent errors as data](https://docs.scala-lang.org/scala3/book/domain-modeling-tools.html)
3. [Choose map or flatMap](https://docs.scala-lang.org/scala3/book/collections-methods.html)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def errors(rows):
    return [i for i, v in enumerate(rows, 1)
            if len(v) != 1 or v not in "0123456789"]

assert errors(["3", "x", "0", ""]) == [2, 4]
assert errors(["0"]) == []
assert errors([]) == []
```

## Limitations

Only single-digit ASCII counts are valid here. The example returns one-based row numbers. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
