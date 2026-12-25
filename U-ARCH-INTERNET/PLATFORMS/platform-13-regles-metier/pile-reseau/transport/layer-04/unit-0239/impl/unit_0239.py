from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0239Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0239Result:
    if not key:
        raise ValueError("E_UNIT_0239_INVALID")
    if not value:
        raise ValueError("E_UNIT_0239_INVALID")
    return Unit0239Result(key=key, value=value)
