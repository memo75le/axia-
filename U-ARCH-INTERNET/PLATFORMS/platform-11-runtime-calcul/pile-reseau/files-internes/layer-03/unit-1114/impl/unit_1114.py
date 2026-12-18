from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1114Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1114Result:
    if not key:
        raise ValueError("E_UNIT_1114_INVALID")
    if not value:
        raise ValueError("E_UNIT_1114_INVALID")
    return Unit1114Result(key=key, value=value)
