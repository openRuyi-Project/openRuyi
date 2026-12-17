# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: CHEN Xuan <chenxuan@iscas.ac.cn>
# SPDX-FileContributor: Yifan Xu <xuyifan@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global llvm_maj_ver 23

# ROCclr loads comgr at run time by soversion, so this needs to be checked when
# updating this package as it's used for the comgr requires for opencl and hip:
%global comgr_maj_api_ver 3
# See the file "rocclr/device/comgrctx.cpp" for reference:
# https://github.com/ROCm-Developer-Tools/ROCclr/blob/develop/device/comgrctx.cpp#L62

%global rocm_major 7
%global rocm_minor 14
%global rocm_patch 1
%global rocm_release %{rocm_major}.%{rocm_minor}
%global rocm_version %{rocm_release}.%{rocm_patch}
%global upstreamname clr

Name:           rocclr
Version:        %{rocm_version}
Release:        %autorelease
Summary:        ROCm Compute Language Runtime
License:        MIT
URL:            https://github.com/ROCm/rocm-systems
#!RemoteAsset:  sha256:c667d644a52b1cbcb4cd12687aa2b79c6a1d5c1c1a4467ea057d7b2e7b369364
Source0:        %{url}/releases/download/therock-%{version}/%{upstreamname}.tar.gz
#!RemoteAsset:  sha256:30b71e77b8ff27fc4916d6c5b249952490d39519b793c710299d26ef7c3e4214
Source1:        %{url}/releases/download/therock-%{version}/hip.tar.gz
BuildSystem:    cmake

BuildOption(conf):  -DCMAKE_CXX_COMPILER=%{rocmllvm_bindir}/clang++
BuildOption(conf):  -DCMAKE_C_COMPILER=%{rocmllvm_bindir}/clang
BuildOption(conf):  -DCMAKE_AR=%{rocmllvm_bindir}/llvm-ar
BuildOption(conf):  -DCMAKE_RANLIB=%{rocmllvm_bindir}/llvm-ranlib
BuildOption(conf):  -DCMAKE_LINKER=%{rocmllvm_bindir}/ld.lld
BuildOption(conf):  -DCMAKE_PROGRAM_PATH=%{rocmllvm_bindir}
BuildOption(conf):  -DHIP_COMMON_DIR=%{_builddir}/%{buildsubdir}/hip
BuildOption(conf):  -DHIPCC_BIN_DIR=%{_bindir}
BuildOption(conf):  -DHIP_COMPILER=hipcc
BuildOption(conf):  -DHIP_PLATFORM=amd
BuildOption(conf):  -DROCM_PATH=%{_prefix}
BuildOption(conf):  -DBUILD_ICD=OFF
BuildOption(conf):  -DCLR_BUILD_HIP=ON
BuildOption(conf):  -DCLR_BUILD_OCL=OFF
BuildOption(conf):  -DFILE_REORG_BACKWARD_COMPATIBILITY=OFF
BuildOption(conf):  -DHIP_ENABLE_ROCPROFILER_REGISTER=OFF
BuildOption(conf):  -DUSE_PROF_API=ON
BuildOption(conf):  -DCMAKE_PREFIX_PATH=%{rocmllvm_cmakedir}/..

BuildRequires:  clang(major) = %{llvm_maj_ver}
BuildRequires:  cmake
BuildRequires:  cmake(amd_comgr)
BuildRequires:  cmake(hsa-runtime64) >= 1.21
BuildRequires:  llvm-devel(major) = %{llvm_maj_ver}
BuildRequires:  llvm-static(major) = %{llvm_maj_ver}
BuildRequires:  cmake(rocprofiler-register)
BuildRequires:  hipcc
BuildRequires:  lld(major) = %{llvm_maj_ver}
BuildRequires:  perl
BuildRequires:  pkgconfig(libffi)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(numa)
BuildRequires:  pkgconfig(opengl)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  python3dist(cppheaderparser)
BuildRequires:  rocm-llvm-macros

%patchlist
# Add riscv64 support
2001-fix-riscv64-abi.patch
2002-add-lp64d-target-to-llvm-mc.patch
2003-avoid-noinline-macro-pollution.patch

%description
ROCm Compute Language Runtime

%package     -n rocm-hip
Summary:        ROCm HIP platform and device tool
Requires:       comgr(major) = %{comgr_maj_api_ver}
Requires:       hipcc

%description -n rocm-hip
HIP is a C++ Runtime API and Kernel Language that allows developers to create
portable applications for AMD and NVIDIA GPUs from the same source code.

%package     -n rocm-hip-devel
Summary:        ROCm HIP development package
Requires:       rocm-hip = %{version}-%{release}
Requires:       rocm-comgr-devel
Requires:       rocr-runtime-devel >= %{rocm_release}

