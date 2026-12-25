from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0998Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0998Result:
    if not key:
        raise ValueError("E_UNIT_0998_INVALID")
    if not value:
        raise ValueError("E_UNIT_0998_INVALID")
    return Unit0998Result(key=key, value=value)
