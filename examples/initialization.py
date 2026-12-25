"""Initialize two cells with u0(x) = x² and check the total mass."""

from conservation_laws import UniformMesh1D, cell_averages


def u0(x):
    return x**2


if __name__ == "__main__":
    mesh = UniformMesh1D(a=0, b=2, cells=2)
    averages = cell_averages(mesh, u0)
    print("Cell averages:", averages)
    print("Total mass:", mesh.dx * averages.sum())
    print("Exact mass:", 8 / 3)