%description -n rocm-hip-devel
ROCm HIP development package.

%prep
%autosetup -N -a 1 -n %{upstreamname}

# ROCclr patches
%autopatch -p1

# Disable RPATH
# https://github.com/ROCm-Developer-Tools/hipamd/issues/22
sed -i '/INSTALL_RPATH/d' \
    opencl/tools/clinfo/CMakeLists.txt hipamd/CMakeLists.txt

# Upstream doesn't want OpenCL sonames because they don't guarantee API/ABI.
# For distributions, SOVERSION can be major.minor (i.e. rocm_release) as rocm patch
# releases are very unlikely to break anything:
echo "set_target_properties(amdocl PROPERTIES VERSION %{version} SOVERSION %rocm_release)" \
    >> opencl/amdocl/CMakeLists.txt
echo "libamdocl64.so.%{rocm_release}" > opencl/config/amdocl64.icd
echo "set_target_properties(cltrace PROPERTIES VERSION %{version} SOVERSION %rocm_release)" \
    >> opencl/tools/cltrace/CMakeLists.txt

# Clean up unused bundled code
# Only keep opencl2.2 headers as are they needed for now:
ls -d opencl/khronos/* | grep -v headers | xargs rm -r
ls -d opencl/khronos/headers/* | grep -v opencl2.2 | xargs rm -r
# Unused opencl 2.2 test code:
rm -r opencl/khronos/headers/opencl2.2/tests/

# Don't change default C FLAGS and CXX FLAGS:
sed -i '/CMAKE_C.*_FLAGS/d' hipamd/src/CMakeLists.txt

# Stop cmake from trying to install HIPCC again:
sed -i "/install(PROGRAMS.*{[Hh][Ii][Pp][Cc]/d" hipamd/CMakeLists.txt

# Use cpack is not needed when we are doing the packaging here
# Gets confused on TW
sed -i -e 's@add_subdirectory(packaging)@#add_subdirectory(packaging)@' hipamd/CMakeLists.txt
sed -i -e 's@add_subdirectory(packaging)@#add_subdirectory(packaging)@' opencl/CMakeLists.txt

# Disable Clang's implicit HIP runtime lookup (which assumes prefix/lib);
# the CMake targets already link against libamdhip64 in %{_libdir}.
sed -i 's/--hip-link/--hip-link -no-hip-rt/g' hipamd/hip-config-amd.cmake.in
sed -i 's/--hip-link>/--hip-link;-no-hip-rt>/g' hip/hip-lang-config.cmake.in

# Query the host compiler-rt library with clang++ directly, since hipcc
# overrides the host target triple and returns the wrong library path.
sed -i 's|${HIP_CXX_COMPILER} -print-libgcc-file-name|%{_libdir}/llvm%{llvm_maj_ver}/bin/clang++ -print-libgcc-file-name|' hipamd/hip-config-amd.cmake.in

# cmake version
sed -i -e 's@cmake_minimum_required(VERSION 3.3)@cmake_minimum_required(VERSION 3.5)@' hipamd/src/hiprtc/cmake/hiprtc-config.cmake.in

%install -a
# TODO send upstream a patch, libhip should be installed with cmake's 'TARGETS'
chmod 755 %{buildroot}%{_libdir}/lib*.so*

# Unnecessary file and is not FHS compliant:
rm %{buildroot}%{_libdir}/.hipInfo

# Install helper tools manually since we disable upstream's packaging/ subdir above.
install -m 0755 hip/bin/hipdemangleatp \
    hip/bin/hipcc_cmake_linker_helper %{buildroot}%{_bindir}/

rm -f %{buildroot}%{_prefix}/share/doc/packages/rocclr*/LICENSE.md
rm -f %{buildroot}%{_prefix}/share/doc/opencl*/LICENSE.md
rm -f %{buildroot}%{_prefix}/share/doc/hip-asan/LICENSE.md
rm -f %{buildroot}%{_prefix}/share/doc/hip/LICENSE.md

%files -n rocm-hip
%license hipamd/LICENSE.md
%{_libdir}/libamdhip64.so.%{rocm_major}{,.*}
%{_libdir}/libhiprtc.so.%{rocm_major}{,.*}
%{_libdir}/libhiprtc-builtins.so.%{rocm_major}{,.*}
%{_datadir}/hip

%files -n rocm-hip-devel
%{_libdir}/libamdhip64.so
%{_libdir}/libhiprtc.so
%{_libdir}/libhiprtc-builtins.so
%{_libdir}/cmake/hip*
%{_bindir}/hrr-playback
%{_bindir}/hipdemangleatp
%{_bindir}/hipcc_cmake_linker_helper
%{_includedir}/hip
%{_includedir}/hip_prof_str.h

%changelog
%autochangelog
