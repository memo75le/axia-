from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0658Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0658Result:
    if not key:
        raise ValueError("E_UNIT_0658_INVALID")
    if not value:
        raise ValueError("E_UNIT_0658_INVALID")
    return Unit0658Result(key=key, value=value)
