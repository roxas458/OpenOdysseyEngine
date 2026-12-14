# Invoked by project(reone); defer target creation until upstream targets exist.
# CMake prohibits add_subdirectory during deferred execution; include the
# target definitions in the existing root directory instead.
function(odyssey_attach_native)
  include("${ODYSSEY_ROOT}/native/CMakeLists.txt")
endfunction()
cmake_language(DEFER CALL odyssey_attach_native)
