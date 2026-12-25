from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0872Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0872Result:
    if not key:
        raise ValueError("E_UNIT_0872_INVALID")
    if not value:
        raise ValueError("E_UNIT_0872_INVALID")
    return Unit0872Result(key=key, value=value)
