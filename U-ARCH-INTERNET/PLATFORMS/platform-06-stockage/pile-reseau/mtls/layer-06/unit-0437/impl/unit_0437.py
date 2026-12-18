from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0437Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0437Result:
    if not key:
        raise ValueError("E_UNIT_0437_INVALID")
    if not value:
        raise ValueError("E_UNIT_0437_INVALID")
    return Unit0437Result(key=key, value=value)
