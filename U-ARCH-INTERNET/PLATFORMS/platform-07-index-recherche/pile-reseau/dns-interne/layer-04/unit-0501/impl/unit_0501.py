from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0501Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0501Result:
    if not key:
        raise ValueError("E_UNIT_0501_INVALID")
    if not value:
        raise ValueError("E_UNIT_0501_INVALID")
    return Unit0501Result(key=key, value=value)
