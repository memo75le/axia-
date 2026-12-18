from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0476Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0476Result:
    if not key:
        raise ValueError("E_UNIT_0476_INVALID")
    if not value:
        raise ValueError("E_UNIT_0476_INVALID")
    return Unit0476Result(key=key, value=value)
