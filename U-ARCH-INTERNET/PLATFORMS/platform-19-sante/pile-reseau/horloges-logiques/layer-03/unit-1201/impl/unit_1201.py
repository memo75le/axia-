from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1201Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1201Result:
    if not key:
        raise ValueError("E_UNIT_1201_INVALID")
    if not value:
        raise ValueError("E_UNIT_1201_INVALID")
    return Unit1201Result(key=key, value=value)
