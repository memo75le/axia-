from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0224Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0224Result:
    if not key:
        raise ValueError("E_UNIT_0224_INVALID")
    if not value:
        raise ValueError("E_UNIT_0224_INVALID")
    return Unit0224Result(key=key, value=value)
