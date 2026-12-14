# Invoked by project(reone); defer until the upstream resource targets exist.
function(odyssey_attach_native)
  add_subdirectory("${ODYSSEY_ROOT}/native" "${CMAKE_BINARY_DIR}/odyssey-native")
endfunction()
cmake_language(DEFER CALL odyssey_attach_native)
