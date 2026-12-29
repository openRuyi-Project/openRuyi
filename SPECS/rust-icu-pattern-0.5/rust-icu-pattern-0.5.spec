# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name icu_pattern
%global full_version 0.5.1
%global pkgname icu-pattern-0.5

Name:           rust-icu-pattern-0.5
Version:        0.5.1
Release:        %autorelease
Summary:        Rust crate "icu_pattern"
License:        Unicode-3.0
URL:            https://github.com/unicode-org/icu4x
#!RemoteAsset:  sha256:bc43ce0e76ee8cb0482dc6e2dbb9b76278e8038f45daabf2a2877577e2ceb18f
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(displaydoc-0.2) >= 0.2.3
Requires:       crate(either-1) >= 1.9.0
Requires:       crate(writeable-0.6/either) >= 0.6.4

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/unstable) = %{version}

%description
Source code for takopackized Rust crate "icu_pattern"

%package     -n %{name}+alloc
Summary:        ICU pattern utilities - feature "alloc"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/alloc) >= 1.0.220
Requires:       crate(serde-1/derive) >= 1.0.220
Requires:       crate(writeable-0.6/alloc) >= 0.6.4
Requires:       crate(writeable-0.6/either) >= 0.6.4
Requires:       crate(zerovec-0.11/alloc) >= 0.11.9
Provides:       crate(%{pkgname}/alloc) = %{version}

%description -n %{name}+alloc
This metapackage enables feature "alloc" for the Rust icu_pattern crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+databake
Summary:        ICU pattern utilities - feature "databake"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(databake-0.2/derive) >= 0.2.0
Provides:       crate(%{pkgname}/databake) = %{version}

%description -n %{name}+databake
This metapackage enables feature "databake" for the Rust icu_pattern crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+litemap
Summary:        ICU pattern utilities - feature "litemap"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(litemap-0.8) >= 0.8.0
Provides:       crate(%{pkgname}/litemap) = %{version}

%description -n %{name}+litemap
This metapackage enables feature "litemap" for the Rust icu_pattern crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        ICU pattern utilities - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(serde-1/derive) >= 1.0.220
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust icu_pattern crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+yoke
Summary:        ICU pattern utilities - feature "yoke"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(yoke-0.8/derive) >= 0.8.4
Provides:       crate(%{pkgname}/yoke) = %{version}

%description -n %{name}+yoke
This metapackage enables feature "yoke" for the Rust icu_pattern crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+zerovec
Summary:        ICU pattern utilities - feature "zerovec"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(zerovec-0.11) >= 0.11.9
Provides:       crate(%{pkgname}/zerovec) = %{version}

%description -n %{name}+zerovec
This metapackage enables feature "zerovec" for the Rust icu_pattern crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
