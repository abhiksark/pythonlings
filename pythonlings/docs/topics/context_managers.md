# Context Managers

Source: https://docs.python.org/3.9/reference/compound_stmts.html#the-with-statement

This local reference is generated from the official Python documentation and trimmed for pythonlings.

Context managers run setup and cleanup around a block using `with`.

## Extracted reference

8.5. The `with` statement

The `with` statement is used to wrap the execution of a block with
methods defined by a context manager (see section With Statement Context Managers).
This allows common `try`…`except`…`finally`
usage patterns to be encapsulated for convenient reuse.

```python
with_stmt ::=  "with" with_item ("," with_item)* ":" suite
with_item ::=  expression ["as" target]
```

The execution of the `with` statement with one “item” proceeds as follows:

- The context expression (the expression given in the `with_item`) is
evaluated to obtain a context manager.

- The context manager’s `__enter__()` is loaded for later use.

- The context manager’s `__exit__()` is loaded for later use.

- The context manager’s `__enter__()` method is invoked.

- If a target was included in the `with` statement, the return value
from `__enter__()` is assigned to it.

Note
The `with` statement guarantees that if the `__enter__()`
method returns without an error, then `__exit__()` will always be
called. Thus, if an error occurs during the assignment to the target list,
it will be treated the same as an error occurring within the suite would
be. See step 6 below.

- The suite is executed.

- The context manager’s `__exit__()` method is invoked. If an exception
caused the suite to be exited, its type, value, and traceback are passed as
arguments to `__exit__()`. Otherwise, three `None` arguments are
supplied.
If the suite was exited due to an exception, and the return value from the

## More reference

Source: https://docs.python.org/3.9/library/contextlib.html#contextlib.contextmanager

`contextlib.contextmanager` builds a context manager from a generator.

`@contextlib.contextmanager`

This function is a decorator that can be used to define a factory
function for `with` statement context managers, without needing to
create a class or separate `__enter__()` and `__exit__()` methods.

While many objects natively support use in with statements, sometimes a
resource needs to be managed that isn’t a context manager in its own right,
and doesn’t implement a `close()` method for use with `contextlib.closing`

An abstract example would be the following to ensure correct resource
management:

```python
from contextlib import contextmanager

@contextmanager
def managed_resource(*args, **kwds):
    # Code to acquire resource, e.g.:
    resource = acquire_resource(*args, **kwds)
    try:
        yield resource
    finally:
        # Code to release resource, e.g.:
        release_resource(resource)

>>> with managed_resource(timeout=3600) as resource:
...     # Resource is released at the end of this block,
...     # even if code in the block raises an exception
```

The function being decorated must return a generator-iterator when
called. This iterator must yield exactly one value, which will be bound to
the targets in the `with` statement’s `as` clause, if any.

At the point where the generator yields, the block nested in the `with`
statement is executed. The generator is then resumed after the block is exited.
If an unhandled exception occurs in the block, it is reraised inside the
generator at the point where the yield occurred. Thus, you can use a
`try`…`except`…`finally` statement to trap
