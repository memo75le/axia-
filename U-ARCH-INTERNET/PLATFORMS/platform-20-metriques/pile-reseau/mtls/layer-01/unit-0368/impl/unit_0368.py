from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0368Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0368Result:
    if not key:
        raise ValueError("E_UNIT_0368_INVALID")
    if not value:
        raise ValueError("E_UNIT_0368_INVALID")
    return Unit0368Result(key=key, value=value)
