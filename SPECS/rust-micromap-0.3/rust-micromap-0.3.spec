# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name micromap
%global full_version 0.3.0
%global pkgname micromap-0.3

Name:           rust-micromap-0.3
Version:        0.3.0
Release:        %autorelease
Summary:        Rust crate "micromap"
License:        MIT
URL:            https://github.com/yegor256/micromap
#!RemoteAsset:  sha256:c2a86d3146ed3995b5913c414f6664344b9617457320782e64f0bb44afd49d74
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description
Source code for takopackized Rust crate "micromap"

%package     -n %{name}+serde
Summary:        Fastest alternative to HashMap, for maps smaller than 20 keys - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1) >= 1.0.228
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust micromap crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
