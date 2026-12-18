from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1142Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1142Result:
    if not key:
        raise ValueError("E_UNIT_1142_INVALID")
    if not value:
        raise ValueError("E_UNIT_1142_INVALID")
    return Unit1142Result(key=key, value=value)
