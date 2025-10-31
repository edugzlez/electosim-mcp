from collections.abc import Callable
from math import sqrt

from .models import Candidacy, ElectoralMethod


def clear_seats(candidates: list[Candidacy]):
    for candidate in candidates:
        candidate.seats = 0


def is_divisor_method(method: ElectoralMethod) -> bool:
    """
    Returns True if the given method is a divisor method.

    Args:
        method (ElectoralMethod): The electoral method to check.

    Returns:
        (bool): True if the method is a divisor method, False otherwise.
    """
    return method in (
        ElectoralMethod.DHONDT,
        ElectoralMethod.SAINTE_LAGUE,
        ElectoralMethod.ADAMS,
        ElectoralMethod.IMPERIALI,
        ElectoralMethod.HUNTINGTON_HILL,
        ElectoralMethod.DANISH,
    )


def get_divisor(method: ElectoralMethod) -> Callable[[int, int], float]:
    """
    Returns the divisor function for the given method.

    Args:
        method (ElectoralMethod): The electoral method to get the divisor function for.

    Returns:
        (Callable[[int, int], float]): The divisor function for the method, or None if the method is not a divisor method.
    """
    if method == ElectoralMethod.DHONDT:
        return lambda v, x: v / (x + 1)
    elif method == ElectoralMethod.SAINTE_LAGUE:
        return lambda v, x: v / (2 * x + 1)
    elif method == ElectoralMethod.ADAMS:
        return lambda v, x: (v / x) if x > 0 else float("inf")
    elif method == ElectoralMethod.IMPERIALI:
        return lambda v, x: v / (x + 1)
    elif method == ElectoralMethod.HUNTINGTON_HILL:
        return lambda v, x: v / sqrt(x * (x + 1))
    elif method == ElectoralMethod.DANISH:
        return lambda v, x: v / (x + 1)
    else:
        raise ValueError(f"Unknown method: {method}")


def get_quotient(method: ElectoralMethod) -> Callable[[int, int], float]:
    """
    Returns the quotient function for the given method.

    Args:
        method (ElectoralMethod): The electoral method to get the quotient function for.

    Returns:
        (Callable[[int, int], float]): The quotient function for the method.
    """
    if method == ElectoralMethod.HARE:
        return lambda votes, seats: votes / seats
    elif method == ElectoralMethod.DROOP:
        return lambda votes, seats: 1 + votes / (seats + 1)
    elif method == ElectoralMethod.HAGENBACH_BISCHOFF:
        return lambda votes, seats: votes / (seats + 1)
    elif method == ElectoralMethod.IMPERIALI_QUOTA:
        return lambda votes, seats: votes / (seats + 2)
    else:
        raise ValueError(f"Unknown method: {method}")


def vote_distorsion_loosemore(candidates: list[Candidacy]) -> float:
    """
    Calculates the vote distorsion index for the given candidates using the Loosemore method.

    Args:
        candidates (list[Candidacy]): The list of candidates.

    Returns:
        float: The vote distorsion index.
    """
    total_votes = sum(candidate.votes for candidate in candidates)
    total_seats = sum(candidate.seats for candidate in candidates)

    return (
        sum(
            abs(candidate.votes / total_votes - candidate.seats / total_seats)
            for candidate in candidates
        )
        / 2
    )


def enp_laakso_taagepera(results: list[int]):
    """
    Calculates the ENP-Laakso-Taagepera index for the given results.

    Args:
        results (list[int]): The list of results.

    Returns:
        (float): The ENP-Laakso-Taagepera index.
    """
    total = sum(results)

    return 1 / sum((r / total) ** 2 for r in results)


def enp_golosov(results: list[int]):
    """
    Calculates the ENP-Golosov index for the given results.
    ENP=Effective number of parties

    Args:
        results (list[int]): The list of results.

    Returns:
        (float): The ENP-Golosov index.
    """
    total = sum(results)
    best = max(results) / total
    return sum((r / total) / (r / total + best**2 - (r / total) ** 2) for r in results)
