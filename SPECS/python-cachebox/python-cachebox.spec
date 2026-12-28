# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname cachebox

Name:           python-%{srcname}
Version:        5.2.3
Release:        %autorelease
Summary:        Rust-backed caching and memoization for Python
License:        MIT
URL:            https://github.com/awolverp/cachebox
#!RemoteAsset:  sha256:b1f68246685aa739bbbd2734befb1465363a1e1042407c154feadb065f17a099
Source0:        https://files.pythonhosted.org/packages/source/c/%{srcname}/%{srcname}-%{version}.tar.gz
BuildSystem:    pyproject

BuildOption(install):  -l %{srcname}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  cargo
BuildRequires:  rust
BuildRequires:  rust-rpm-macros
# TakoPack-generated dependencies.
BuildRequires:  crate(cfg-if-1/default) >= 1.0.3
BuildRequires:  crate(fastrand-2/default) >= 2.3.0
BuildRequires:  crate(hashbrown-0.14/inline-more) >= 0.14.5
BuildRequires:  crate(hashbrown-0.14/raw) >= 0.14.5
BuildRequires:  crate(parking-lot-0.12/default) >= 0.12.5
BuildRequires:  crate(pyo3-0.27/extension-module) >= 0.27.1
BuildRequires:  crate(pyo3-0.27/generate-import-lib) >= 0.27.1
BuildRequires:  crate(pyo3-0.27/macros) >= 0.27.1
BuildRequires:  crate(pyo3-build-config-0.27) >= 0.27.1
BuildRequires:  crate(pyo3-build-config-0.27/resolve-config) >= 0.27.1
# Additional dependencies required by OBS builds.
BuildRequires:  crate(mimalloc-0.1) >= 0.1.48

Provides:       python3-%{srcname} = %{version}-%{release}
Provides:       python3-%{srcname}%{?_isa} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
Cachebox provides Python cache mappings and memoization decorators implemented in Rust.

%prep -a
# Cargo resolves optional features even with the system allocator.
# mimalloc 0.1.52 uses v3 by default and no longer exposes the v3 feature.
sed -i '/^\[dependencies.mimalloc\]/,/^$/s/"v3", //' Cargo.toml
%rust_setup_registry
rm -f Cargo.lock

%generate_buildrequires
%pyproject_buildrequires

%build -p
# PyO3 0.27 supports newer CPython releases through the stable ABI.
export PYO3_USE_ABI3_FORWARD_COMPATIBILITY=1

%files -f %{pyproject_files}
%license LICENSE
%doc README.md

%changelog
%autochangelog
