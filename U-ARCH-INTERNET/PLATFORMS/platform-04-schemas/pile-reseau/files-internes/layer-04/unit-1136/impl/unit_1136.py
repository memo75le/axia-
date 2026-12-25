from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1136Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1136Result:
    if not key:
        raise ValueError("E_UNIT_1136_INVALID")
    if not value:
        raise ValueError("E_UNIT_1136_INVALID")
    return Unit1136Result(key=key, value=value)
