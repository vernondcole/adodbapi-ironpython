"""adodbapi -- a pure Python PEP 249 DB-API package using Microsoft ADO

This release (adodbapi-ironpython) runs only on IronPython 3.
On CPython, use the adodbapi that is included in pywin32.
"""

import sys

if getattr(getattr(sys, "implementation", None), "name", "") != "ironpython":
    sys.exit(
        "This adodbapi package (adodbapi-ironpython) runs only on IronPython 3.\n"
        "On CPython, use the adodbapi that is included in pywin32:  pip install pywin32"
    )

CLASSIFIERS = """\
Development Status :: 5 - Production/Stable
Intended Audience :: Developers
License :: OSI Approved :: GNU Library or Lesser General Public License (LGPL)
Operating System :: Microsoft :: Windows
Programming Language :: Python
Programming Language :: Python :: 3
Programming Language :: Python :: Implementation :: IronPython
Programming Language :: SQL
Topic :: Software Development
Topic :: Software Development :: Libraries :: Python Modules
Topic :: Database
"""

NAME = "adodbapi-ironpython"
MAINTAINER = "Vernon Cole"
MAINTAINER_EMAIL = "vernondcole@gmail.com"
DESCRIPTION = (
    """PEP 249 DB-API for IronPython 3 over ADO.NET, using OLE DB or ODBC (CPython: use pywin32)."""
)
URL = "http://sourceforge.net/projects/adodbapi"
LICENSE = "LGPL"
CLASSIFIERS = filter(None, CLASSIFIERS.split("\n"))
AUTHOR = "Henrik Ekelund, Vernon Cole, et.al."
AUTHOR_EMAIL = "vernondcole@gmail.com"
PLATFORMS = ["Windows"]

VERSION = None  # in case searching for version fails
a = open("adodbapi.py")  # find the version string in the source code
for line in a:
    if "__version__" in line:
        VERSION = line.split("=", 1)[1].strip().strip("\"'")  # either quote style
        print('adodbapi version="%s"' % VERSION)
        break
a.close()


def setup_package():
    from distutils.command.build_py import build_py
    from distutils.core import setup

    setup(
        cmdclass={"build_py": build_py},
        name=NAME,
        maintainer=MAINTAINER,
        maintainer_email=MAINTAINER_EMAIL,
        description=DESCRIPTION,
        url=URL,
        keywords="database ado odbc dbapi db-api Microsoft SQL",
        ##        download_url=DOWNLOAD_URL,
        long_description=open("README.txt").read(),
        license=LICENSE,
        classifiers=CLASSIFIERS,
        author=AUTHOR,
        author_email=AUTHOR_EMAIL,
        platforms=PLATFORMS,
        version=VERSION,
        package_dir={"adodbapi": ""},
        packages=["adodbapi"],
    )
    return


if __name__ == "__main__":
    setup_package()
