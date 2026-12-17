# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name rpassword
%global full_version 5.0.1
%global pkgname rpassword-5

Name:           rust-rpassword-5
Version:        5.0.1
Release:        %autorelease
Summary:        Rust crate "rpassword"
License:        Apache-2.0
URL:            https://github.com/conradkleinespel/rpassword
#!RemoteAsset:  sha256:ffc936cf8a7ea60c58f030fd36a612a48f440610214dc54bc36431f9ea0c3efb
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(libc-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "rpassword"

%prep -a
# Drop the Windows-only winapi dependency; it is never used on openRuyi.
sed -i '/^\[target\."cfg(windows)"\.dependencies\.winapi\]$/,$d' Cargo.toml

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
