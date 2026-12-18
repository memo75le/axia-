from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0884Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0884Result:
    if not key:
        raise ValueError("E_UNIT_0884_INVALID")
    if not value:
        raise ValueError("E_UNIT_0884_INVALID")
    return Unit0884Result(key=key, value=value)
