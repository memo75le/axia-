from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1128Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1128Result:
    if not key:
        raise ValueError("E_UNIT_1128_INVALID")
    if not value:
        raise ValueError("E_UNIT_1128_INVALID")
    return Unit1128Result(key=key, value=value)
