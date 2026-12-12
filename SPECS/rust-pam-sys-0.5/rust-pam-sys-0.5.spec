# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name pam-sys
%global full_version 0.5.6
%global pkgname pam-sys-0.5

Name:           rust-pam-sys-0.5
Version:        0.5.6
Release:        %autorelease
Summary:        Rust crate "pam-sys"
License:        MIT OR Apache-2.0
URL:            https://github.com/1wilkens/pam-sys
#!RemoteAsset:  sha256:cd4858311a097f01a0006ef7d0cd50bca81ec430c949d7bf95cbefd202282434
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(libc-0.2/default) >= 0.2.39

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "pam-sys"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
