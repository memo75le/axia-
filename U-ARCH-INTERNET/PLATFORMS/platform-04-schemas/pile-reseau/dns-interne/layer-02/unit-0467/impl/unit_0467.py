from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0467Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0467Result:
    if not key:
        raise ValueError("E_UNIT_0467_INVALID")
    if not value:
        raise ValueError("E_UNIT_0467_INVALID")
    return Unit0467Result(key=key, value=value)
