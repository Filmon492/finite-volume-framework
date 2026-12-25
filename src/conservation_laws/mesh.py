"""Spatial meshes for finite volume methods."""

from dataclasses import dataclass, field
from math import isfinite
from numbers import Integral, Real

import numpy as np


@dataclass(frozen=True)
class UniformMesh1D:
    """Divide [a, b] into equal cells without ghost cells.

    Cell j lies between interfaces[j] and interfaces[j + 1].
    For example, UniformMesh1D(a=0, b=2, cells=2) has interfaces
    [0, 1, 2] and centers [0.5, 1.5].
    """

    a: float
    b: float
    cells: int

    # Geometry is computed from the three inputs above.
    dx: float = field(init=False)
    interfaces: np.ndarray = field(init=False, repr=False, compare=False)
    centers: np.ndarray = field(init=False, repr=False, compare=False)

    def __post_init__(self):
        _validate_inputs(self.a, self.b, self.cells)
        a, b = float(self.a), float(self.b)
        cells = int(self.cells)

        # K cells have K + 1 interfaces and K centers.
        dx = (b - a) / cells
        interfaces = np.linspace(a, b, cells + 1)
        j = np.arange(cells)
        centers = a + (j + 0.5) * dx

        _check_cell_centers(interfaces, centers)

        # Initialize the frozen mesh once and protect its arrays from edits.
        interfaces.setflags(write=False)
        centers.setflags(write=False)
        object.__setattr__(self, "dx", dx)
        object.__setattr__(self, "interfaces", interfaces)
        object.__setattr__(self, "centers", centers)


def _validate_inputs(a, b, cells):
    if isinstance(cells, bool) or not isinstance(cells, Integral):
        raise TypeError("cells must be an integer")
    if cells <= 0:
        raise ValueError("cells must be positive")

    for endpoint in (a, b):
        if isinstance(endpoint, bool) or not isinstance(endpoint, Real):
            raise TypeError("mesh endpoints must be real numbers")

    length = float(b) - float(a)
    if not isfinite(length) or length <= 0:
        raise ValueError("mesh requires a < b and a finite interval length")


def _check_cell_centers(interfaces, centers):
    """Rounding can place a center on an interface for very narrow cells."""
    left = interfaces[:-1]
    right = interfaces[1:]
    if not np.all((left < centers) & (centers < right)):
        raise ValueError("cell centers cannot be resolved at float precision")
