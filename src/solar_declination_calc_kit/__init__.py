"""Solar declination calculation toolkit.

Exports the public API for computing the solar declination angle for a
given day of the year.
"""

from .core import solar_declination, solar_declination_deg

__all__ = ["solar_declination", "solar_declination_deg"]
