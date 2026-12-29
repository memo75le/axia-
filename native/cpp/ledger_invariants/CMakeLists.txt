add_library(axia_ledger STATIC src/ledger.cpp)
target_include_directories(axia_ledger PUBLIC include)
target_compile_options(axia_ledger PRIVATE -Wall -Wextra)

add_executable(axia_ledger_test tests/ledger_test.cpp)
target_link_libraries(axia_ledger_test PRIVATE axia_ledger)
target_compile_options(axia_ledger_test PRIVATE -Wall -Wextra)
add_test(NAME axia_ledger_test COMMAND axia_ledger_test)
