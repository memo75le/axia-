from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0938Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0938Result:
    if not key:
        raise ValueError("E_UNIT_0938_INVALID")
    if not value:
        raise ValueError("E_UNIT_0938_INVALID")
    return Unit0938Result(key=key, value=value)
