"""Geometry and compatibility checks for the spatial mesh."""

import numpy as np
import pytest
from numpy.testing import assert_allclose

from conservation_laws import UniformMesh1D


@pytest.mark.parametrize("a,b,n", [(-2, 2, 16), (1, 4, 1), (-0.4, 1.7, 13)])
def test_uniform_partition(a, b, n):
    mesh = UniformMesh1D(a=a, b=b, cells=n)
    edges = mesh.interfaces
    assert edges.shape == (n + 1,)
    assert mesh.centers.shape == (n,)
    assert (edges[0], edges[-1]) == (a, b)
    assert mesh.dx == pytest.approx((b - a) / n)
    assert_allclose(np.diff(edges), mesh.dx)
    assert_allclose(mesh.centers, (edges[:-1] + edges[1:]) / 2, atol=1e-15)
    assert not edges.flags.writeable
    assert not mesh.centers.flags.writeable


def test_four_cell_example():
    mesh = UniformMesh1D(a=-2, b=2, cells=4)
    assert mesh.dx == 1
    assert_allclose(mesh.interfaces, [-2, -1, 0, 1, 2])
    assert_allclose(mesh.centers, [-1.5, -0.5, 0.5, 1.5])


def test_refinement_preserves_coarse_interfaces():
    coarse = UniformMesh1D(a=-1, b=2, cells=5)
    fine = UniformMesh1D(a=-1, b=2, cells=10)
    assert_allclose(fine.interfaces[::2], coarse.interfaces)
    assert_allclose(fine.interfaces[1::2], coarse.centers)


@pytest.mark.parametrize("a,b", [(1, 1), (3, 2), (0, np.inf), (np.nan, 1),
                                 (1, np.nextafter(1.0, 2.0))])
def test_invalid_interval(a, b):
    with pytest.raises(ValueError):
        UniformMesh1D(a, b, 1)


@pytest.mark.parametrize("cells,error", [(0, ValueError), (-1, ValueError),
                                         (1.5, TypeError), (True, TypeError)])
def test_invalid_cell_count(cells, error):
    with pytest.raises(error):
        UniformMesh1D(0, 1, cells)
