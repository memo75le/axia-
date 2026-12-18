from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0276Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0276Result:
    if not key:
        raise ValueError("E_UNIT_0276_INVALID")
    if not value:
        raise ValueError("E_UNIT_0276_INVALID")
    return Unit0276Result(key=key, value=value)
