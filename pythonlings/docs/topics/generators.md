# Generators

Source: https://docs.python.org/3.9/tutorial/classes.html#generators

This local reference is generated from the official Python documentation and trimmed for pythonlings.

Generators produce values lazily with `yield` instead of returning a whole collection.

## Extracted reference

9.9. Generators

Generators are a simple and powerful tool for creating iterators. They
are written like regular functions but use the `yield` statement
whenever they want to return data. Each time `next()` is called on it, the
generator resumes where it left off (it remembers all the data values and which
statement was last executed). An example shows that generators can be trivially
easy to create:

```python
def reverse(data):
    for index in range(len(data)-1, -1, -1):
        yield data[index]
```

```python
>>> for char in reverse('golf'):
...     print(char)
...
f
l
o
g
```

Anything that can be done with generators can also be done with class-based
iterators as described in the previous section. What makes generators so
compact is that the `__iter__()` and `__next__()` methods
are created automatically.

Another key feature is that the local variables and execution state are
automatically saved between calls. This made the function easier to write and
much more clear than an approach using instance variables like `self.index`
and `self.data`.

In addition to automatic method creation and saving program state, when
generators terminate, they automatically raise `StopIteration`. In
combination, these features make it easy to create iterators with no more effort
than writing a regular function.

## More reference

Source: https://docs.python.org/3.9/reference/expressions.html#generator-expressions

Generator expression syntax for compact lazy iterators.

6.2.8. Generator expressions

A generator expression is a compact generator notation in parentheses:

```python
generator_expression ::=  "(" expression comp_for ")"
```

A generator expression yields a new generator object. Its syntax is the same as
for comprehensions, except that it is enclosed in parentheses instead of
brackets or curly braces.

Variables used in the generator expression are evaluated lazily when the
`__next__()` method is called for the generator object (in the same
fashion as normal generators). However, the iterable expression in the
leftmost `for` clause is immediately evaluated, so that an error
produced by it will be emitted at the point where the generator expression
is defined, rather than at the point where the first value is retrieved.
Subsequent `for` clauses and any filter condition in the leftmost
`for` clause cannot be evaluated in the enclosing scope as they may
depend on the values obtained from the leftmost iterable. For example:
`(x*y for x in range(10) for y in range(x, x+10))`.

The parentheses can be omitted on calls with only one argument. See section
Calls for details.

To avoid interfering with the expected operation of the generator expression
itself, `yield` and `yield from` expressions are prohibited in the
implicitly defined generator.

If a generator expression contains either `async for`
clauses or `await` expressions it is called an
asynchronous generator expression. An asynchronous generator
expression returns a new asynchronous generator object,
which is an asynchronous iterator (see Asynchronous Iterators).

New in version 3.6: Asynchronous generator expressions were introduced.

Changed in version 3.7: Prior to Python 3.7, asynchronous generator expressions could
only appear in `async def` coroutines. Starting
