from argparse import ArgumentParser
from math import floor
from typing import Annotated, Literal

from fastmcp import FastMCP

from electomcp.functions import (  # pyright: ignore[reportMissingTypeStubs]
    clear_seats,
    enp_golosov,
    enp_laakso_taagepera,
    get_divisor,
    get_quotient,
    is_divisor_method,
    vote_distorsion_loosemore,
)
from electomcp.models import (  # pyright: ignore[reportMissingTypeStubs]
    Candidacy,
    ElectoralMethod,
)

mcp = FastMCP("electosim-mcp-server")


@mcp.tool(
    name="compute_method",
    title="Calculate the distribution of seats among candidates based on the given method.",
    description="This tool computes the distribution of seats among candidates based on the given method.",
)
def compute_method(
    candidates: Annotated[list[Candidacy], "List of candidates"],
    seats: int,
    method: Annotated[
        ElectoralMethod,
        "Method of election. Defaults is D'hondt. Valid values are: dhondt, hare, sainte-lague, adams",
    ],
) -> list[Candidacy]:
    clear_seats(candidates)

    total_votes = sum(candidate.votes for candidate in candidates)
    the_method = ElectoralMethod(method)
    if is_divisor_method(the_method):
        divisor = get_divisor(the_method)
        if divisor is None:
            raise ValueError(f"Unknown method: {the_method}")

        for _ in range(seats):
            max_divisor = max(candidates, key=lambda c: divisor(c.votes, c.seats))
            max_divisor.seats += 1
    else:
        quotient = get_quotient(the_method)
        q = quotient(total_votes, seats)

        assigned_seats = 0
        for candidacy in candidates:
            candidacy.seats = floor(candidacy.votes / q)
            assigned_seats += candidacy.seats

        remaining_seats = seats - assigned_seats
        candidates.sort(key=lambda c: c.votes / q, reverse=True)
        for candidacy in candidates[:remaining_seats]:
            candidacy.seats += 1

    return candidates


@mcp.tool(
    name="vote_distorsion_loosemore_handby",
    title="Calculate the vote distorsion using the Loosemore-Handby method.",
    description="This tool calculates the vote distorsion using the Loosemore-Handby method.",
)
def vote_distorsion_loosemore_handby(
    candidates: Annotated[list[Candidacy], "List of candidates"],
) -> float:
    return vote_distorsion_loosemore(candidates)


@mcp.tool(
    name="effective_number_of_parties",
    title="Calculate the effective number of parties.",
    description="This tool calculates the effective number of parties.",
)
def effective_number_of_parties(
    votes_or_seats: Annotated[list[int], "List of votes or seats"],
    version: Literal["laakso_taagepera", "golosov"] = "laakso_taagepera",
) -> float:
    if version == "golosov":
        return enp_golosov(votes_or_seats)
    else:
        return enp_laakso_taagepera(votes_or_seats)


def main():
    parser = ArgumentParser(description="ElectoMCP")
    _ = parser.add_argument(
        "--transport",
        type=str,
        default="stdio",
        help="Transport protocol to use (stdio, sse)",
    )
    _ = parser.add_argument(
        "--port",
        type=int,
        default=8080,
        help="Port to listen on",
    )
    args = parser.parse_args()
    transport: str = args.transport  # pyright: ignore[reportAny]

    if transport == "sse":
        kwargs = {"port": args.port}  # pyright: ignore[reportAny]
    else:
        kwargs = {}

    mcp.run(
        transport=args.transport,  # pyright: ignore[reportAny]
        **kwargs,  # pyright: ignore[reportAny]
    )
