from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0110Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0110Result:
    if not key:
        raise ValueError("E_UNIT_0110_INVALID")
    if not value:
        raise ValueError("E_UNIT_0110_INVALID")
    return Unit0110Result(key=key, value=value)
