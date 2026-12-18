from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0408Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0408Result:
    if not key:
        raise ValueError("E_UNIT_0408_INVALID")
    if not value:
        raise ValueError("E_UNIT_0408_INVALID")
    return Unit0408Result(key=key, value=value)
