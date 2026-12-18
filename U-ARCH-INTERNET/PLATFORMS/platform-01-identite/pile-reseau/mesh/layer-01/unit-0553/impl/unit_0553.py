from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0553Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0553Result:
    if not key:
        raise ValueError("E_UNIT_0553_INVALID")
    if not value:
        raise ValueError("E_UNIT_0553_INVALID")
    return Unit0553Result(key=key, value=value)
