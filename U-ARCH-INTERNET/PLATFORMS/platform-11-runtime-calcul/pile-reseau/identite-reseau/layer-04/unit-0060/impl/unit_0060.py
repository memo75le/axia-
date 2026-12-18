from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0060Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0060Result:
    if not key:
        raise ValueError("E_UNIT_0060_INVALID")
    if not value:
        raise ValueError("E_UNIT_0060_INVALID")
    return Unit0060Result(key=key, value=value)
