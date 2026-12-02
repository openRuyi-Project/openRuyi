# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name tinystr
%global full_version 0.8.5
%global pkgname tinystr-0.8

Name:           rust-tinystr-0.8
Version:        0.8.5
Release:        %autorelease
Summary:        Rust crate "tinystr"
License:        Unicode-3.0
URL:            https://github.com/unicode-org/icu4x
#!RemoteAsset:  sha256:abc840c238154d58f9e86b2792261edfde565a17696e1cda1a449de27979801a
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(displaydoc-0.2) >= 0.2.3

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description
Source code for takopackized Rust crate "tinystr"

%package     -n %{name}+alloc
Summary:        Small ASCII-only bounded length string representation - feature "alloc" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-core-1/alloc) >= 1.0.220
Requires:       crate(zerovec-0.11/alloc) >= 0.11.9
Provides:       crate(%{pkgname}/alloc) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+alloc
This metapackage enables feature "alloc" for the Rust tinystr crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%package     -n %{name}+databake
Summary:        Small ASCII-only bounded length string representation - feature "databake"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(databake-0.2) >= 0.2.0
Provides:       crate(%{pkgname}/databake) = %{version}

%description -n %{name}+databake
This metapackage enables feature "databake" for the Rust tinystr crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Small ASCII-only bounded length string representation - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-core-1) >= 1.0.220
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust tinystr crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+zerovec
Summary:        Small ASCII-only bounded length string representation - feature "zerovec"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zerovec-0.11) >= 0.11.9
Provides:       crate(%{pkgname}/zerovec) = %{version}

%description -n %{name}+zerovec
This metapackage enables feature "zerovec" for the Rust tinystr crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
