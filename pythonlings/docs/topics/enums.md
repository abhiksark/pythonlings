# Enums

Source: https://docs.python.org/3.9/library/enum.html#creating-an-enum

This local reference is generated from the official Python documentation and trimmed for pythonlings.

Enums define named constant values that are easier to read than raw literals.

## Extracted reference

Creating an Enum

Enumerations are created using the `class` syntax, which makes them
easy to read and write. An alternative creation method is described in
Functional API. To define an enumeration, subclass `Enum` as
follows:

```python
>>> from enum import Enum
>>> class Color(Enum):
...     RED = 1
...     GREEN = 2
...     BLUE = 3
...
```

Note

Enum member values

Member values can be anything: `int`, `str`, etc.. If
the exact value is unimportant you may use `auto` instances and an
appropriate value will be chosen for you. Care must be taken if you mix
`auto` with other values.

Note

Nomenclature

- The class `Color` is an enumeration (or enum)

- The attributes `Color.RED`, `Color.GREEN`, etc., are
enumeration members (or enum members) and are functionally constants.

- The enum members have names and values (the name of
`Color.RED` is `RED`, the value of `Color.BLUE` is
`3`, etc.)

Note

## More reference

Source: https://docs.python.org/3.9/library/enum.html#flag

`Flag` enums combine members with bitwise operators.

Flag

The last variation is `Flag`. Like `IntFlag`, `Flag`
members can be combined using the bitwise operators (&, |, ^, ~). Unlike
`IntFlag`, they cannot be combined with, nor compared against, any
other `Flag` enumeration, nor `int`. While it is possible to
specify the values directly it is recommended to use `auto` as the
value and let `Flag` select an appropriate value.

New in version 3.6.

Like `IntFlag`, if a combination of `Flag` members results in no
flags being set, the boolean evaluation is `False`:

```python
>>> from enum import Flag, auto
>>> class Color(Flag):
...     RED = auto()
...     BLUE = auto()
...     GREEN = auto()
...
>>> Color.RED & Color.GREEN
<Color.0: 0>
>>> bool(Color.RED & Color.GREEN)
False
```

Individual flags should have values that are powers of two (1, 2, 4, 8, …),
while combinations of flags won’t:

```python
>>> class Color(Flag):
...     RED = auto()
...     BLUE = auto()
...     GREEN = auto()
...     WHITE = RED | BLUE | GREEN
...
>>> Color.WHITE
<Color.WHITE: 7>
```
