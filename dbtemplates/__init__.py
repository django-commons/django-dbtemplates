import os

__all__ = ["VERSION"]

# Support suffixing the version with a dev segment.
# This allows for building dev distributions to test
# the release process.
# See .github/workflows/test_release.yml
__version__ = VERSION = "5.0.0" + os.environ.get("DBTEMPLATES_VERSION_DEV", "")
