# solar_declination_calc_kit

A small standard-library-only Python package that calculates the solar declination angle for any day of the year using the Cooper (1969) approximation.

## Usage

```python
from solar_declination_calc_kit import solar_declination, solar_declination_deg

# Declination on 21 June (day 172) in radians
rad = solar_declination(172)
print(rad)

# The same value in degrees
deg = solar_declination_deg(172)
print(deg)
```

## Why this library exists

Solar declination is a small but recurring input to solar position and
irradiance models.  Many projects re-implement the Cooper equation inline,
which leads to duplicated magic numbers and inconsistent handling of the
day-of-year index.  This package provides a single, tested implementation
with a clear contract: the day of year is 1-based, and out-of-range values
are wrapped modulo 365 so that the function is total.

The trade-off is accuracy.  Cooper's equation is a simple sinusoid that
ignores orbital eccentricity and the equation of time; it is accurate to
roughly one degree.  For applications that need arc-second precision, use a
full ephemeris.  For sizing a solar panel or estimating daylight, this is
usually enough, and it has the advantage of being dependency-free and fast.

## Awkward edge

The day-of-year wrapping is modulo 365, not 366.  This means that in a leap
year, day 366 is treated as day 1 of the following year.  The Cooper formula
itself is defined for a 365-day year, so extending it to leap years would
require a different approximation.  If you need leap-year accuracy, adjust
the input day before calling these functions.
