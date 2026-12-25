from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1209Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1209Result:
    if not key:
        raise ValueError("E_UNIT_1209_INVALID")
    if not value:
        raise ValueError("E_UNIT_1209_INVALID")
    return Unit1209Result(key=key, value=value)
