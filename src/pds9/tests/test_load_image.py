# Licensed under a 3-clause BSD style license - see LICENSE.rst

import tempfile

import asdf
import numpy as np
import pytest

from pds9 import plugin

# ruff: noqa: S101


def make_test_trees():
    """
    Create tree examples to be used when creating asdf files for testing image access
    Locations based on parsing test set of image locations.

    Images are kept small to minimize memory and disk space usage and are filled
    with a constant value.

    returns a list of tuples" (tree, expected pixel values in extracted image)
    """
    baseimage = np.zeros((100, 100))
    trees = []

    impaths = ["roman.data", "roman[33]", "roman[1].image", "roman.images[3]"]

    trees.append({"roman": {"data": baseimage + 1}})
    trees.append({"roman": [1] * 33 + [baseimage + 3] + [2] * 5})
    trees.append(
        {
            "roman": [
                {"name": "Bozo", "image": baseimage + 1},
                {"name": "Krusty", "image": baseimage + 4},
            ]
        }
    )
    trees.append(
        {
            "roman": {
                "images": [baseimage + 4, baseimage + 5, baseimage + 6, baseimage + 7]
            }
        }
    )
    return list(zip(trees, impaths, [1, 3, 4, 7], strict=True))


good_image_paths = make_test_trees()


@pytest.mark.parametrize(("tree", "impath", "image_value"), good_image_paths)
def test_load_images(tree, impath, image_value):
    with tempfile.NamedTemporaryFile(suffix=".asdf") as f:
        af = asdf.AsdfFile(tree)
        af.write_to(f)
        fname = f.name
        fpath = f"{fname}:{impath}"
        im, wcs = plugin.get_asdf_image(f"{fpath}")
        assert im[0, 0] == image_value

