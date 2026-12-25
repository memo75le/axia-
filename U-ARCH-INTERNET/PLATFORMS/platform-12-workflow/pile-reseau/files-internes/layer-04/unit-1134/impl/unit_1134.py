from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1134Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1134Result:
    if not key:
        raise ValueError("E_UNIT_1134_INVALID")
    if not value:
        raise ValueError("E_UNIT_1134_INVALID")
    return Unit1134Result(key=key, value=value)
