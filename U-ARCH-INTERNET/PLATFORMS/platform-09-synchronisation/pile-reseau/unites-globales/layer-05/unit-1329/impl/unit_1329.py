from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1329Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1329Result:
    if not key:
        raise ValueError("E_UNIT_1329_INVALID")
    if not value:
        raise ValueError("E_UNIT_1329_INVALID")
    return Unit1329Result(key=key, value=value)
