from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0729Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0729Result:
    if not key:
        raise ValueError("E_UNIT_0729_INVALID")
    if not value:
        raise ValueError("E_UNIT_0729_INVALID")
    return Unit0729Result(key=key, value=value)
