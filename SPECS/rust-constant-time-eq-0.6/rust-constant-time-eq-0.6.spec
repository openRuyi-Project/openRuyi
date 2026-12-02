# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name constant_time_eq
%global full_version 0.6.2
%global pkgname constant-time-eq-0.6

Name:           rust-constant-time-eq-0.6
Version:        0.6.2
Release:        %autorelease
Summary:        Rust crate "constant_time_eq"
License:        CC0-1.0 OR MIT-0 OR Apache-2.0
URL:            https://codeberg.org/cesarb/constant_time_eq
#!RemoteAsset:  sha256:144e7f1de087984240b7816d47f698b414979faa6f40839c5b86d6bd47db57b7
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(rustversion-1) >= 1.0.6

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description
Source code for takopackized Rust crate "constant_time_eq"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
