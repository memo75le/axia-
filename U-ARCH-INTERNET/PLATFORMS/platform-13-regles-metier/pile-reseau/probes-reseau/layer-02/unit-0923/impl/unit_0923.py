from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0923Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0923Result:
    if not key:
        raise ValueError("E_UNIT_0923_INVALID")
    if not value:
        raise ValueError("E_UNIT_0923_INVALID")
    return Unit0923Result(key=key, value=value)
