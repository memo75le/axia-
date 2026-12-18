from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1280Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1280Result:
    if not key:
        raise ValueError("E_UNIT_1280_INVALID")
    if not value:
        raise ValueError("E_UNIT_1280_INVALID")
    return Unit1280Result(key=key, value=value)
