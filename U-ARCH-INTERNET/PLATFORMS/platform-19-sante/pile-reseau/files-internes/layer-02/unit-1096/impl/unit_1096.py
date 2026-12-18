from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1096Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1096Result:
    if not key:
        raise ValueError("E_UNIT_1096_INVALID")
    if not value:
        raise ValueError("E_UNIT_1096_INVALID")
    return Unit1096Result(key=key, value=value)
