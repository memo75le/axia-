from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0890Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0890Result:
    if not key:
        raise ValueError("E_UNIT_0890_INVALID")
    if not value:
        raise ValueError("E_UNIT_0890_INVALID")
    return Unit0890Result(key=key, value=value)
