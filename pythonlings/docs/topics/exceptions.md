# Exceptions

Source: https://docs.python.org/3.9/tutorial/errors.html#handling-exceptions

This local reference is generated from the official Python documentation and trimmed for pythonlings.

`try` and `except` handle errors without crashing the whole program.

## Extracted reference

8.3. Handling Exceptions

It is possible to write programs that handle selected exceptions. Look at the
following example, which asks the user for input until a valid integer has been
entered, but allows the user to interrupt the program (using Control-C or
whatever the operating system supports); note that a user-generated interruption
is signalled by raising the `KeyboardInterrupt` exception.

```python
>>> while True:
...     try:
...         x = int(input("Please enter a number: "))
...         break
...     except ValueError:
...         print("Oops!  That was no valid number.  Try again...")
...
```

The `try` statement works as follows.

- First, the try clause (the statement(s) between the `try` and
`except` keywords) is executed.

- If no exception occurs, the except clause is skipped and execution of the
`try` statement is finished.

- If an exception occurs during execution of the try clause, the rest of the
clause is skipped. Then if its type matches the exception named after the
`except` keyword, the except clause is executed, and then execution
continues after the `try` statement.

- If an exception occurs which does not match the exception named in the except
clause, it is passed on to outer `try` statements; if no handler is
found, it is an unhandled exception and execution stops with a message as
shown above.

A `try` statement may have more than one except clause, to specify
handlers for different exceptions. At most one handler will be executed.
Handlers only handle exceptions that occur in the corresponding try clause, not
in other handlers of the same `try` statement. An except clause may

## More reference

Source: https://docs.python.org/3.9/library/exceptions.html#concrete-exceptions

Concrete built-in exceptions like ValueError, KeyError, and TypeError.

Concrete exceptions

The following exceptions are the exceptions that are usually raised.

exception `AssertionError`

Raised when an `assert` statement fails.

exception `AttributeError`

Raised when an attribute reference (see Attribute references) or
assignment fails. (When an object does not support attribute references or
attribute assignments at all, `TypeError` is raised.)

exception `EOFError`

Raised when the `input()` function hits an end-of-file condition (EOF)
without reading any data. (N.B.: the `io.IOBase.read()` and
`io.IOBase.readline()` methods return an empty string when they hit EOF.)

exception `FloatingPointError`

Not currently used.

exception `GeneratorExit`

Raised when a generator or coroutine is closed;
see `generator.close()` and `coroutine.close()`. It
directly inherits from `BaseException` instead of `Exception` since
it is technically not an error.

exception `ImportError`

Raised when the `import` statement has troubles trying to
load a module. Also raised when the “from list” in `from ... import`
has a name that cannot be found.

The `name` and `path` attributes can be set using keyword-only
arguments to the constructor. When set they represent the name of the module
that was attempted to be imported and the path to any file which triggered
