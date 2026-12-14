from importlib.metadata import version

import ordinalcorr


def test_version_matches_package_metadata():
    assert ordinalcorr.__version__ == version("ordinalcorr")
