from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1164Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1164Result:
    if not key:
        raise ValueError("E_UNIT_1164_INVALID")
    if not value:
        raise ValueError("E_UNIT_1164_INVALID")
    return Unit1164Result(key=key, value=value)
