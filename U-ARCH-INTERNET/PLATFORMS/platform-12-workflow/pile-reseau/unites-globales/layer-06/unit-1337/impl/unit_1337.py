from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1337Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1337Result:
    if not key:
        raise ValueError("E_UNIT_1337_INVALID")
    if not value:
        raise ValueError("E_UNIT_1337_INVALID")
    return Unit1337Result(key=key, value=value)
