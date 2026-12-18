from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1257Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1257Result:
    if not key:
        raise ValueError("E_UNIT_1257_INVALID")
    if not value:
        raise ValueError("E_UNIT_1257_INVALID")
    return Unit1257Result(key=key, value=value)
