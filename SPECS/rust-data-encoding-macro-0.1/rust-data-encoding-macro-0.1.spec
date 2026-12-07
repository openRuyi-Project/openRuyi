# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name data-encoding-macro
%global full_version 0.1.20
%global pkgname data-encoding-macro-0.1

Name:           rust-data-encoding-macro-0.1
Version:        0.1.20
Release:        %autorelease
Summary:        Rust crate "data-encoding-macro"
License:        MIT
URL:            https://github.com/ia0/data-encoding
#!RemoteAsset:  sha256:3259c913752a86488b501ed8680446a5ed2d5aeac6e596cb23ba3800768ea32c
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(data-encoding-2) >= 2.11.0
Requires:       crate(data-encoding-macro-internal-0.1/default) >= 0.1.18

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "data-encoding-macro"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
