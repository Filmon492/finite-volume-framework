"""Initialize a road with peak traffic density at its midpoint."""

from conservation_laws import UniformMesh1D, cell_averages


def rho0(x):
    """Normalized density on [0, 1], from empty (0) to jammed (1)."""
    return 4 * x * (1 - x)


if __name__ == "__main__":
    mesh = UniformMesh1D(a=0, b=1, cells=4)
    averages = cell_averages(mesh, rho0)
    print("Average traffic density per cell:", averages)
    print("Integrated density:", mesh.dx * averages.sum())
    print("Exact integral:", 2 / 3)
