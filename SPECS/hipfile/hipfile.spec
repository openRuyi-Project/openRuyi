# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: CHEN Xuan <chenxuan@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# hipFile tests are system tests that need a GPU to run
%bcond test 0

%global rocm_release 7.14
%global rocm_patch   1
%global rocm_version %{rocm_release}.%{rocm_patch}

%global llvm_maj_ver 23

Name:           hipfile
Version:        %{rocm_version}
Release:        %autorelease
Summary:        Direct-to-GPU file I/O library for ROCm
License:        MIT
URL:            https://github.com/ROCm/rocm-systems
#!RemoteAsset:  sha256:3a6ae6ef43378d2d6dab797d777e51f06bbfcf60c0d84577d1dfdcea116ece66
Source0:        %{url}/releases/download/therock-%{version}/%{name}.tar.gz
BuildSystem:    cmake

BuildOption(conf):  -G Ninja
BuildOption(conf):  -DCMAKE_C_COMPILER=%{rocmllvm_bindir}/clang
BuildOption(conf):  -DCMAKE_CXX_COMPILER=%{rocmllvm_bindir}/clang++
BuildOption(conf):  -DCMAKE_HIP_COMPILER=%{rocmllvm_bindir}/clang++
BuildOption(conf):  -DCMAKE_HIP_ARCHITECTURES=%{rocm_gpu_list_default}
BuildOption(conf):  -DCMAKE_INSTALL_LIBDIR=%{_lib}
# Upstream defaults ROCM_PATH to /opt/rocm and otherwise reads
# ${ROCM_PATH}/.info/version, which openRuyi does not provide
# (rocm-core removes it); pass both explicitly.
BuildOption(conf):  -DROCM_PATH=%{_prefix}
BuildOption(conf):  -DROCM_VERSION=%{rocm_version}
BuildOption(conf):  -DAIS_INSTALL_EXAMPLES=OFF
BuildOption(conf):  -DBUILD_TESTING=%{?with_test:ON}%{!?with_test:OFF}
# Override hip-lang::device's trailing --rtlib=compiler-rt (which looks
# under <target>-gnu while compiler-rt is installed under <target>).
BuildOption(conf):  -DCMAKE_HIP_STANDARD_LIBRARIES=-rtlib=libgcc
BuildOption(conf):  -DCMAKE_TRY_COMPILE_PLATFORM_VARIABLES=CMAKE_HIP_STANDARD_LIBRARIES

BuildRequires:  clang(major) = %{llvm_maj_ver}
BuildRequires:  clang%{llvm_maj_ver}-tools-extra
BuildRequires:  cmake
BuildRequires:  cmake(amd_comgr)
BuildRequires:  cmake(hip) >= %{rocm_version}
BuildRequires:  cmake(hsa-runtime64)
BuildRequires:  compiler-rt(major) = %{llvm_maj_ver}
BuildRequires:  lld(major) = %{llvm_maj_ver}
BuildRequires:  llvm(major) = %{llvm_maj_ver}
BuildRequires:  ninja
BuildRequires:  pkgconfig(mount)
BuildRequires:  rocm-cmake
BuildRequires:  rocm-device-libs
BuildRequires:  rocm-llvm-macros
%if %{with test}
BuildRequires:  cmake(GTest)
%endif

# ais-check uses #!/usr/bin/env python3; rpmbuild only auto-requires
# /usr/bin/env, so declare the interpreter explicitly.
Requires:       python3

%global _description %{expand:
hipFile is AMD's Infinity Storage library that provides direct-to-GPU
I/O for the ROCm platform. The library provides C APIs for synchronous,
asynchronous, and batch I/O operations, and automatically falls back to
POSIX I/O when operations are unable to use the direct-to-GPU path.
}

%description
%{_description}

%package        devel
Summary:        Libraries and headers for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       cmake(hip)

%description    devel
%{_description}

%conf -p
export PATH=%{rocmllvm_bindir}:$PATH
export ROCM_PATH=%{_prefix}
# Pass full host triple for LLVM 23 device bundling.
export HIPFLAGS="--target=%{_target_cpu}-openruyi-linux-gnu $HIPFLAGS"

%install -a
rm -f %{buildroot}%{_datadir}/doc/%{name}/LICENSE.md

%check
%if %{with test}
%ctest
%endif

%files
%license LICENSE.md
%doc README.md
%{_bindir}/ais-check
%{_bindir}/ais-stats
%{_libdir}/libhipfile.so.0{,.*}

%files devel
%{_includedir}/hipfile.h
%{_includedir}/hipfile-api-trace.h
%{_libdir}/cmake/hipfile/
%{_libdir}/libhipfile.so

%changelog
%autochangelog
