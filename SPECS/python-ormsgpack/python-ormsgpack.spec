# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Kimmy <yucheng.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname ormsgpack

Name:           python-%{srcname}
Version:        1.13.1
Release:        %autorelease
Summary:        Fast Python MessagePack library
License:        Apache-2.0 OR MIT
URL:            https://github.com/ormsgpack/ormsgpack
VCS:            git:https://github.com/ormsgpack/ormsgpack.git
#!RemoteAsset:  sha256:803143ae0ab68e55baa14967595332e5c372b7f27f1ddf1b5b115329b17ccc41
Source0:        https://files.pythonhosted.org/packages/source/o/%{srcname}/%{srcname}-%{version}.tar.gz
BuildSystem:    pyproject

BuildOption(install):  -l %{srcname}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  rust
BuildRequires:  rust-rpm-macros
BuildRequires:  python3dist(maturin)
BuildRequires:  python3dist(pip)
BuildRequires:  crate(ahash-0.8) >= 0.8.0
BuildRequires:  crate(chrono-0.4) >= 0.4.45
BuildRequires:  crate(half-2) >= 2.6.0
BuildRequires:  crate(itoa-1) >= 1.0.0
BuildRequires:  crate(pyo3-0.30/extension-module) >= 0.30.1
BuildRequires:  crate(pyo3-0.30/macros) >= 0.30.1
BuildRequires:  crate(pyo3-build-config-0.30) >= 0.30.1
BuildRequires:  crate(serde-1) >= 1.0.0
BuildRequires:  crate(serde-bytes-0.11/std) >= 0.11.19
BuildRequires:  crate(simdutf8-0.1/std) >= 0.1.5
BuildRequires:  crate(smallvec-1/union) >= 1.15.0
BuildRequires:  crate(smallvec-1/write) >= 1.15.0

Provides:       python3-%{srcname} = %{version}-%{release}
Provides:       python3-%{srcname}%{?_isa} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
ormsgpack is a fast MessagePack serialization library for Python.

%prep -a
%rust_setup_registry
rm -f Cargo.lock

%build -p
%ifarch riscv64
# Work around rustc SIGSEGV while compiling pyo3 under release optimization.
export RUST_MIN_STACK=33554432
export CARGO_BUILD_JOBS=1
export CARGO_PROFILE_RELEASE_OPT_LEVEL=1
export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=256
%endif

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc README.md
%license LICENSE-APACHE LICENSE-MIT

%changelog
%autochangelog
