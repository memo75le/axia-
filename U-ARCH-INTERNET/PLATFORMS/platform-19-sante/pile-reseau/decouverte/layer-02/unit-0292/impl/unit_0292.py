from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0292Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0292Result:
    if not key:
        raise ValueError("E_UNIT_0292_INVALID")
    if not value:
        raise ValueError("E_UNIT_0292_INVALID")
    return Unit0292Result(key=key, value=value)
