# Pathlib

Source: https://docs.python.org/3/library/pathlib.html

This local reference is generated from the official Python documentation and trimmed for pythonlings.

`pathlib.Path` represents filesystem paths with object-oriented helpers.

## Extracted reference

`pathlib` — Object-oriented filesystem paths

Added in version 3.4.

Source code: Lib/pathlib/

This module offers classes representing filesystem paths with semantics
appropriate for different operating systems. Path classes are divided
between pure paths, which provide purely computational
operations without I/O, and concrete paths, which
inherit from pure paths but also provide I/O operations.

If you’ve never used this module before or just aren’t sure which class is
right for your task, `Path` is most likely what you need. It instantiates
a concrete path for the platform the code is running on.

Pure paths are useful in some special cases; for example:

- If you want to manipulate Windows paths on a Unix machine (or vice versa).
You cannot instantiate a `WindowsPath` when running on Unix, but you
can instantiate `PureWindowsPath`.

- You want to make sure that your code only manipulates paths without actually
accessing the OS. In this case, instantiating one of the pure classes may be
useful since those simply don’t have any OS-accessing operations.

See also

PEP 428: The pathlib module – object-oriented filesystem paths.

See also

For low-level path manipulation on strings, you can also use the
`os.path` module.

Basic use

Importing the main class:

## More reference

Source: https://docs.python.org/3/library/pathlib.html#pathlib.Path.mkdir

`Path.mkdir` creates directories with parents/exist_ok options.

Path.mkdir(mode=0o777, parents=False, exist_ok=False, *, parent_mode=None)

Create a new directory at this given path. If mode is given, it is
combined with the process’s `umask` value to determine the file mode
and access flags. If the path already exists, `FileExistsError`
is raised.

If parents is true, any missing parents of this path are created
as needed; they are created with the default permissions without taking
mode into account (mimicking the POSIX `mkdir -p` command).

If parent_mode is not `None`, it is used as the mode for any
newly-created, intermediate-level directories when parents is true.
Like mode, it is combined with the process’s `umask` value.
Otherwise, intermediate directories are created with the default
permissions (also subject to the umask).

If parents is false (the default), a missing parent raises
`FileNotFoundError`.

If exist_ok is false (the default), `FileExistsError` is
raised if the target directory already exists.

If exist_ok is true, `FileExistsError` will not be raised unless the given
path already exists in the file system and is not a directory (same
behavior as the POSIX `mkdir -p` command).

Changed in version 3.5: The exist_ok parameter was added.

Added in version 3.15: The parent_mode parameter.
