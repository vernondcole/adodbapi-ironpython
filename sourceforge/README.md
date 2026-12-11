# adodbapi

A Python DB-API 2.0 ([PEP 249](https://peps.python.org/pep-0249/)) module for Microsoft ADO,
for connecting to SQL Server, Access, MySQL, PostgreSQL and other ADO or ODBC data sources on Windows.

> **CPython users:** adodbapi is part of [pywin32](https://github.com/mhammond/pywin32).
> Install it with `pip install pywin32`. The downloads on this page are for IronPython only,
> and they stop with an error message on CPython.

## Which adodbapi?

| Package | Versions | For |
|---|---|---|
| `adodbapi` (this project, also on [PyPI](https://pypi.org/project/adodbapi/)) | 2.6.x | IronPython 3, using ADO through COM |
| [pywin32](https://github.com/mhammond/pywin32/tree/main/adodbapi) | 2.7 and later | CPython |
| [`adodbapi-ironpython`](https://pypi.org/project/adodbapi-ironpython/) | 3.x | IronPython 3, using ADO.NET with OLE DB or ODBC |

## Installing on IronPython 3.4 or later

From PyPI:

```
ipy -m pip install adodbapi
```

Or from a download on this page: unpack `adodbapi-2.6.3.tar.gz`, open a command window
in the unpacked folder, and run:

```
ipy setup.py install
```

## What's new in 2.6.3

- An IronPython 3 maintenance release, based on 2.6.2, with fixes for IronPython 3.
- IronPython only: the CPython code and the Remote/Server (PyRO) modules have been removed.
- Integer parameters are sent to ADO as numbers, not as strings.
- Tested with IronPython 3.4.2 against Microsoft Access and SQL Server LocalDB.

The full release notes are in the readme inside the download.

## Source code and bug reports

- **IronPython:** source and issues at
  [github.com/vernondcole/adodbapi-ironpython](https://github.com/vernondcole/adodbapi-ironpython)
  ([report a bug](https://github.com/vernondcole/adodbapi-ironpython/issues))
- **CPython:** [pywin32 issues](https://github.com/mhammond/pywin32/issues)

The SourceForge code repository and bug tracker are no longer updated; they are kept as an archive.
Older releases remain available on this page.

## License

LGPL. See `license.txt` in the download.
