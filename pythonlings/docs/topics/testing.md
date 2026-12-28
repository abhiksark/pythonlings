# Testing

Source: https://docs.python.org/3.9/library/unittest.html

This local reference is generated from the official Python documentation and trimmed for pythonlings.

Tests encode expected behavior so code can be checked repeatedly.

## Extracted reference

`unittest` — Unit testing framework

Source code: Lib/unittest/__init__.py

(If you are already familiar with the basic concepts of testing, you might want
to skip to the list of assert methods.)

The `unittest` unit testing framework was originally inspired by JUnit
and has a similar flavor as major unit testing frameworks in other
languages. It supports test automation, sharing of setup and shutdown code
for tests, aggregation of tests into collections, and independence of the
tests from the reporting framework.

To achieve this, `unittest` supports some important concepts in an
object-oriented way:

test fixture

A test fixture represents the preparation needed to perform one or more
tests, and any associated cleanup actions. This may involve, for example,
creating temporary or proxy databases, directories, or starting a server
process.

test case

A test case is the individual unit of testing. It checks for a specific
response to a particular set of inputs. `unittest` provides a base class,
`TestCase`, which may be used to create new test cases.

test suite

A test suite is a collection of test cases, test suites, or both. It is
used to aggregate tests that should be executed together.

test runner

A test runner is a component which orchestrates the execution of tests
and provides the outcome to the user. The runner may use a graphical interface,
a textual interface, or return a special value to indicate the results of
executing the tests.

## More reference

Source: https://docs.python.org/3.9/library/doctest.html#how-it-works

How doctest finds and runs examples embedded in docstrings.

How It Works

This section examines in detail how doctest works: which docstrings it looks at,
how it finds interactive examples, what execution context it uses, how it
handles exceptions, and how option flags can be used to control its behavior.
This is the information that you need to know to write doctest examples; for
information about actually running doctest on these examples, see the following
sections.

Which Docstrings Are Examined?

The module docstring, and all function, class and method docstrings are
searched. Objects imported into the module are not searched.

In addition, if `M.__test__` exists and “is true”, it must be a dict, and each
entry maps a (string) name to a function object, class object, or string.
Function and class object docstrings found from `M.__test__` are searched, and
strings are treated as if they were docstrings. In output, a key `K` in
`M.__test__` appears with name

```python
<name of M>.__test__.K
```

Any classes found are recursively searched similarly, to test docstrings in
their contained methods and nested classes.

CPython implementation detail: Prior to version 3.4, extension modules written in C were not fully
searched by doctest.

How are Docstring Examples Recognized?

In most cases a copy-and-paste of an interactive console session works fine,
but doctest isn’t trying to do an exact emulation of any specific Python shell.

```python
>>> # comments are ignored
>>> x = 12
>>> x
12
>>> if x == 13:
...     print("yes")
... else:
...     print("no")
...     print("NO")
...     print("NO!!!")
...
no
NO
NO!!!
>>>
```
