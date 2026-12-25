# Finite Volume Framework

[![Numerical tests](https://github.com/Filmon492/finite-volume-framework/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/Filmon492/finite-volume-framework/actions/workflows/tests.yml)

A Python framework for solving conservation laws with finite volume methods, developed by Filmon Misgane.

**In development.** Build a [uniform 1D mesh](src/conservation_laws/mesh.py) and [initialize its cell averages](src/conservation_laws/cell_averages.py) from a scalar function. Time evolution for local conservation laws is the next stage.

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
python examples/initialization.py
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

## Initialize a scalar field

For each cell, `cell_averages` uses `scipy.integrate.quad` to integrate the initial condition and divides the result by the cell width.

$$U_j^0 = \frac{1}{\Delta x}\int_{x_{j-1/2}}^{x_{j+1/2}} u_0(x)\,dx$$

```python
from conservation_laws import UniformMesh1D, cell_averages

mesh = UniformMesh1D(a=0, b=2, cells=2)

def u0(x):
    return x**2

averages = cell_averages(mesh, u0)
```

The first cell spans $[0,1]$. Its average is $1/3$, while the value at its center is $1/4$. The second average is $7/3$. The [initialization example](examples/initialization.py) compares the total mass with the exact integral $8/3$.

## Development roadmap

| Stage | What will demonstrate that it works? | Status |
| --- | --- | --- |
| Uniform 1D mesh | Refinement preserves the original interfaces | Implemented |
| Cell averages and initialization | Recover analytic averages and preserve total mass | Implemented |
| Local conservation laws | Advect a periodic profile and measure conservation and convergence | Next |
| Nonlocal conservation laws | Reproduce a traffic-flow benchmark from the thesis | Planned |

[Open issues](https://github.com/Filmon492/finite-volume-framework/issues) · [Pull requests](https://github.com/Filmon492/finite-volume-framework/pulls) · [Development workflow](CONTRIBUTING.md)

## Research background

This project grew out of my [MAT5960 master's research at the University of Oslo](https://github.com/Filmon492/MAT5960) on nonlocal traffic flow. The thesis compared numerical schemes for a specific model. Here I am separating the mesh, initialization, and numerical methods so that different equations can share them.
