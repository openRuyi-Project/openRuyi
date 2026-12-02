# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name typed-path
%global full_version 0.13.0
%global pkgname typed-path-0.13

Name:           rust-typed-path-0.13
Version:        0.13.0
Release:        %autorelease
Summary:        Rust crate "typed-path"
License:        MIT OR Apache-2.0
URL:            https://github.com/chipsenkbeil/typed-path
#!RemoteAsset:  sha256:9ce898823d8cd0f028662d2f349694b1af0a5cc9be83f1d213a00d3147445e1e
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/nightly-wasip2) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description
Source code for takopackized Rust crate "typed-path"

%package     -n %{name}+serde
Summary:        Provides typed variants of Path and PathBuf for Unix and Windows - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-core-1/alloc) >= 1.0.0
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust typed-path crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
