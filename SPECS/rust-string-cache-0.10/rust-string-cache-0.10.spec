# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name string_cache
%global full_version 0.10.0
%global pkgname string-cache-0.10

Name:           rust-string-cache-0.10
Version:        0.10.0
Release:        %autorelease
Summary:        String interning library for Rust
License:        MIT OR Apache-2.0
URL:            https://github.com/servo/string-cache
#!RemoteAsset:  sha256:daf8762eb74d0e3b53126a15f88db5de3c8ee98cd3b5e3b58c1a9e21c6438873
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

# Omit optional integrations without packaged dependencies.
Patch2001:      2001-disable-unavailable-features.patch

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}

Requires:       crate(new-debug-unreachable-1/default) >= 1.0.2
Requires:       crate(parking-lot-0.12/default) >= 0.12.0
Requires:       crate(phf-shared-0.14/default) >= 0.14.0
Requires:       crate(precomputed-hash-0.1/default) >= 0.1.0

%description
string_cache interns strings as atoms and supports both dynamically
interned strings and sets of strings known at compile time.

%package     -n %{name}+serde
Summary:        Rust string_cache feature "serde" and 2 more
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/serde) = %{version}
Provides:       crate(%{pkgname}/serde-support) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/default) >= 1.0.0

%description -n %{name}+serde
This package pulls in the dependencies for the "serde" feature of the
string_cache crate.

It also provides the "default" and "serde_support" features.

%files
%license LICENSE-APACHE
%license LICENSE-MIT
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
