# Functional Tools

Source: https://docs.python.org/3.9/howto/functional.html

This local reference is generated from the official Python documentation and trimmed for pythonlings.

Functional style uses functions, iterators, and transformations as building blocks.

## Extracted reference

Functional Programming HOWTO

Author

A. M. Kuchling

Release

0.32

In this document, we’ll take a tour of Python’s features suitable for
implementing programs in a functional style. After an introduction to the
concepts of functional programming, we’ll look at language features such as
iterators and generators and relevant library modules such as
`itertools` and `functools`.

Introduction

This section explains the basic concept of functional programming; if
you’re just interested in learning about Python language features,
skip to the next section on Iterators.

Programming languages support decomposing problems in several different ways:

- Most programming languages are procedural: programs are lists of
instructions that tell the computer what to do with the program’s input. C,
Pascal, and even Unix shells are procedural languages.

- In declarative languages, you write a specification that describes the
problem to be solved, and the language implementation figures out how to
perform the computation efficiently. SQL is the declarative language you’re
most likely to be familiar with; a SQL query describes the data set you want
to retrieve, and the SQL engine decides whether to scan tables or use indexes,
which subclauses should be performed first, etc.

- Object-oriented programs manipulate collections of objects. Objects have
internal state and support methods that query or modify this internal state in
some way. Smalltalk and Java are object-oriented languages. C++ and Python
are languages that support object-oriented programming, but don’t force the
use of object-oriented features.

## More reference

Source: https://docs.python.org/3.9/library/itertools.html#itertool-functions

itertools building blocks with signatures and usage patterns.

Itertool functions

The following module functions all construct and return iterators. Some provide
streams of infinite length, so they should only be accessed by functions or
loops that truncate the stream.

`itertools.accumulate`(iterable[, func, *, initial=None])

Make an iterator that returns accumulated sums, or accumulated
results of other binary functions (specified via the optional
func argument).

If func is supplied, it should be a function
of two arguments. Elements of the input iterable may be any type
that can be accepted as arguments to func. (For example, with
the default operation of addition, elements may be any addable
type including `Decimal` or
`Fraction`.)

Usually, the number of elements output matches the input iterable.
However, if the keyword argument initial is provided, the
accumulation leads off with the initial value so that the output
has one more element than the input iterable.

Roughly equivalent to:

```python
def accumulate(iterable, func=operator.add, *, initial=None):
    'Return running totals'
    # accumulate([1,2,3,4,5]) --> 1 3 6 10 15
    # accumulate([1,2,3,4,5], initial=100) --> 100 101 103 106 110 115
    # accumulate([1,2,3,4,5], operator.mul) --> 1 2 6 24 120
    it = iter(iterable)
    total = initial
    if initial is None:
        try:
            total = next(it)
        except StopIteration:
            return
    yield total
    for element in it:
        total = func(total, element)
        yield total
```
