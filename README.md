# Finite Volume Framework

[![Numerical tests](https://github.com/Filmon492/finite-volume-framework/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/Filmon492/finite-volume-framework/actions/workflows/tests.yml)

A Python framework for solving conservation laws with finite volume methods, developed by Filmon Misgane.

**In development.** The first component, [UniformMesh1D](src/conservation_laws/mesh.py), partitions a spatial interval into cells. You can inspect the geometry, run the tests, and verify what happens when the mesh is refined. Cell averages come next. The framework does not yet evolve a solution in time.

## Try it locally

Use Python 3.9 or newer. From a macOS or Linux terminal, run

```bash
git clone https://github.com/Filmon492/finite-volume-framework.git
cd finite-volume-framework
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e '.[test]'
python examples/uniform_mesh.py
python -m pytest -q
```

## How the mesh works

A finite volume method stores an average over each cell. To compute that average, we need the left and right interfaces. Four cells sharing their boundaries require five interfaces.

```python
from conservation_laws import UniformMesh1D

mesh = UniformMesh1D(a=-2, b=2, cells=4)
print(mesh.dx)          # 1.0
print(mesh.interfaces)  # [-2. -1.  0.  1.  2.]
print(mesh.centers)     # [-1.5 -0.5  0.5  1.5]
```

For cell $j$, the width is $\Delta x=(b-a)/K$ and the center is $x_j=a+(j+1/2)\Delta x$. Doubling the cell count turns every old center into a new interface. The [mesh tests](tests/test_mesh.py) check this property, including on an asymmetric interval.

## Development roadmap

| Stage | What will demonstrate that it works? | Status |
| --- | --- | --- |
| Uniform 1D mesh | Refinement preserves the original interfaces | Implemented |
| Cell averages and initialization | Recover analytic averages and preserve total mass | Next |
| Local conservation laws | Advect a periodic profile and measure conservation and convergence | Planned |
| Nonlocal conservation laws | Reproduce a traffic-flow benchmark from the thesis | Planned |

[Open issues](https://github.com/Filmon492/finite-volume-framework/issues) · [Pull requests](https://github.com/Filmon492/finite-volume-framework/pulls) · [Development workflow](CONTRIBUTING.md)

## Research background

This project grew out of my [MAT5960 master's research at the University of Oslo](https://github.com/Filmon492/MAT5960) on nonlocal traffic flow. The thesis compared numerical schemes for a specific model. Here I am separating the mesh, initialization, and numerical methods so that different equations can share them.
