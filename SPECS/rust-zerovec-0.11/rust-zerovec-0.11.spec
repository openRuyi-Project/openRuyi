# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name zerovec
%global full_version 0.11.9
%global pkgname zerovec-0.11

Name:           rust-zerovec-0.11
Version:        0.11.9
Release:        %autorelease
Summary:        Rust crate "zerovec"
License:        Unicode-3.0
URL:            https://github.com/unicode-org/icu4x
#!RemoteAsset:  sha256:f58a2799cfe9a1670c7ea8edbd52ef8edb93cb37a7f83bf31ba9e35d9dae6a40
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(zerofrom-0.1) >= 0.1.6

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description
Source code for takopackized Rust crate "zerovec"

%package     -n %{name}+alloc
Summary:        Zero-copy vector backed by a byte array - feature "alloc"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/alloc) >= 1.0.220
Requires:       crate(serde-1/derive) >= 1.0.220
Provides:       crate(%{pkgname}/alloc) = %{version}

%description -n %{name}+alloc
This metapackage enables feature "alloc" for the Rust zerovec crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+databake
Summary:        Zero-copy vector backed by a byte array - feature "databake"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(databake-0.2/derive) >= 0.2.0
Provides:       crate(%{pkgname}/databake) = %{version}

%description -n %{name}+databake
This metapackage enables feature "databake" for the Rust zerovec crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+derive
Summary:        Zero-copy vector backed by a byte array - feature "derive"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zerovec-derive-0.11) >= 0.11.7
Provides:       crate(%{pkgname}/derive) = %{version}

%description -n %{name}+derive
This metapackage enables feature "derive" for the Rust zerovec crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+hashmap
Summary:        Zero-copy vector backed by a byte array - feature "hashmap"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(twox-hash-2/xxhash64) >= 2.0.0
Provides:       crate(%{pkgname}/hashmap) = %{version}

%description -n %{name}+hashmap
This metapackage enables feature "hashmap" for the Rust zerovec crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+schemars
Summary:        Zero-copy vector backed by a byte array - feature "schemars"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(schemars-1) >= 1.0.4
Provides:       crate(%{pkgname}/schemars) = %{version}

%description -n %{name}+schemars
This metapackage enables feature "schemars" for the Rust zerovec crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Zero-copy vector backed by a byte array - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/derive) >= 1.0.220
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust zerovec crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+yoke
Summary:        Zero-copy vector backed by a byte array - feature "yoke"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(yoke-0.8) >= 0.8.4
Provides:       crate(%{pkgname}/yoke) = %{version}

%description -n %{name}+yoke
This metapackage enables feature "yoke" for the Rust zerovec crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
