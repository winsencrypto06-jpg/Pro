#!/bin/bash
# Reproduce in a new directory with CMake 3.31.6, GCC 14 and Ninja on Debian 13.
set -eu
sha=d987c07e7779c0cc4350c9e742eb58a33a426a18c0b9066176d3524f74ac658b
mkdir upstream
curl -fsSL --retry 2 https://codeload.github.com/google/swiftshader/tar.gz/7a9a492a38b7c701f7c96a15a76046aed8f8c0c3 -o upstream.tar.gz
echo "$sha  upstream.tar.gz" | sha256sum -c -
tar -xzf upstream.tar.gz --strip-components=1 -C upstream
python fetch.py
cat > upstream/third_party/llvm-10.0/CMakeLists.txt <<'EOF'
add_library(llvm SHARED IMPORTED GLOBAL)
set_target_properties(llvm PROPERTIES
  IMPORTED_LOCATION "${CMAKE_SOURCE_DIR}/../toolchain/lib/libLLVM-10.so"
  INTERFACE_INCLUDE_DIRECTORIES "${CMAKE_SOURCE_DIR}/../toolchain/include")
EOF
sed -i '/^add_library(vk_base INTERFACE)/a target_compile_definitions(vk_base INTERFACE "SWIFTSHADER_LEGACY_PRECISION=true")' upstream/CMakeLists.txt
cat >> upstream/src/Vulkan/CMakeLists.txt <<'EOF'

# Chrome 131's Vulkan/BUILD.gn, only recompiling affected files.
set_source_files_properties(VkSampler.cpp VkMemory.cpp PROPERTIES COMPILE_DEFINITIONS "SWIFTSHADER_HIGH_PRECISION_FILTERING;SWIFTSHADER_ZERO_INITIALIZE_DEVICE_MEMORY")
EOF
python precision.py
python exact.py
if test -e use_preview13; then
    python ../preview13/apply.py
    python ../preview13/pool.py 3
    if test -f ../preview13/compile_policy.py; then python ../preview13/compile_policy.py;fi
elif test -e use_extra_passes; then python opt.py; fi
bash config.sh
ninja -C build -j "${JOBS:-2}" vk_swiftshader
sha256sum build/libvk_swiftshader.so toolchain/lib/libLLVM-10.so
