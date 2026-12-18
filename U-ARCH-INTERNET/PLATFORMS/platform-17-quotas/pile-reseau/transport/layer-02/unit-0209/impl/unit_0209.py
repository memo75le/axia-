from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0209Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0209Result:
    if not key:
        raise ValueError("E_UNIT_0209_INVALID")
    if not value:
        raise ValueError("E_UNIT_0209_INVALID")
    return Unit0209Result(key=key, value=value)
