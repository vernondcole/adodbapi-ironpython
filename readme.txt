Project
-------
adodbapi

A Python DB-API 2.0 (PEP-249) module that makes it easy to use Microsoft ADO 
for connecting with databases and other data sources
using IronPython 3.

It works with either kind of connection: an OLE DB provider, using the same
"Provider=..." connection strings as ADO, or an ODBC driver ("Driver=..." or "DSN=...").

This release (adodbapi-ironpython) runs only on IronPython. On CPython, adodbapi is
included in pywin32: install it with "pip install pywin32".

Home page: <http://sourceforge.net/projects/adodbapi>

Features:
* 100% DB-API 2.0 (PEP-249) compliant (including most extensions and recommendations).
* Includes pyunit testcases that describe how to use the module.  
* Fully implemented in Python. -- runs in IronPython 3.4+
* Licensed under the LGPL license, which means that it can be used freely even in commercial programs subject to certain restrictions. 
* The user can choose between paramstyles: 'qmark' 'named' 'format' 'pyformat' 'dynamic'
* Supports data retrieval by column name e.g.:
  for row in myCurser.execute("select name,age from students"):
     print("Student", row.name, "is", row.age, "years old.")
* Supports user-definable system-to-Python data conversion functions (selected by ADO data type, or by column)

Prerequisites:
* IronPython 3.4 or higher, on Windows.

Installation:
* (C-Python on Windows): Install pywin32 ("pip install pywin32") which includes adodbapi.
* (IronPython on Windows): Download adodbapi from http://sf.net/projects/adodbapi.  Unpack the zip.
     Open a command window as an administrator. CD to the folder containing the unzipped files.
     Run "setup.py install" using the IronPython of your choice.

NOTE: ...........
If you do not like the new default operation of returning Numeric columns as decimal.Decimal,
you can select other options by the user defined conversion feature. 
Try:
        adodbapi.apibase.variantConversions[adodbapi.ado_consts.adNumeric] = adodbapi.apibase.cvtString
or:
        adodbapi.apibase.variantConversions[adodbapi.ado_consts.adNumeric] = adodbapi.apibase.cvtFloat
or:
        adodbapi.apibase.variantConversions[adodbapi.ado_consts.adNumeric] = write_your_own_convertion_function
		............
