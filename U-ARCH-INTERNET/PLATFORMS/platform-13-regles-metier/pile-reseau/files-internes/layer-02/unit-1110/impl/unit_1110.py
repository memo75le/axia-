from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1110Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1110Result:
    if not key:
        raise ValueError("E_UNIT_1110_INVALID")
    if not value:
        raise ValueError("E_UNIT_1110_INVALID")
    return Unit1110Result(key=key, value=value)
