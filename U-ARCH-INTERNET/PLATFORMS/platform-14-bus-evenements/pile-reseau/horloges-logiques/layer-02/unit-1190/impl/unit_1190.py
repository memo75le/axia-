from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1190Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1190Result:
    if not key:
        raise ValueError("E_UNIT_1190_INVALID")
    if not value:
        raise ValueError("E_UNIT_1190_INVALID")
    return Unit1190Result(key=key, value=value)
