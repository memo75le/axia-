from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1155Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1155Result:
    if not key:
        raise ValueError("E_UNIT_1155_INVALID")
    if not value:
        raise ValueError("E_UNIT_1155_INVALID")
    return Unit1155Result(key=key, value=value)
