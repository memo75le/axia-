from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1081Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1081Result:
    if not key:
        raise ValueError("E_UNIT_1081_INVALID")
    if not value:
        raise ValueError("E_UNIT_1081_INVALID")
    return Unit1081Result(key=key, value=value)
