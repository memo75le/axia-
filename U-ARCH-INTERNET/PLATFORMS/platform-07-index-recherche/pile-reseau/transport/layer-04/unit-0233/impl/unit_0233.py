from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0233Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0233Result:
    if not key:
        raise ValueError("E_UNIT_0233_INVALID")
    if not value:
        raise ValueError("E_UNIT_0233_INVALID")
    return Unit0233Result(key=key, value=value)
