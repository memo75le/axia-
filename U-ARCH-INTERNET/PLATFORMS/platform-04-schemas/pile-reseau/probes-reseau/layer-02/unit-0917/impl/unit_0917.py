from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0917Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0917Result:
    if not key:
        raise ValueError("E_UNIT_0917_INVALID")
    if not value:
        raise ValueError("E_UNIT_0917_INVALID")
    return Unit0917Result(key=key, value=value)
