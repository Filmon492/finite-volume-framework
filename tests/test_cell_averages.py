"""Compare numerical cell averages with integrals known analytically."""

from numpy.testing import assert_allclose

from conservation_laws import UniformMesh1D, cell_averages

# These simple integrals are exact up to floating-point roundoff.
ATOL = 1e-12


def test_constant_on_nonunit_cells():
    mesh = UniformMesh1D(a=-1, b=2, cells=7)
    averages = cell_averages(mesh, lambda x: 0.37)

    assert averages.shape == (mesh.cells,)
    assert_allclose(averages, 0.37, rtol=0, atol=ATOL)


def test_quadratic_averages_and_total_mass():
    mesh = UniformMesh1D(a=0, b=2, cells=2)
    averages = cell_averages(mesh, lambda x: x**2)

    assert_allclose(averages, [1 / 3, 7 / 3], rtol=0, atol=ATOL)
    assert_allclose(mesh.dx * averages.sum(), 8 / 3, rtol=0, atol=ATOL)


def test_jump_inside_a_cell():
    mesh = UniformMesh1D(a=0, b=1, cells=2)

    def step(x):
        return 1.0 if x < 0.25 else 0.0

    # The step fills half of the first cell and none of the second.
    assert_allclose(cell_averages(mesh, step), [0.5, 0], rtol=0, atol=ATOL)


def test_normalized_traffic_density():
    mesh = UniformMesh1D(a=0, b=1, cells=4)

    def rho0(x):
        return 4 * x * (1 - x)

    averages = cell_averages(mesh, rho0)
    assert all(0 <= density <= 1 for density in averages)
    assert_allclose(averages, [5 / 12, 11 / 12, 11 / 12, 5 / 12], rtol=0, atol=ATOL)
    assert_allclose(mesh.dx * averages.sum(), 2 / 3, rtol=0, atol=ATOL)
