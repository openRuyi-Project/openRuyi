# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name windows-core
%global full_version 0.59.0
%global pkgname windows-core-0.59

Name:           rust-windows-core-0.59
Version:        0.59.0
Release:        %autorelease
Summary:        Rust crate "windows-core"
License:        MIT OR Apache-2.0
URL:            https://github.com/microsoft/windows-rs
#!RemoteAsset:  sha256:810ce18ed2112484b0d4e15d022e5f598113e220c53e373fb31e67e21670c1ce
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(windows-implement-0.59/default) >= 0.59.0
Requires:       crate(windows-interface-0.59/default) >= 0.59.0
Requires:       crate(windows-result-0.3) >= 0.3.0
Requires:       crate(windows-strings-0.3) >= 0.3.0
Requires:       crate(windows-targets-0.53/default) >= 0.53.0

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "windows-core"

%package     -n %{name}+std
Summary:        Rust for Windows - feature "std" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(windows-result-0.3/std) >= 0.3.0
Requires:       crate(windows-strings-0.3/std) >= 0.3.0
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+std
This metapackage enables feature "std" for the Rust windows-core crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
