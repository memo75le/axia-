from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0913Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0913Result:
    if not key:
        raise ValueError("E_UNIT_0913_INVALID")
    if not value:
        raise ValueError("E_UNIT_0913_INVALID")
    return Unit0913Result(key=key, value=value)
