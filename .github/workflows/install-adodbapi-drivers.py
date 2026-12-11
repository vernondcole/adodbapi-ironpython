"""Installs the database drivers the adodbapi tests need for a 32- or 64-bit IronPython,
beyond those Chocolatey provides (MSOLEDBSQL and psqlODBC).

Usage: python install-adodbapi-drivers.py 32|64  (the bitness of the IronPython under test:
ipy32.exe or ipy.exe; the CPython running this script may differ). Adapted from pywin32's
.github/workflows/install-adodbapi-drivers.py.

64-bit Python: the Access Database Engine 2016 redistributable (the ACE OLE DB provider),
    downloaded directly because the Chocolatey package's link is dead. The registered provider
    name is exported to later workflow steps as ADODBAPI_ACCESS_PROVIDER. Also MySQL
    Connector/ODBC 8.0.33, the newest 64-bit 8.0 build in MySQL's archive: with Connector/ODBC
    26.10, IronPython exited intermittently in the MySQL tests of adodbapi 3.0 (ADO.NET calls the
    driver directly), and Chocolatey's mysql.odbc 8.0.33 package points at a dead link.
32-bit Python: Access uses Microsoft.Jet.OLEDB.4.0, which ships with Windows. MySQL Connector/ODBC
    8.0 is the last series with a 32-bit build; Chocolatey's mysql.odbc package is 64-bit only.
"""

from __future__ import annotations

import hashlib
import os
import subprocess
import sys
import winreg
from pathlib import Path
from urllib.request import urlretrieve

ACE_URL = "https://download.microsoft.com/download/3/5/C/35C84C36-661A-44E6-9324-8786B8DBE231/accessdatabaseengine_X64.exe"
ACE_SHA256 = "04e96c9f1a1f7d251a88aececf1dc10ff65950392787427c00814a43308003de"
ACE_PROVIDERS = ("Microsoft.ACE.OLEDB.16.0", "Microsoft.ACE.OLEDB.12.0")

MYSQL_ODBC_32_URL = "https://cdn.mysql.com/archives/mysql-connector-odbc-8.0/mysql-connector-odbc-8.0.46-win32.msi"
MYSQL_ODBC_32_SHA256 = (
    "710bd00850a67f07ebb5249142d872468352bfdd0878277e2bf39ea0129facc0"
)
MYSQL_ODBC_64_URL = "https://cdn.mysql.com/archives/mysql-connector-odbc-8.0/mysql-connector-odbc-8.0.33-winx64.msi"
MYSQL_ODBC_64_SHA256 = (
    "3157a5e58233cdd66230bf077c18965d7d896508ee0b70e9780774cafe5d790b"
)


def download(url: str, sha256: str) -> Path:
    path = Path(os.environ.get("RUNNER_TEMP", ".")) / url.rpartition("/")[2]
    print("Downloading", url)
    urlretrieve(url, path)
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    if actual != sha256:
        raise RuntimeError(f"{path.name}: SHA-256 {actual}, expected {sha256}")
    return path


def registered_ace_provider() -> str | None:
    for provider in ACE_PROVIDERS:
        try:
            winreg.CloseKey(winreg.OpenKey(winreg.HKEY_CLASSES_ROOT, provider))
        except OSError:
            continue
        return provider
    return None


def install_ace() -> None:
    subprocess.check_call((download(ACE_URL, ACE_SHA256), "/quiet", "/norestart"))
    provider = registered_ace_provider()
    if provider is None:
        raise RuntimeError("No Microsoft.ACE.OLEDB provider is registered")
    print("Using Access provider:", provider)
    github_env = os.environ.get("GITHUB_ENV")
    if github_env:
        with open(github_env, "a", encoding="utf-8") as file:
            file.write(f"ADODBAPI_ACCESS_PROVIDER={provider}\n")


def install_mysql_odbc(url: str, sha256: str) -> None:
    msi = download(url, sha256)
    subprocess.check_call(("msiexec", "/i", msi, "/quiet", "/norestart"))


if __name__ == "__main__":
    if sys.argv[1:] not in (["32"], ["64"]):
        sys.exit("usage: install-adodbapi-drivers.py 32|64")
    if sys.argv[1] == "64":
        install_ace()
        install_mysql_odbc(MYSQL_ODBC_64_URL, MYSQL_ODBC_64_SHA256)
    else:
        install_mysql_odbc(MYSQL_ODBC_32_URL, MYSQL_ODBC_32_SHA256)
