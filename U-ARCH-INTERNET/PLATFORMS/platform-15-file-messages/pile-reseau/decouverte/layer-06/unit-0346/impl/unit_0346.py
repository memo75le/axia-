from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0346Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0346Result:
    if not key:
        raise ValueError("E_UNIT_0346_INVALID")
    if not value:
        raise ValueError("E_UNIT_0346_INVALID")
    return Unit0346Result(key=key, value=value)
