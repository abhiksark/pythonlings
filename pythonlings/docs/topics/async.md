# Asyncio

Source: https://docs.python.org/3.9/library/asyncio.html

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

asyncio is often a perfect fit for IO-bound and high-level
structured network code.

asyncio provides a set of high-level APIs to:

- run Python coroutines concurrently and
have full control over their execution;

- perform network IO and IPC;

- control subprocesses;

- distribute tasks via queues;

- synchronize concurrent code;

Additionally, there are low-level APIs for
library and framework developers to:

## More reference

Source: https://docs.python.org/3.9/library/asyncio-task.html#coroutines

Coroutines and `async`/`await` with execution examples.

Coroutines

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

To actually run a coroutine, asyncio provides three main mechanisms:

- The `asyncio.run()` function to run the top-level
entry point “main()” function (see the above example.)

- Awaiting on a coroutine. The following snippet of code will
print “hello” after waiting for 1 second, and then print “world”
after waiting for another 2 seconds:

```python
import asyncio
import time

async def say_after(delay, what):
    await asyncio.sleep(delay)
    print(what)

async def main():
    print(f"started at {time.strftime('%X')}")

    await say_after(1, 'hello')
    await say_after(2, 'world')

    print(f"finished at {time.strftime('%X')}")

asyncio.run(main())
```
