# Itertools

Source: https://docs.python.org/3.9/library/itertools.html

This local reference is generated from the official Python documentation and trimmed for pythonlings.

`itertools` provides fast iterator building blocks for loops and data pipelines.

## Extracted reference

`itertools` — Functions creating iterators for efficient looping

This module implements a number of iterator building blocks inspired
by constructs from APL, Haskell, and SML. Each has been recast in a form
suitable for Python.

The module standardizes a core set of fast, memory efficient tools that are
useful by themselves or in combination. Together, they form an “iterator
algebra” making it possible to construct specialized tools succinctly and
efficiently in pure Python.

For instance, SML provides a tabulation tool: `tabulate(f)` which produces a
sequence `f(0), f(1), ...`. The same effect can be achieved in Python
by combining `map()` and `count()` to form `map(f, count())`.

These tools and their built-in counterparts also work well with the high-speed
functions in the `operator` module. For example, the multiplication
operator can be mapped across two vectors to form an efficient dot-product:
`sum(map(operator.mul, vector1, vector2))`.

Infinite iterators:

Iterator

Arguments

Results

Example

`count()`

start, [step]

start, start+step, start+2*step, …

`count(10) --> 10 11 12 13 14 ...`

`cycle()`

## More reference

Source: https://docs.python.org/3.9/howto/functional.html#the-itertools-module

The functional HOWTO's tour of itertools with examples.

The itertools module

The `itertools` module contains a number of commonly-used iterators as well
as functions for combining several iterators. This section will introduce the
module’s contents by showing small examples.

The module’s functions fall into a few broad classes:

- Functions that create a new iterator based on an existing iterator.

- Functions for treating an iterator’s elements as function arguments.

- Functions for selecting portions of an iterator’s output.

- A function for grouping an iterator’s output.

Creating new iterators

`itertools.count(start, step)` returns an infinite
stream of evenly spaced values. You can optionally supply the starting number,
which defaults to 0, and the interval between numbers, which defaults to 1:

```python
itertools.count() =>
  0, 1, 2, 3, 4, 5, 6, 7, 8, 9, ...
itertools.count(10) =>
  10, 11, 12, 13, 14, 15, 16, 17, 18, 19, ...
itertools.count(10, 5) =>
  10, 15, 20, 25, 30, 35, 40, 45, 50, 55, ...
```

`itertools.cycle(iter)` saves a copy of the contents of
a provided iterable and returns a new iterator that returns its elements from
first to last. The new iterator will repeat these elements infinitely.

```python
itertools.cycle([1, 2, 3, 4, 5]) =>
  1, 2, 3, 4, 5, 1, 2, 3, 4, 5, ...
```
