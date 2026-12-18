from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1207Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1207Result:
    if not key:
        raise ValueError("E_UNIT_1207_INVALID")
    if not value:
        raise ValueError("E_UNIT_1207_INVALID")
    return Unit1207Result(key=key, value=value)
