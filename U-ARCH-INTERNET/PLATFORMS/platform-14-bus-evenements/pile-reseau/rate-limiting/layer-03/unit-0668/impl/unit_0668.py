from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0668Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0668Result:
    if not key:
        raise ValueError("E_UNIT_0668_INVALID")
    if not value:
        raise ValueError("E_UNIT_0668_INVALID")
    return Unit0668Result(key=key, value=value)