notes for 3.0:
    adodbapi now uses ADO.NET (System.Data) instead of ADO through COM.
    It works with either OLE DB providers or ODBC drivers, chosen by the connection string:
      existing ADO connection strings ("Provider=...") keep working through
      System.Data.OleDb, and ODBC connection strings ("Driver=...", "DSN=...") go straight to
      System.Data.Odbc, with no ADO bridge in between. Both are tested with SQL Server
      and Access; the test suite's "--odbc" option runs the same tests through ODBC.
    Bug fixes from the old SourceForge tracker (https://sourceforge.net/p/adodbapi/bugs/):
      #15 dates before 1899-12-30 lost their time of day; #17 datetime parameters with a
      sub-second part (full precision for SQL Server over OLE DB, milliseconds for Access over
      OLE DB and for SQL Server over ODBC; the Access ODBC driver keeps whole seconds);
      #21 datetime2 values were read with only milliseconds; #23 callproc on a missing
      procedure hid the server's error; #25 autocommit = False did not begin a transaction;
      #27 an empty string parameter was stored as a single space.
    OLE DB connection strings ("Provider=...") use System.Data.OleDb. ODBC connection strings
      ("Driver=...", "DSN=...", or "Provider=MSDASQL;...") use System.Data.Odbc; the
      "Provider=MSDASQL" part is removed, because ADO.NET does not support that provider.
    Result sets are read completely when a query executes, as ADO client-side cursors did:
      rowcount is exact, many cursors can be open on one connection, and nextset() works.
    Changed: connection.connector is the OleDbConnection or OdbcConnection, cursor.rs is the
      current result set (not an ADO Recordset), and cursor.cmd is the ADO.NET command.
    Changed: the "mode" connect keyword and defaultCursorLocation no longer do anything.
    Changed: description's display_size is None.
    Changed: uniqueidentifier (GUID) columns are returned as strings like "{71A4F49E-...}", as with ADO.
    Test suite: the MS-SQL tests now use the "adotest" database on this computer's SQL Server LocalDB,
      (localdb)\MSSQLLocalDB, with Windows security, and create the database if needed.
      They run by default when LocalDB is installed; "--nomssql" turns them off.
      test_adodbapi_dbapi20.py uses it too.
    Test suite: "--odbc" runs the Access and MS-SQL tests through ODBC drivers.
notes for 2.6.3:
    IronPython maintenance release, based on 2.6.2. IronPython support was removed from the
    copy of adodbapi in pywin32 (https://github.com/mhammond/pywin32/tree/main/adodbapi).
    Fixed: the 'getenv' connection string macro failed because 'os' was not imported.
    Fixed: setup.py could not read a double-quoted __version__.
    IronPython only: the CPython (pywin32) code, the Remote/Server (PyRO) modules and mxDateTime
      support have been removed. Installing or importing on CPython stops with a message to
      install pywin32 instead.
    Integer parameters are now sent to ADO as numbers (Int32 or Int64), not as strings.
    Removed schema_table.py, which had not worked; use Connection.get_table_names().
    Fixed for IronPython 3: it reports sys.platform as 'win32', not 'cli', so IronPython was not detected.
    Fixed for IronPython 3: Command.Execute() needs Reference[object] for the rows-affected count.
    Fixed for IronPython 3: binary parameters are passed as a .NET byte array,
      and float subclasses as plain floats.
    Tested with IronPython 3.4.2: adodbapitest.py, 64 tests passing against an Access database.
notes for 2.6.2:
    The definitive source has been moved to https://github.com/mhammond/pywin32/tree/master/adodbapi.
    Remote has proven too hard to configure and test with Pyro4. I am moving it to unsupported status
    until I can change to a different connection method.
whats new in version 2.6
   A cursor.prepare() method and support for prepared SQL statements.
   Lots of refactoring, especially of the Remote and Server modules (still to be treated as Beta code).
   The quick start document 'quick_reference.odt' will export as a nice-looking pdf.
   Added paramstyles 'pyformat' and 'dynamic'. If your 'paramstyle' is 'named' you _must_ pass a dictionary of
      parameters to your .execute() method. If your 'paramstyle' is 'format' 'pyformat' or 'dynamic', you _may_
      pass a dictionary of parameters -- provided your SQL operation string is formatted correctly.

whats new in version 2.5
   Remote module: (works on Linux!) allows a Windows computer to serve ADO databases via PyRO
   Server module: PyRO server for ADO.  Run using a command like= C:>python -m adodbapi.server
   (server has simple connection string macros: is64bit, getuser, sql_provider, auto_security)
   Brief documentation included.  See adodbapi/examples folder adodbapi.rtf
   New connection method conn.get_table_names() --> list of names of tables in database

   Vastly refactored. Data conversion things have been moved to the new adodbapi.apibase module.
   Many former module-level attributes are now class attributes. (Should be more thread-safe)
   Connection objects are now context managers for transactions and will commit or rollback.
   Cursor objects are context managers and will automatically close themselves.
   Autocommit can be switched on and off.
   Keyword and positional arguments on the connect() method work as documented in PEP 249.
   Keyword arguments from the connect call can be formatted into the connection string.
   New keyword arguments defined, such as: autocommit, paramstyle, remote_proxy, remote_port.
  *** Breaking change: variantConversion lookups are simplified: the following will raise KeyError:
         oldconverter=adodbapi.variantConversions[adodbapi.adoStringTypes]
      Refactor as: oldconverter=adodbapi.variantConversions[adodbapi.adoStringTypes[0]]

License
-------
LGPL, see http://www.opensource.org/licenses/lgpl-license.php

Documentation
-------------

Look at adodbapi/quick_reference.md
http://www.python.org/topics/database/DatabaseAPI-2.0.html
read the examples in adodbapi/examples
and look at the test cases in adodbapi/test directory.

Mailing lists
-------------
The adodbapi mailing lists have been deactivated. Submit comments to the 
pywin32 or IronPython mailing lists.
  -- the bug tracker on sourceforge.net/projects/adodbapi may be checked, (infrequently).
  -- please use: https://github.com/mhammond/pywin32/issues
