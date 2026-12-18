from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0395Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0395Result:
    if not key:
        raise ValueError("E_UNIT_0395_INVALID")
    if not value:
        raise ValueError("E_UNIT_0395_INVALID")
    return Unit0395Result(key=key, value=value)
