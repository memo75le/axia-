from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0381Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0381Result:
    if not key:
        raise ValueError("E_UNIT_0381_INVALID")
    if not value:
        raise ValueError("E_UNIT_0381_INVALID")
    return Unit0381Result(key=key, value=value)
