# ElectoMCP

A Model Context Protocol (MCP) server for electoral calculations and analysis.

## Overview

ElectoMCP is an MCP server that provides tools for calculating seat distributions in electoral systems, analyzing vote distortion, and computing effective number of parties. It supports various electoral methods including proportional representation systems and quota-based methods.

## Features

- **Seat Distribution Calculation**: Compute how seats are allocated among candidates using different electoral methods
- **Vote Distortion Analysis**: Calculate vote distortion using the Loosemore-Handby method
- **Effective Number of Parties**: Compute ENP using Laakso-Taagepera or Golosov formulas

## Supported Electoral Methods

### Divisor Methods

- **D'Hondt**: Most common proportional representation method
- **Sainte-Laguë**: Modified divisor method for more proportional results
- **Adams**: Divisor method that favors smaller parties
- **Imperiali**: Italian-style divisor method
- **Huntington-Hill**: Used in US House of Representatives apportionment
- **Danish**: Danish-style divisor method

### Quota Methods

- **Hare**: Simple quota method
- **Droop**: Most common quota in STV systems
- **Hagenbach-Bischoff**: Alternative quota method
- **Imperiali Quota**: Quota variant of Imperiali method

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd electomcp

# Install dependencies
uv sync

# Run the MCP server
uv run electomcp
```

## Usage

This is an MCP server designed to be used with MCP-compatible clients. Once running, it provides the following tools:

### `compute_method`

Calculates the distribution of seats among candidates based on the specified electoral method.

**Parameters:**

- `candidates`: List of candidates with their vote counts
- `seats`: Total number of seats to distribute
- `method`: Electoral method to use (default: "dhondt")

### `vote_distorsion_loosemore_handby`

Calculates vote distortion using the Loosemore-Handby method.

**Parameters:**

- `candidates`: List of candidates with votes and allocated seats

### `effective_number_of_parties`

Calculates the effective number of parties.

**Parameters:**

- `votes_or_seats`: List of vote counts or seat counts
- `version`: Either "laakso_taagepera" (default) or "golosov"

## Example

```python
# Example candidate data
candidates = [
    {"name": "Party A", "votes": 45000, "seats": 0},
    {"name": "Party B", "votes": 35000, "seats": 0},
    {"name": "Party C", "votes": 20000, "seats": 0}
]

# Calculate seat distribution using D'Hondt method
result = compute_method(candidates, seats=10, method="dhondt")
```

## Requirements

- Python ≥ 3.13
- FastMCP ≥ 2.13.0.1

## Development

```bash
# Install development dependencies
uv sync --group dev

# Run type checking
uv run pyright
```
