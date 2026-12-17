# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: CHEN Xuan <chenxuan@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global rocm_release 7.14
%global rocm_patch   1
%global rocm_version %{rocm_release}.%{rocm_patch}

%global llvm_maj_ver 23

Name:           stinkytofu
Version:        %{rocm_version}
Release:        %autorelease
Summary:        AMD GPU assembly intermediate representation and optimization tools
License:        MIT
URL:            https://github.com/ROCm/rocm-libraries
#!RemoteAsset:  sha256:81ab7041097be82df68098eeb603b2cd5c1277960ced5a5111da82c452405ebb
Source0:        %{url}/releases/download/therock-%{version}/%{name}.tar.gz
BuildSystem:    cmake

BuildOption(conf):  -G Ninja
BuildOption(conf):  -DCMAKE_CXX_COMPILER=%{rocmllvm_bindir}/clang++
BuildOption(conf):  -DBUILD_SHARED_LIBS=ON
BuildOption(conf):  -DSTINKYTOFU_BUILD_TESTS=ON
BuildOption(conf):  -DSTINKYTOFU_BUILD_PYTHON=OFF
BuildOption(conf):  -DSTINKYTOFU_BUILD_EXAMPLES=OFF
BuildOption(check):  --output-on-failure

BuildRequires:  clang(major) = %{llvm_maj_ver}
BuildRequires:  cmake
BuildRequires:  cmake(amd_comgr)
BuildRequires:  cmake(GTest)
BuildRequires:  lld(major) = %{llvm_maj_ver}
BuildRequires:  ninja
BuildRequires:  rocm-cmake >= %{rocm_version}
BuildRequires:  rocm-llvm-macros >= %{rocm_version}

%patchlist
# Support standalone tarball builds, GNUInstallDirs layout, and exported rocISA sources
2000-cmake-support-standalone-install-layout.patch
# Include <climits> for UINT_MAX in StinkyWmmaVgprReorderPass.cpp
2001-asm-include-climits-for-uint-max.patch
# Isolate per-test temporary files in unit tests for parallel ctest
2002-tests-isolate-parallel-parser-test-files.patch

%description
StinkyTofu provides intermediate representations, instruction metadata and
optimization passes for AMD GPU assembly. It is used by the rocISA kernel
generator in hipBLASLt.

%package        devel
Summary:        Development files and rocISA conversion sources for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Headers, CMake configuration and conversion sources for building consumers
of the StinkyTofu library.

%conf -p
export PATH=%{rocmllvm_bindir}:$PATH

%files
%doc README.md
%license LICENSE.md
%{_bindir}/stinkytofu-opt
%{_bindir}/stinkytofu-check
%{_bindir}/intrinsic-compiler
%{_libdir}/libstinkytofu.so.0{,.*}
%{_libdir}/stinkytofu/

%files devel
%{_includedir}/stinkytofu/
%{_libdir}/libstinkytofu.so
%{_libdir}/cmake/stinkytofu/
%{_datadir}/stinkytofu/

%changelog
%autochangelog
