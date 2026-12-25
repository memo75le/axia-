from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1036Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1036Result:
    if not key:
        raise ValueError("E_UNIT_1036_INVALID")
    if not value:
        raise ValueError("E_UNIT_1036_INVALID")
    return Unit1036Result(key=key, value=value)
