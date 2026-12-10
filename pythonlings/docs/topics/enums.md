# Enums

Source: https://docs.python.org/3/library/enum.html

This local reference is generated from the official Python documentation and trimmed for pythonlings.

Enums define named constant values that are easier to read than raw literals.

## Extracted reference

`enum` — Support for enumerations

Added in version 3.4.

Source code: Lib/enum.py

Important

This page contains the API reference information. For tutorial
information and discussion of more advanced topics, see

- Basic Tutorial

- Advanced Tutorial

- Enum Cookbook

An enumeration:

- is a set of symbolic names (members) bound to unique values

- can be iterated over to return its canonical (i.e. non-alias) members in
definition order

- uses call syntax to return members by value

- uses index syntax to return members by name

Enumerations are created either by using `class` syntax, or by
using function-call syntax:

```python
>>> from enum import Enum

>>> # class syntax
>>> class Color(Enum):
...     RED = 1
...     GREEN = 2
...     BLUE = 3
```

## More reference

Source: https://docs.python.org/3/library/enum.html#enum.Flag

`Flag` enums combine members with bitwise operators.

class enum.Flag

`Flag` is the same as `Enum`, but its members support the bitwise
operators `&` (AND), `|` (OR), `^` (XOR), and `~` (INVERT);
the results of those operations are (aliases of) members of the enumeration.

__contains__(self, value)

Returns True if value is in self:

```python
>>> from enum import Flag, auto
>>> class Color(Flag):
...     RED = auto()
...     GREEN = auto()
...     BLUE = auto()
...
>>> purple = Color.RED | Color.BLUE
>>> white = Color.RED | Color.GREEN | Color.BLUE
>>> Color.GREEN in purple
False
>>> Color.GREEN in white
True
>>> purple in white
True
>>> white in purple
False
```

__iter__(self)

Returns all contained non-alias members:

```python
>>> list(Color.RED)
[<Color.RED: 1>]
>>> list(purple)
[<Color.RED: 1>, <Color.BLUE: 4>]
```
