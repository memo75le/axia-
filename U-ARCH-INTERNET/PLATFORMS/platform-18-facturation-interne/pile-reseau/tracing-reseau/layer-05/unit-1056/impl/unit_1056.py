from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1056Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1056Result:
    if not key:
        raise ValueError("E_UNIT_1056_INVALID")
    if not value:
        raise ValueError("E_UNIT_1056_INVALID")
    return Unit1056Result(key=key, value=value)
