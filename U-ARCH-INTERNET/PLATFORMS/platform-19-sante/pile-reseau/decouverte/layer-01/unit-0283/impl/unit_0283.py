from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0283Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0283Result:
    if not key:
        raise ValueError("E_UNIT_0283_INVALID")
    if not value:
        raise ValueError("E_UNIT_0283_INVALID")
    return Unit0283Result(key=key, value=value)
