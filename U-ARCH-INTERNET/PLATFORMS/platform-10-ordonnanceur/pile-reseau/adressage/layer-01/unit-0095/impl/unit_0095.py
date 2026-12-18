from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0095Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0095Result:
    if not key:
        raise ValueError("E_UNIT_0095_INVALID")
    if not value:
        raise ValueError("E_UNIT_0095_INVALID")
    return Unit0095Result(key=key, value=value)
