"""early5d: early-stage analysis of the linearized multi-component Cahn-Hilliard equation.

Companion code for N. Marschall & R. Darvishi Kamachali, "Why high entropy
alloys may decompose slower: Misalignment of early-pathways and equilibrium
stages", Acta Materialia 321 (2026) 122797,
https://doi.org/10.1016/j.actamat.2026.122797.
"""

from early5d import (
    calphad, composition_sweep, effective, equilibrium_mobility, gauge_sensitivity,
    hessian, kinetics, labels, linalg, misalignment, mobility, plotting, stats,
    ternary_workflow, workflow,
)

__version__ = "0.1.0"

__all__ = [
    "calphad", "composition_sweep", "effective", "equilibrium_mobility", "gauge_sensitivity",
    "hessian", "kinetics", "labels", "linalg", "misalignment", "mobility", "plotting", "stats",
    "ternary_workflow", "workflow", "cite",
]


def cite():
    """Print the citation for this software."""
    print(
        "N. Marschall, R. Darvishi Kamachali, \"Why high entropy alloys may "
        "decompose slower: Misalignment of early-pathways and equilibrium "
        "stages\", Acta Materialia 321 (2026) 122797. "
        "https://doi.org/10.1016/j.actamat.2026.122797\n"
        "Software: https://github.com/nmmatters/early5d"
    )
