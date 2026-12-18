from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0559Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0559Result:
    if not key:
        raise ValueError("E_UNIT_0559_INVALID")
    if not value:
        raise ValueError("E_UNIT_0559_INVALID")
    return Unit0559Result(key=key, value=value)
