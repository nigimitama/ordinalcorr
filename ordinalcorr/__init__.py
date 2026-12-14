"""
ordinalcorr - correlation coefficients for ordinal-scale variables
"""

from importlib.metadata import version

from ordinalcorr.polytomous import polychoric, polyserial
from ordinalcorr.dichotomous import biserial, point_biserial, tetrachoric
from ordinalcorr.corrmatrix import hetcor

__version__ = version("ordinalcorr")

__all__ = [
    "polychoric",
    "polyserial",
    "biserial",
    "point_biserial",
    "tetrachoric",
    "hetcor",
]
