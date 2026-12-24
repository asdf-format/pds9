# Licensed under a 3-clause BSD style license - see LICENSE.rst

import pytest

from pds9 import plugin

# ruff: noqa: S101

good_internal_paths = [
    ("roman", [("a", "roman")]),
    ("roman.data", [("a", "roman"), ("a", "data")]),
    ("roman[33]", [("a", "roman"), ("i", 33)]),
    ("[33]", [("i", 33)]),  # This case is not currently supported by asdf
    ("roman.meta.legions", [("a", "roman"), ("a", "meta"), ("a", "legions")]),
    (
        "roman.meta.legions[3]",
        [("a", "roman"), ("a", "meta"), ("a", "legions"), ("i", 3)],
    ),
    ("roman.images[3]", [("a", "roman"), ("a", "images"), ("i", 3)]),
    (
        "greek.images[7].data[2].meta",
        [
            ("a", "greek"),
            ("a", "images"),
            ("i", 7),
            ("a", "data"),
            ("i", 2),
            ("a", "meta"),
        ],
    ),
    (
        "greek.sparta.wars.thermopylae.warriors[243].name.last",
        [
            ("a", "greek"),
            ("a", "sparta"),
            ("a", "wars"),
            ("a", "thermopylae"),
            ("a", "warriors"),
            ("i", 243),
            ("a", "name"),
            ("a", "last"),
        ],
    ),
]

unacceptable_chars = list("~!@#$%^&*()-+={}|:;?<>`,/\\")

bad_internal_paths = [
    "roman$.data",
    "roman.meta.legions[Varus]",
    "roman.meta.legions[3]xxx",
]


@pytest.mark.parametrize(("ipath", "apath"), good_internal_paths)
def test_good_internal_path(ipath, apath):
    fullpath = "generic.asdf:" + ipath
    fn, alist = plugin.parse_filename(fullpath)
    assert fn == "generic.asdf"
    assert alist == apath


@pytest.mark.parametrize("badchar", unacceptable_chars)
def test_bad_internal_path_chars(badchar):
    fpath = "generic.asdf:roman.data" + badchar
    with pytest.raises(plugin.AsdfFilePathError):
        fn, alist = plugin.parse_filename(fpath)


@pytest.mark.parametrize("ipath", bad_internal_paths)
def test_bad_internal_path(ipath):
    fullpath = "generic.asdf:" + ipath
    with pytest.raises(plugin.AsdfFilePathError):
        fn, alist = plugin.parse_filename(fullpath)
