# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: zhangjinqiang <jinqiang.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname llvmlite

Name:           python-%{srcname}
# Upgrade with python-numba - 251
Version:        0.50.0
Release:        %autorelease
Summary:        Lightweight LLVM Python binding for writing JIT compilers
License:        BSD-2-Clause AND Apache-2.0 WITH LLVM-exception
URL:            https://github.com/numba/llvmlite
#!RemoteAsset:  sha256:f2a2cd6ec9ffcc1b7147dea0d7a49efebf17a2b434e0c2844fe175999d571eb4
Source0:        https://files.pythonhosted.org/packages/source/l/%{srcname}/%{srcname}-%{version}.tar.gz
BuildSystem:    pyproject

# https://github.com/felixonmars/archriscv-packages/tree/master/python-llvmlite
# https://github.com/numba/numba/issues/6559#issuecomment-5552313478
Patch2000:      2000-riscv-jit-symbols.patch
# https://github.com/numba/llvmlite/issues/1449
Patch2001:      2001-fix-optsize-minsize-test.patch

BuildOption(install):  -l llvmlite
# libllvmlite.so is a ctypes-loaded shared library, not a CPython extension
BuildOption(check):  -e llvmlite.binding.libllvmlite

BuildRequires:  cmake
BuildRequires:  llvm22-devel
BuildRequires:  llvm22-static
BuildRequires:  pkgconfig(libffi)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(python3)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(pytest)
BuildRequires:  python3dist(setuptools)

Provides:       python3-%{srcname} = %{version}-%{release}
Provides:       python3-%{srcname}%{?_isa} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
llvmlite is a lightweight LLVM Python binding for writing JIT compilers. It
provides a Python API for generating LLVM IR and a C API wrapper around LLVM.

%generate_buildrequires
%pyproject_buildrequires

%build -p
export CMAKE_PREFIX_PATH="%{_libdir}/llvm22"
export CMAKE_ARGS="-DLLVM_DIR=%{_libdir}/llvm22/lib/cmake/llvm"
%ifarch riscv64
# The ffi CMakeLists maps AllTargetsCodeGens to every target's static library.
# The X86 archives are broken on riscv64, so link only the native target.
sed -i 's/AllTargetsCodeGens/RISCVCodeGen/g; s/AllTargetsAsmParsers/RISCVAsmParser/g' ffi/CMakeLists.txt
%endif

%check -a
%pytest -v llvmlite/tests

%files -f %{pyproject_files}
%doc README.rst
%license LICENSE
%license LICENSE.thirdparty

%changelog
%autochangelog
