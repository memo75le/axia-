from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0492Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0492Result:
    if not key:
        raise ValueError("E_UNIT_0492_INVALID")
    if not value:
        raise ValueError("E_UNIT_0492_INVALID")
    return Unit0492Result(key=key, value=value)
