"""Configure this in order to run the testcases."""

import os
import shutil
import sys
import tempfile


def maketemp():
    temphome = tempfile.gettempdir()
    tempdir = os.path.join(temphome, "adodbapi_test")
    try:
        os.mkdir(tempdir)
    except:
        pass
    return tempdir


def cleanup(testfolder, mdb_name):
    try:
        os.unlink(os.path.join(testfolder, mdb_name))
    except:
        pass  # mdb database not present
    try:
        shutil.rmtree(testfolder)
        print("   cleaned up folder", testfolder)
    except:
        pass  # test package not present


_root_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir)


def find_ado_path():
    return os.path.normpath(_root_path)


# make a new package directory for the test copy of ado
def makeadopackage(testfolder):
    adoPath = os.path.normpath(os.path.join(_root_path, "adodbapi"))
    adoName = os.path.join(adoPath, "adodbapi.py")
    if os.path.exists(adoName):
        newpackage = os.path.join(testfolder, "adodbapi")
        try:
            os.makedirs(newpackage)
        except OSError:
            print(
                "*Note: temporary adodbapi package already exists: may be two versions running?"
            )
        for f in os.listdir(adoPath):
            if f.endswith(".py"):
                shutil.copy(os.path.join(adoPath, f), newpackage)
        return testfolder
    else:
        raise OSError("Cannot find source of adodbapi to test.")


def makelocaldb(server, database):
    """Create the database on a SQL Server LocalDB instance if it does not exist yet."""
    import adodbapi

    conn = adodbapi.connect(
        f"Provider=MSOLEDBSQL;Data Source={server};Integrated Security=SSPI;Initial Catalog=master",
        autocommit=True,  # CREATE DATABASE cannot run inside a transaction
    )
    try:
        crsr = conn.cursor()
        crsr.execute("SELECT DB_ID(?)", [database])
        row = crsr.fetchone()
        if row is None or row[0] is None:
            print(f"    ...Creating database {database} on {server}")
            quoted = database.replace("]", "]]")
            crsr.execute(f"CREATE DATABASE [{quoted}]")
    finally:
        conn.close()


def makemdb(testfolder, mdb_name):
    # following setup code borrowed from pywin32 odbc test suite
    # kindly contributed by Frank Millman.
    import os

    _accessdatasource = os.path.join(testfolder, mdb_name)
    if os.path.isfile(_accessdatasource):
        print("using JET database=", _accessdatasource)
    else:
        # Create a brand-new database - what is the story with these?
        dbe = None
        for suffix in (".36", ".35", ".30"):
            try:
                if sys.implementation.name == "ironpython":
                    # DAO through .NET COM interop
                    from System import Activator, Type

                    dbe = Activator.CreateInstance(
                        Type.GetTypeFromProgID("DAO.DBEngine" + suffix)
                    )
                else:
                    from win32com.client.gencache import EnsureDispatch

                    dbe = EnsureDispatch("DAO.DBEngine" + suffix)
                break
            except:
                pass
        if dbe:
            print("    ...Creating ACCESS db at " + _accessdatasource)
            if sys.implementation.name == "ironpython":
                newdb = dbe.CreateDatabase(
                    _accessdatasource,
                    ";LANGID=0x0409;CP=1252;COUNTRY=0",  # dbLangGeneral
                )
            else:
                from win32com.client import constants

                workspace = dbe.Workspaces(0)
                newdb = workspace.CreateDatabase(
                    _accessdatasource, constants.dbLangGeneral, constants.dbVersion40
                )
            newdb.Close()
        else:
            print("    ...copying test ACCESS db to " + _accessdatasource)
            mdbName = os.path.abspath(
                os.path.join(os.path.dirname(__file__), "..", "examples", "test.mdb")
            )
            import shutil

            shutil.copy(mdbName, _accessdatasource)

    return _accessdatasource
