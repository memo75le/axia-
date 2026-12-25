from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0154Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0154Result:
    if not key:
        raise ValueError("E_UNIT_0154_INVALID")
    if not value:
        raise ValueError("E_UNIT_0154_INVALID")
    return Unit0154Result(key=key, value=value)
