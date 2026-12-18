from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1275Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1275Result:
    if not key:
        raise ValueError("E_UNIT_1275_INVALID")
    if not value:
        raise ValueError("E_UNIT_1275_INVALID")
    return Unit1275Result(key=key, value=value)
