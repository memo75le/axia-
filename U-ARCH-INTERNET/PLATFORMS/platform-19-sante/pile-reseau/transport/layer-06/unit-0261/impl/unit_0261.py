from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0261Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0261Result:
    if not key:
        raise ValueError("E_UNIT_0261_INVALID")
    if not value:
        raise ValueError("E_UNIT_0261_INVALID")
    return Unit0261Result(key=key, value=value)
