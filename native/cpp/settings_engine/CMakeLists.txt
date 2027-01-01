add_library(axia_settings STATIC src/settings.cpp)
target_include_directories(axia_settings PUBLIC include)
target_compile_options(axia_settings PRIVATE -Wall -Wextra)

add_executable(axia-settings src/main.cpp)
target_link_libraries(axia-settings PRIVATE axia_settings)
target_compile_options(axia-settings PRIVATE -Wall -Wextra)

add_executable(axia_settings_test tests/settings_test.cpp)
target_link_libraries(axia_settings_test PRIVATE axia_settings)
target_compile_options(axia_settings_test PRIVATE -Wall -Wextra)
add_test(NAME axia_settings_test COMMAND axia_settings_test)
