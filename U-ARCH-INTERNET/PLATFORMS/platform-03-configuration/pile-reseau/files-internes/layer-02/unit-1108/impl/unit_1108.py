from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1108Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1108Result:
    if not key:
        raise ValueError("E_UNIT_1108_INVALID")
    if not value:
        raise ValueError("E_UNIT_1108_INVALID")
    return Unit1108Result(key=key, value=value)
