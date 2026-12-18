from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0079Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0079Result:
    if not key:
        raise ValueError("E_UNIT_0079_INVALID")
    if not value:
        raise ValueError("E_UNIT_0079_INVALID")
    return Unit0079Result(key=key, value=value)
