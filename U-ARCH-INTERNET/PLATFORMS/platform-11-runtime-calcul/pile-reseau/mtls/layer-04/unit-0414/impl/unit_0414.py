from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0414Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0414Result:
    if not key:
        raise ValueError("E_UNIT_0414_INVALID")
    if not value:
        raise ValueError("E_UNIT_0414_INVALID")
    return Unit0414Result(key=key, value=value)
