cmake_minimum_required(VERSION 3.20)
project(OpenOdysseyEngine VERSION 0.4.0 LANGUAGES NONE)
include(ExternalProject)
option(ODYSSEY_XOREOS_TOOLS "Build independent xoreos resource tools" ON)
set(UPSTREAM_DIR "${CMAKE_CURRENT_SOURCE_DIR}/.upstream" CACHE PATH "Pinned source checkout directory")
if(NOT EXISTS "${UPSTREAM_DIR}/reone/CMakeLists.txt")
  message(FATAL_ERROR "Run python3 tools/fetch_upstreams.py before configuring")
endif()
ExternalProject_Add(odyssey_native
  SOURCE_DIR "${UPSTREAM_DIR}/reone"
  BINARY_DIR "${CMAKE_BINARY_DIR}/reone"
  DOWNLOAD_COMMAND ""
  UPDATE_COMMAND ""
  CMAKE_ARGS
    "-DCMAKE_BUILD_TYPE:STRING=${CMAKE_BUILD_TYPE}"
    "-DCMAKE_PROJECT_reone_INCLUDE:FILEPATH=${CMAKE_CURRENT_SOURCE_DIR}/cmake/reone-overlay.cmake"
    "-DODYSSEY_ROOT:PATH=${CMAKE_CURRENT_SOURCE_DIR}"
    -DBUILD_TESTS=ON
  INSTALL_COMMAND ""
  TEST_COMMAND "${CMAKE_CTEST_COMMAND}" --output-on-failure --no-tests=error
)
if(ODYSSEY_XOREOS_TOOLS)
  if(NOT EXISTS "${UPSTREAM_DIR}/xoreos-tools/CMakeLists.txt")
    message(FATAL_ERROR "Missing pinned xoreos-tools sources")
  endif()
  ExternalProject_Add(odyssey_xoreos_tools
    SOURCE_DIR "${UPSTREAM_DIR}/xoreos-tools"
    BINARY_DIR "${CMAKE_BINARY_DIR}/xoreos-tools"
    DOWNLOAD_COMMAND ""
    UPDATE_COMMAND ""
    CMAKE_ARGS "-DCMAKE_BUILD_TYPE:STRING=${CMAKE_BUILD_TYPE}" -DCMAKE_POLICY_VERSION_MINIMUM=3.5
    INSTALL_COMMAND ""
  )
endif()
