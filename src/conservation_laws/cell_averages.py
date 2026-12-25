"""Compute finite volume averages of scalar initial data."""

from typing import Callable

import numpy as np
from scipy.integrate import quad

from .mesh import UniformMesh1D


def cell_averages(mesh: UniformMesh1D, u0: Callable[[float], float]) -> np.ndarray:
    """Return the average of u0 over each cell, ordered from left to right.

    SciPy's quad integrates u0 one cell at a time. The function u0 must
    accept a single spatial coordinate and return a scalar.
    """
    averages = np.empty(mesh.cells)

    for j in range(mesh.cells):
        left = mesh.interfaces[j]
        right = mesh.interfaces[j + 1]

        integral, _ = quad(u0, left, right)
        averages[j] = integral / mesh.dx

    return averages
