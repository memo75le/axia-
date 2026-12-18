from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0113Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0113Result:
    if not key:
        raise ValueError("E_UNIT_0113_INVALID")
    if not value:
        raise ValueError("E_UNIT_0113_INVALID")
    return Unit0113Result(key=key, value=value)
