# Type Hints

Source: https://docs.python.org/3.9/library/typing.html

This local reference is generated from the official Python documentation and trimmed for pythonlings.

Type hints annotate expected values and help tools reason about your code.

## Extracted reference

`typing` — Support for type hints

New in version 3.5.

Source code: Lib/typing.py

Note

The Python runtime does not enforce function and variable type annotations.
They can be used by third party tools such as type checkers, IDEs, linters,
etc.

This module provides runtime support for type hints. The most fundamental
support consists of the types `Any`, `Union`, `Callable`,
`TypeVar`, and `Generic`. For a full specification, please see
PEP 484. For a simplified introduction to type hints, see PEP 483.

The function below takes and returns a string and is annotated as follows:

```python
def greeting(name: str) -> str:
    return 'Hello ' + name
```

In the function `greeting`, the argument `name` is expected to be of type
`str` and the return type `str`. Subtypes are accepted as
arguments.

New features are frequently added to the `typing` module.
The typing_extensions package
provides backports of these new features to older versions of Python.

Relevant PEPs

Since the initial introduction of type hints in PEP 484 and PEP 483, a
number of PEPs have modified and enhanced Python’s framework for type
annotations. These include:

PEP 526: Syntax for Variable Annotations Introducing syntax for annotating variables outside of function
definitions, and `ClassVar`

## More reference

Source: https://docs.python.org/3.9/tutorial/controlflow.html#function-annotations

How annotations are stored in `__annotations__`.

4.7.8. Function Annotations

Function annotations are completely optional metadata
information about the types used by user-defined functions (see PEP 3107 and
PEP 484 for more information).

Annotations are stored in the `__annotations__`
attribute of the function as a dictionary and have no effect on any other part of the
function. Parameter annotations are defined by a colon after the parameter name, followed
by an expression evaluating to the value of the annotation. Return annotations are
defined by a literal `->`, followed by an expression, between the parameter
list and the colon denoting the end of the `def` statement. The
following example has a required argument, an optional argument, and the return
value annotated:

```python
>>> def f(ham: str, eggs: str = 'eggs') -> str:
...     print("Annotations:", f.__annotations__)
...     print("Arguments:", ham, eggs)
...     return ham + ' and ' + eggs
...
>>> f('spam')
Annotations: {'ham': <class 'str'>, 'return': <class 'str'>, 'eggs': <class 'str'>}
Arguments: spam eggs
'spam and eggs'
```
