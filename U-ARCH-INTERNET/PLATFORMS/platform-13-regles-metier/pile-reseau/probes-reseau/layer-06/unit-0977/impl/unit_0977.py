from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0977Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0977Result:
    if not key:
        raise ValueError("E_UNIT_0977_INVALID")
    if not value:
        raise ValueError("E_UNIT_0977_INVALID")
    return Unit0977Result(key=key, value=value)
