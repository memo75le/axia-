from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0942Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0942Result:
    if not key:
        raise ValueError("E_UNIT_0942_INVALID")
    if not value:
        raise ValueError("E_UNIT_0942_INVALID")
    return Unit0942Result(key=key, value=value)
