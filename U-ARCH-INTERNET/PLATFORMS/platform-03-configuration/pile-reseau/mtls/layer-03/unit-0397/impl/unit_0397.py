from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0397Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0397Result:
    if not key:
        raise ValueError("E_UNIT_0397_INVALID")
    if not value:
        raise ValueError("E_UNIT_0397_INVALID")
    return Unit0397Result(key=key, value=value)
