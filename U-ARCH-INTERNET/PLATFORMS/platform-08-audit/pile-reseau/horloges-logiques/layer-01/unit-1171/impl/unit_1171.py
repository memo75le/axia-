from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1171Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1171Result:
    if not key:
        raise ValueError("E_UNIT_1171_INVALID")
    if not value:
        raise ValueError("E_UNIT_1171_INVALID")
    return Unit1171Result(key=key, value=value)
