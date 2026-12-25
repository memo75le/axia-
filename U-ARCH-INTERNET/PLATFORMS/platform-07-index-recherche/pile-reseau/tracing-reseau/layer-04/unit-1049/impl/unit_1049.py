from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1049Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1049Result:
    if not key:
        raise ValueError("E_UNIT_1049_INVALID")
    if not value:
        raise ValueError("E_UNIT_1049_INVALID")
    return Unit1049Result(key=key, value=value)
