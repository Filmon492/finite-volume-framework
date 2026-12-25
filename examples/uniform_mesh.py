"""Print the cell geometry for a four-cell finite volume mesh."""

from conservation_laws import UniformMesh1D


def main():
    mesh = UniformMesh1D(a=-2, b=2, cells=4)
    print(f"Cell width = {mesh.dx}")
    print("Cell    Left  Center   Right")
    for j, center in enumerate(mesh.centers):
        left = mesh.interfaces[j]
        right = mesh.interfaces[j + 1]
        print(f"{j:4} {left:7.2f} {center:7.2f} {right:7.2f}")


if __name__ == "__main__":
    main()
