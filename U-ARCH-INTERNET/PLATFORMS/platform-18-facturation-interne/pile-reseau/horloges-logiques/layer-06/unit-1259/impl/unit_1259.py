from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1259Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1259Result:
    if not key:
        raise ValueError("E_UNIT_1259_INVALID")
    if not value:
        raise ValueError("E_UNIT_1259_INVALID")
    return Unit1259Result(key=key, value=value)
