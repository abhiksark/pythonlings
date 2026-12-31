# Collections

Source: https://docs.python.org/3.9/library/collections.html

This local reference is generated from the official Python documentation and trimmed for pythonlings.

`collections` provides specialized containers beyond the built-in list, dict, set, and tuple.

## Extracted reference

`collections` — Container datatypes

Source code: Lib/collections/__init__.py

This module implements specialized container datatypes providing alternatives to
Python’s general purpose built-in containers, `dict`, `list`,
`set`, and `tuple`.

`namedtuple()`

factory function for creating tuple subclasses with named fields

`deque`

list-like container with fast appends and pops on either end

`ChainMap`

dict-like class for creating a single view of multiple mappings

`Counter`

dict subclass for counting hashable objects

`OrderedDict`

dict subclass that remembers the order entries were added

`defaultdict`

dict subclass that calls a factory function to supply missing values

`UserDict`

wrapper around dictionary objects for easier dict subclassing

`UserList`

wrapper around list objects for easier list subclassing

## More reference

Source: https://docs.python.org/3.9/library/collections.html#collections.Counter

`Counter` tallies hashable objects and finds the most common ones.

class `collections.Counter`([iterable-or-mapping])

A `Counter` is a `dict` subclass for counting hashable objects.
It is a collection where elements are stored as dictionary keys
and their counts are stored as dictionary values. Counts are allowed to be
any integer value including zero or negative counts. The `Counter`
class is similar to bags or multisets in other languages.

Elements are counted from an iterable or initialized from another
mapping (or counter):

```python
>>> c = Counter()                           # a new, empty counter
>>> c = Counter('gallahad')                 # a new counter from an iterable
>>> c = Counter({'red': 4, 'blue': 2})      # a new counter from a mapping
>>> c = Counter(cats=4, dogs=8)             # a new counter from keyword args
```

Counter objects have a dictionary interface except that they return a zero
count for missing items instead of raising a `KeyError`:

```python
>>> c = Counter(['eggs', 'ham'])
>>> c['bacon']                              # count of a missing element is zero
0
```

Setting a count to zero does not remove an element from a counter.
Use `del` to remove it entirely:

```python
>>> c['sausage'] = 0                        # counter entry with a zero count
>>> del c['sausage']                        # del actually removes the entry
```

New in version 3.1.

Changed in version 3.7: As a `dict` subclass, `Counter`
Inherited the capability to remember insertion order. Math operations
on Counter objects also preserve order. Results are ordered
