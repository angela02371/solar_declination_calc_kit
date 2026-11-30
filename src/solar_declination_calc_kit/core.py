"""Core solar declination calculations.

This module implements the Cooper (1969) equation, which is a simple
sinusoidal approximation of the solar declination angle as a function of
the day of the year.  It is accurate to within about 1 degree, which is
sufficient for many solar energy and daylight modelling tasks.

The day of year is 1-based (1 January = 1).  The function accepts any
integer; out-of-range values are wrapped into the range 1..365 using
modular arithmetic, so callers do not need to validate input.
"""

import math

_DAYS_IN_YEAR = 365


def solar_declination(day_of_year: int) -> float:
    """Return the solar declination in radians for *day_of_year*.

    The Cooper equation is::

        declination = 23.45 * sin(360/365 * (284 + n)) degrees

    where *n* is the day of the year.  The result is converted to
    radians before being returned.

    Parameters
    ----------
    day_of_year:
        Any integer.  Values outside 1..365 are wrapped modulo 365
        (with 0 mapped to 365) so that the function is total.

    Returns
    -------
    float
        Angle in radians, in the closed interval [-0.409, 0.409]
        approximately.
    """
    n = day_of_year % _DAYS_IN_YEAR
    if n == 0:
        n = _DAYS_IN_YEAR
    degrees = 23.45 * math.sin(math.radians(360.0 / _DAYS_IN_YEAR * (284 + n)))
    return math.radians(degrees)


def solar_declination_deg(day_of_year: int) -> float:
    """Return the solar declination in degrees for *day_of_year*.

    This is a convenience wrapper around :func:`solar_declination` that
    converts the result to degrees.  It exists because most published
    tables and solar engineering references express declination in
    degrees, and converting at the call site is a common source of
    mistakes.
    """
    return math.degrees(solar_declination(day_of_year))
