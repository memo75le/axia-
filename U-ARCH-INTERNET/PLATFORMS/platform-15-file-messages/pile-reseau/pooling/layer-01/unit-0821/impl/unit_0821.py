from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0821Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0821Result:
    if not key:
        raise ValueError("E_UNIT_0821_INVALID")
    if not value:
        raise ValueError("E_UNIT_0821_INVALID")
    return Unit0821Result(key=key, value=value)
