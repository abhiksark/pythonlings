# Conditionals

Source: https://docs.python.org/3.9/tutorial/controlflow.html#if-statements

This local reference is generated from the official Python documentation and trimmed for pythonlings.

`if`, `elif`, and `else` choose which block runs based on boolean conditions.

## Extracted reference

4.1. `if` Statements

Perhaps the most well-known statement type is the `if` statement. For
example:

```python
>>> x = int(input("Please enter an integer: "))
Please enter an integer: 42
>>> if x < 0:
...     x = 0
...     print('Negative changed to zero')
... elif x == 0:
...     print('Zero')
... elif x == 1:
...     print('Single')
... else:
...     print('More')
...
More
```

There can be zero or more `elif` parts, and the `else` part is
optional. The keyword ‘`elif`’ is short for ‘else if’, and is useful
to avoid excessive indentation. An `if` … `elif` …
`elif` … sequence is a substitute for the `switch` or
`case` statements found in other languages.

## More reference

Source: https://docs.python.org/3.9/reference/compound_stmts.html#the-if-statement

How Python chooses which branch of an `if` statement to run.

8.1. The `if` statement

The `if` statement is used for conditional execution:

```python
if_stmt ::=  "if" assignment_expression ":" suite
             ("elif" assignment_expression ":" suite)*
             ["else" ":" suite]
```

It selects exactly one of the suites by evaluating the expressions one by one
until one is found to be true (see section Boolean operations for the definition of
true and false); then that suite is executed (and no other part of the
`if` statement is executed or evaluated). If all expressions are
false, the suite of the `else` clause, if present, is executed.
