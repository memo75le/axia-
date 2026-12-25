from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1224Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1224Result:
    if not key:
        raise ValueError("E_UNIT_1224_INVALID")
    if not value:
        raise ValueError("E_UNIT_1224_INVALID")
    return Unit1224Result(key=key, value=value)
