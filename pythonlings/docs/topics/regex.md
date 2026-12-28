# Regular Expressions

Source: https://docs.python.org/3.9/library/re.html

This local reference is generated from the official Python documentation and trimmed for pythonlings.

The `re` module searches, matches, and transforms text using regular expressions.

## Extracted reference

`re` — Regular expression operations

Source code: Lib/re.py

This module provides regular expression matching operations similar to
those found in Perl.

Both patterns and strings to be searched can be Unicode strings (`str`)
as well as 8-bit strings (`bytes`).
However, Unicode strings and 8-bit strings cannot be mixed:
that is, you cannot match a Unicode string with a byte pattern or
vice-versa; similarly, when asking for a substitution, the replacement
string must be of the same type as both the pattern and the search string.

Regular expressions use the backslash character (`'\'`) to indicate
special forms or to allow special characters to be used without invoking
their special meaning. This collides with Python’s usage of the same
character for the same purpose in string literals; for example, to match
a literal backslash, one might have to write `'\\\\'` as the pattern
string, because the regular expression must be `\\`, and each
backslash must be expressed as `\\` inside a regular Python string
literal. Also, please note that any invalid escape sequences in Python’s
usage of the backslash in string literals now generate a `DeprecationWarning`
and in the future this will become a `SyntaxError`. This behaviour
will happen even if it is a valid escape sequence for a regular expression.

The solution is to use Python’s raw string notation for regular expression
patterns; backslashes are not handled in any special way in a string literal
prefixed with `'r'`. So `r"\n"` is a two-character string containing
`'\'` and `'n'`, while `"\n"` is a one-character string containing a
newline. Usually patterns will be expressed in Python code using this raw
string notation.

It is important to note that most regular expression operations are available as
module-level functions and methods on
compiled regular expressions. The functions are shortcuts
that don’t require you to compile a regex object first, but miss some
fine-tuning parameters.

See also

## More reference

Source: https://docs.python.org/3.9/howto/regex.html#search-and-replace

Practical search-and-replace patterns from the regex HOWTO.

Search and Replace

Another common task is to find all the matches for a pattern, and replace them
with a different string. The `sub()` method takes a replacement value,
which can be either a string or a function, and the string to be processed.

`.sub`(replacement, string[, count=0])

Returns the string obtained by replacing the leftmost non-overlapping
occurrences of the RE in string by the replacement replacement. If the
pattern isn’t found, string is returned unchanged.

The optional argument count is the maximum number of pattern occurrences to be
replaced; count must be a non-negative integer. The default value of 0 means
to replace all occurrences.

Here’s a simple example of using the `sub()` method. It replaces colour
names with the word `colour`:

```python
>>> p = re.compile('(blue|white|red)')
>>> p.sub('colour', 'blue socks and red shoes')
'colour socks and colour shoes'
>>> p.sub('colour', 'blue socks and red shoes', count=1)
'colour socks and red shoes'
```

The `subn()` method does the same work, but returns a 2-tuple containing the
new string value and the number of replacements that were performed:

```python
>>> p = re.compile('(blue|white|red)')
>>> p.subn('colour', 'blue socks and red shoes')
('colour socks and colour shoes', 2)
>>> p.subn('colour', 'no colours at all')
('no colours at all', 0)
```

Empty matches are replaced only when they’re not adjacent to a previous empty match.
