"""Grid Convergence Index (GCI) from three grids.

Method: Celik et al., J. Fluids Eng. 130 (2008) 078001.
Command line, fine grid first:

    python gci.py 6.063 5.972 5.863 --cells 18000 8000 4500 --dim 2
"""
import argparse
import math
import warnings
from dataclasses import dataclass


@dataclass(frozen=True)
class GciResult:
    r21: float
    r32: float
    order: float
    kind: str  # "monotonic" or "oscillatory"
    phi_ext: float
    ea21: float  # fractions, not percent
    e_ext21: float
    gci_fine: float
    gci_medium: float


def cell_size(cells, dim):
    """Representative cell size of a unit domain with this many cells."""
    return (1.0 / cells) ** (1.0 / dim)


def gci(phi, h, safety=1.25):
    """GCI of one quantity on three grids, fine grid first."""
    if len(phi) != 3 or len(h) != 3:
        raise ValueError("Give exactly three results and three cell sizes.")
    if not 0 < h[0] < h[1] < h[2]:
        raise ValueError("Cell sizes must be positive and go from fine to coarse.")
    r21, r32 = h[1] / h[0], h[2] / h[1]
    e21, e32 = phi[1] - phi[0], phi[2] - phi[1]
    if e21 == 0 or e32 == 0:
        raise ValueError("Two grids give the same result, so the order is undefined.")
    if phi[0] == 0 or phi[1] == 0:
        raise ValueError("A zero result has no relative error. Use another quantity.")
    if min(r21, r32) < 1.3:
        warnings.warn("A refinement ratio is below 1.3; the order may be unreliable.")

    s = math.copysign(1.0, e32 / e21)
    p = _observed_order(math.log(abs(e32 / e21)), r21, r32, s)
    phi_ext = (r21**p * phi[0] - phi[1]) / (r21**p - 1)
    ea21 = abs(e21 / phi[0])
    return GciResult(
        r21=r21,
        r32=r32,
        order=p,
        kind="monotonic" if s > 0 else "oscillatory",
        phi_ext=phi_ext,
        ea21=ea21,
        e_ext21=abs((phi_ext - phi[0]) / phi_ext),
        gci_fine=safety * ea21 / (r21**p - 1),
        gci_medium=safety * abs(e32 / phi[1]) / (r32**p - 1),
    )


def _observed_order(log_ratio, r21, r32, s):
    """Fixed-point iteration with half steps for the order of accuracy."""
    message = "No usable order of accuracy. The grids are too coarse or not similar."
    p = abs(log_ratio) / math.log(r21)
    for _ in range(500):
        try:
            q = math.log((r21**p - s) / (r32**p - s))
        except (ValueError, ZeroDivisionError, OverflowError):
            raise ValueError(message) from None
        new = 0.5 * p + 0.5 * abs(log_ratio + q) / math.log(r21)
        if abs(new - p) < 1e-10 and new > 1e-6:
            return new
        p = new
    raise ValueError(message)


def main():
    parser = argparse.ArgumentParser(description="Grid Convergence Index, fine grid first")
    parser.add_argument("phi", type=float, nargs=3, help="results on the three grids")
    parser.add_argument("--cells", type=float, nargs=3, required=True, help="cell counts")
    parser.add_argument("--dim", type=int, choices=(1, 2, 3), required=True)
    args = parser.parse_args()
    r = gci(args.phi, [cell_size(n, args.dim) for n in args.cells])
    print(f"Refinement ratios  : {r.r21:.3f}, {r.r32:.3f}")
    print(f"Convergence        : {r.kind}")
    print(f"Observed order     : {r.order:.2f}")
    print(f"Extrapolated value : {r.phi_ext:.6g}")
    print(f"GCI, fine grid     : {100 * r.gci_fine:.2f} %")
    print(f"GCI, medium grid   : {100 * r.gci_medium:.2f} %")


if __name__ == "__main__":
    main()
