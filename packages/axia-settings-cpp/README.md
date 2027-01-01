# AXIA Settings Engine — C++20

## Scope
Dependency-free C++20 library to validate a versioned TSV parameter registry, resolve scoped overrides and compile a binary registry.

## Implementation defaults
- Library, not a separately deployed service; FastAPI binding can be added later.
- Ubuntu + CMake + GCC/Clang in CI.
- Registry loaded into memory at process start.
- Scope precedence: Personnel → Workspace/Project → Organization → System → Platform.
- Locale matching: exact country+language, language with wildcard country, country with wildcard language, then both wildcards.
- Stable namespaced keys, for example MP01.feature.enabled.
- Types: string, boolean, integer, number, enum. Statuses: SPECIFIED, IMPLEMENTED, TESTED, BLOCKED.
- Binary magic: AXIASET1, followed by little-endian record count and length-prefixed UTF-8 fields.

## Source format
Ten TSV columns: key, type, default, country, language, visibility, category, status, description, enum_values. Use * for locale wildcards. Keys must be namespaced and unique.

The params.def file intentionally contains only the header. No production defaults, financial limits, prices, country rules or 86,000-parameter catalogue are fabricated.

## Build and test
Run cmake -S packages/axia-settings-cpp -B build/axia-settings, then cmake --build build/axia-settings --parallel, then ctest --test-dir build/axia-settings --output-on-failure.

## Boundary
Secrets must never be stored in the registry. This engine does not activate production settings or financial operations. A parameter set becomes TESTED only after source data and tests are supplied.
