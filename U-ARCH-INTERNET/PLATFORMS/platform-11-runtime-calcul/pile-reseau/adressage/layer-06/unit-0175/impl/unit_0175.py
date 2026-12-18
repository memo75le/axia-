from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0175Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0175Result:
    if not key:
        raise ValueError("E_UNIT_0175_INVALID")
    if not value:
        raise ValueError("E_UNIT_0175_INVALID")
    return Unit0175Result(key=key, value=value)
