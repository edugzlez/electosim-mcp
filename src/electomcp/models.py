from enum import Enum

from pydantic import BaseModel, Field
from typing_extensions import Annotated


class Candidacy(BaseModel):
    name: str
    votes: int
    seats: Annotated[int, Field(default=0)]


class ElectoralMethod(str, Enum):
    DHONDT = "dhondt"
    SAINTE_LAGUE = "sainte-lague"
    ADAMS = "adams"
    IMPERIALI = "imperiali"
    HUNTINGTON_HILL = "huntington-hill"
    DANISH = "danish"

    HARE = "hare"
    DROOP = "droop"
    HAGENBACH_BISCHOFF = "hagenbach-bischoff"
    IMPERIALI_QUOTA = "imperiali-quota"
