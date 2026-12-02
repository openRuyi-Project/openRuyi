# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name yoke
%global full_version 0.8.4
%global pkgname yoke-0.8

Name:           rust-yoke-0.8
Version:        0.8.4
Release:        %autorelease
Summary:        Rust crate "yoke"
License:        Unicode-3.0
URL:            https://github.com/unicode-org/icu4x
#!RemoteAsset:  sha256:417ef3fcf6c300b7dbd25c85531a746931c02ad536f3cf4786ed1e88223340b3
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(stable-deref-trait-1) >= 1.2.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/serde) = %{version}

%description
Source code for takopackized Rust crate "yoke"

%package     -n %{name}+alloc
Summary:        Abstraction allowing borrowed data to be carried along with the backing data it borrows from - feature "alloc"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(stable-deref-trait-1/alloc) >= 1.2.0
Requires:       crate(zerofrom-0.1/alloc) >= 0.1.6
Provides:       crate(%{pkgname}/alloc) = %{version}

%description -n %{name}+alloc
This metapackage enables feature "alloc" for the Rust yoke crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        Abstraction allowing borrowed data to be carried along with the backing data it borrows from - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(%{pkgname}/zerofrom) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust yoke crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+derive
Summary:        Abstraction allowing borrowed data to be carried along with the backing data it borrows from - feature "derive"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(yoke-derive-0.8) >= 0.8.4
Requires:       crate(zerofrom-0.1/derive) >= 0.1.6
Provides:       crate(%{pkgname}/derive) = %{version}

%description -n %{name}+derive
This metapackage enables feature "derive" for the Rust yoke crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+zerofrom
Summary:        Abstraction allowing borrowed data to be carried along with the backing data it borrows from - feature "zerofrom"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zerofrom-0.1) >= 0.1.6
Provides:       crate(%{pkgname}/zerofrom) = %{version}

%description -n %{name}+zerofrom
This metapackage enables feature "zerofrom" for the Rust yoke crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
