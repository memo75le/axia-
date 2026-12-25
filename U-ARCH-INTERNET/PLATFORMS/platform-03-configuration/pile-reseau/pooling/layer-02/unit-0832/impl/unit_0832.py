from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0832Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0832Result:
    if not key:
        raise ValueError("E_UNIT_0832_INVALID")
    if not value:
        raise ValueError("E_UNIT_0832_INVALID")
    return Unit0832Result(key=key, value=value)
