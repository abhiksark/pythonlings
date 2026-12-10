# Asyncio

Source: https://docs.python.org/3/library/asyncio.html

This local reference is generated from the official Python documentation and trimmed for pythonlings.

`asyncio` runs concurrent I/O-bound work with coroutines and an event loop.

## Extracted reference

`asyncio` — Asynchronous I/O

Hello World!

```python
import asyncio

async def main():
    print('Hello ...')
    await asyncio.sleep(1)
    print('... World!')

asyncio.run(main())
```

asyncio is a library to write concurrent code using
the async/await syntax.

asyncio is used as a foundation for multiple Python asynchronous
frameworks that provide high-performance network and web-servers,
database connection libraries, distributed task queues, etc.

asyncio is often a perfect fit for I/O-bound and high-level
structured network code.

See also

A conceptual overview of asyncio

Explanation of the fundamentals of asyncio.

asyncio provides a set of high-level APIs to:

- run Python coroutines concurrently and
have full control over their execution;

- perform network IO and IPC;

- control subprocesses;

## More reference

Source: https://docs.python.org/3/library/asyncio-task.html#coroutines

Coroutines and `async`/`await` with execution examples.

Coroutines

Source code: Lib/asyncio/coroutines.py

Coroutines declared with the async/await syntax is the
preferred way of writing asyncio applications. For example, the following
snippet of code prints “hello”, waits 1 second,
and then prints “world”:

```python
>>> import asyncio

>>> async def main():
...     print('hello')
...     await asyncio.sleep(1)
...     print('world')

>>> asyncio.run(main())
hello
world
```

Note that simply calling a coroutine will not schedule it to
be executed:

```python
>>> main()
<coroutine object main at 0x1053bb7c8>
```

To actually run a coroutine, asyncio provides the following mechanisms:

- The `asyncio.run()` function to run the top-level
entry point “main()” function (see the above example.)

- Awaiting on a coroutine. The following snippet of code will
print “hello” after waiting for 1 second, and then print “world”
after waiting for another 2 seconds:
