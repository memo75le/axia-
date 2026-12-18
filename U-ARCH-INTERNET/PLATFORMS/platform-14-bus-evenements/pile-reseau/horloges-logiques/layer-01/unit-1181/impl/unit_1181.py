from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1181Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1181Result:
    if not key:
        raise ValueError("E_UNIT_1181_INVALID")
    if not value:
        raise ValueError("E_UNIT_1181_INVALID")
    return Unit1181Result(key=key, value=value)
