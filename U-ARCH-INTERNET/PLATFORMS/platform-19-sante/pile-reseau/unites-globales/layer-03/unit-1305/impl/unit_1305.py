from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1305Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1305Result:
    if not key:
        raise ValueError("E_UNIT_1305_INVALID")
    if not value:
        raise ValueError("E_UNIT_1305_INVALID")
    return Unit1305Result(key=key, value=value)
