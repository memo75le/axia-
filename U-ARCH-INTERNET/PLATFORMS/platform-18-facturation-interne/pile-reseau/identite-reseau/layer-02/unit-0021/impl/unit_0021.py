from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0021Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0021Result:
    if not key:
        raise ValueError("E_UNIT_0021_INVALID")
    if not value:
        raise ValueError("E_UNIT_0021_INVALID")
    return Unit0021Result(key=key, value=value)
