add_executable(axia-gen-params gen_params.cpp)
target_link_libraries(axia-gen-params PRIVATE axia_settings)
target_compile_options(axia-gen-params PRIVATE -Wall -Wextra)
