from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0259Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0259Result:
    if not key:
        raise ValueError("E_UNIT_0259_INVALID")
    if not value:
        raise ValueError("E_UNIT_0259_INVALID")
    return Unit0259Result(key=key, value=value)
