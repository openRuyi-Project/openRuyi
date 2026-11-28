# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname rpds-py
%global pypi_name rpds_py

Name:           python-%{srcname}
Version:        2026.6.3
Release:        %autorelease
Summary:        Python bindings to Rust's persistent data structures
License:        MIT
URL:            https://github.com/crate-py/rpds
#!RemoteAsset:  sha256:1cebd1337c242e4ec2293e541f712b2da849b29f48f0c293684b71c0632625d4
Source0:        https://files.pythonhosted.org/packages/source/r/%{srcname}/%{pypi_name}-%{version}.tar.gz
BuildSystem:    pyproject

BuildOption(install):  rpds

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(maturin)
BuildRequires:  python3dist(pip)
BuildRequires:  rust
BuildRequires:  rust-rpm-macros
# TakoPack-generated dependencies.
BuildRequires:  crate(archery-1/default) >= 1.2.2
BuildRequires:  crate(pyo3-0.29/default) >= 0.29.0
BuildRequires:  crate(pyo3-0.29/extension-module) >= 0.29.0
BuildRequires:  crate(rpds-1/default) >= 1.2.1

Provides:       python3-%{srcname} = %{version}-%{release}
Provides:       python3-%{srcname}%{?_isa} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
rpds-py provides Python bindings to Rust's persistent data structures.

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
%doc README.rst
%license LICENSE

%changelog
%autochangelog
