# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name icu_locale_core
%global full_version 2.4.0
%global pkgname icu-locale-core-2

Name:           rust-icu-locale-core-2
Version:        2.4.0
Release:        %autorelease
Summary:        Rust crate "icu_locale_core"
License:        Unicode-3.0
URL:            https://icu4x.unicode.org
#!RemoteAsset:  sha256:25d29b57c17c6528d0dc4c2141cfa2d08200465acb537a3909c8b9b8a4a984c0
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(displaydoc-0.2) >= 0.2.3
Requires:       crate(litemap-0.8) >= 0.8.0
Requires:       crate(tinystr-0.8) >= 0.8.5
Requires:       crate(writeable-0.6) >= 0.6.4

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "icu_locale_core"

%package     -n %{name}+alloc
Summary:        API for managing Unicode Language and Locale Identifiers - feature "alloc"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(litemap-0.8/alloc) >= 0.8.0
Requires:       crate(serde-1/alloc) >= 1.0.220
Requires:       crate(serde-1/derive) >= 1.0.220
Requires:       crate(tinystr-0.8/alloc) >= 0.8.5
Requires:       crate(writeable-0.6/alloc) >= 0.6.4
Provides:       crate(%{pkgname}/alloc) = %{version}

%description -n %{name}+alloc
This metapackage enables feature "alloc" for the Rust icu_locale_core crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+databake
Summary:        API for managing Unicode Language and Locale Identifiers - feature "databake"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(databake-0.2/derive) >= 0.2.0
Provides:       crate(%{pkgname}/databake) = %{version}

%description -n %{name}+databake
This metapackage enables feature "databake" for the Rust icu_locale_core crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        API for managing Unicode Language and Locale Identifiers - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/derive) >= 1.0.220
Requires:       crate(tinystr-0.8/serde) >= 0.8.5
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust icu_locale_core crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+zerovec
Summary:        API for managing Unicode Language and Locale Identifiers - feature "zerovec"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tinystr-0.8/zerovec) >= 0.8.5
Requires:       crate(zerovec-0.11) >= 0.11.9
Provides:       crate(%{pkgname}/zerovec) = %{version}

%description -n %{name}+zerovec
This metapackage enables feature "zerovec" for the Rust icu_locale_core crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
