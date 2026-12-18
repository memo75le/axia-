from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0888Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0888Result:
    if not key:
        raise ValueError("E_UNIT_0888_INVALID")
    if not value:
        raise ValueError("E_UNIT_0888_INVALID")
    return Unit0888Result(key=key, value=value)
