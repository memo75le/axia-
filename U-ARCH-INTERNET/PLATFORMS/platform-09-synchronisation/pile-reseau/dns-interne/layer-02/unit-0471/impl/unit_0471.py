from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0471Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0471Result:
    if not key:
        raise ValueError("E_UNIT_0471_INVALID")
    if not value:
        raise ValueError("E_UNIT_0471_INVALID")
    return Unit0471Result(key=key, value=value)
