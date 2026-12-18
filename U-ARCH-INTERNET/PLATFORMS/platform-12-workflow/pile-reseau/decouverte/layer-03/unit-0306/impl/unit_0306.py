from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0306Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0306Result:
    if not key:
        raise ValueError("E_UNIT_0306_INVALID")
    if not value:
        raise ValueError("E_UNIT_0306_INVALID")
    return Unit0306Result(key=key, value=value)
