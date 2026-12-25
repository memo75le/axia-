from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1148Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1148Result:
    if not key:
        raise ValueError("E_UNIT_1148_INVALID")
    if not value:
        raise ValueError("E_UNIT_1148_INVALID")
    return Unit1148Result(key=key, value=value)
