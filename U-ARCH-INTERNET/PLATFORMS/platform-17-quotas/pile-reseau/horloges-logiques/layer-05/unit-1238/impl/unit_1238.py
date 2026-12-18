from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1238Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1238Result:
    if not key:
        raise ValueError("E_UNIT_1238_INVALID")
    if not value:
        raise ValueError("E_UNIT_1238_INVALID")
    return Unit1238Result(key=key, value=value)
