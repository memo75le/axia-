from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0791Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0791Result:
    if not key:
        raise ValueError("E_UNIT_0791_INVALID")
    if not value:
        raise ValueError("E_UNIT_0791_INVALID")
    return Unit0791Result(key=key, value=value)
