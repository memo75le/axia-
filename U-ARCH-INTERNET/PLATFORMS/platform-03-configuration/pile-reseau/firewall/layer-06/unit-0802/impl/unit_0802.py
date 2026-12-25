from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0802Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0802Result:
    if not key:
        raise ValueError("E_UNIT_0802_INVALID")
    if not value:
        raise ValueError("E_UNIT_0802_INVALID")
    return Unit0802Result(key=key, value=value)
