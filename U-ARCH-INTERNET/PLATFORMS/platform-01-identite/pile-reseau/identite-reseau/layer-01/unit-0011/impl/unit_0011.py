from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0011Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0011Result:
    if not key:
        raise ValueError("E_UNIT_0011_INVALID")
    if not value:
        raise ValueError("E_UNIT_0011_INVALID")
    return Unit0011Result(key=key, value=value)
