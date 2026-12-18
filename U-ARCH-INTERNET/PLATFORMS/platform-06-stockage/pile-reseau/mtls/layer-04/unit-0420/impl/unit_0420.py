from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0420Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0420Result:
    if not key:
        raise ValueError("E_UNIT_0420_INVALID")
    if not value:
        raise ValueError("E_UNIT_0420_INVALID")
    return Unit0420Result(key=key, value=value)
