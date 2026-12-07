# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name bytestring
%global full_version 1.6.1
%global pkgname bytestring-1

Name:           rust-bytestring-1
Version:        1.6.1
Release:        %autorelease
Summary:        Rust crate "bytestring"
License:        MIT OR Apache-2.0
URL:            https://actix.rs
#!RemoteAsset:  sha256:07acef387a61fe24ed2ee3924f1fe89ac9f4b862dfd72b110109133158d7f9f8
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bytes-1) >= 1.9.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "bytestring"

%package     -n %{name}+serde
Summary:        UTF-8 encoded read-only string using `Bytes` as storage - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-core-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust bytestring crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+simd
Summary:        UTF-8 encoded read-only string using `Bytes` as storage - feature "simd"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(simdutf8-0.1) >= 0.1.0
Provides:       crate(%{pkgname}/simd) = %{version}

%description -n %{name}+simd
This metapackage enables feature "simd" for the Rust bytestring crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+std
Summary:        UTF-8 encoded read-only string using `Bytes` as storage - feature "std"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(simdutf8-0.1/std) >= 0.1.0
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+std
This metapackage enables feature "std" for the Rust bytestring crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
