# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gag
%global full_version 1.0.0
%global pkgname gag-1

Name:           rust-gag-1
Version:        1.0.0
Release:        %autorelease
Summary:        Rust crate "gag"
License:        MIT
URL:            https://github.com/Stebalien/gag-rs
#!RemoteAsset:  sha256:a713bee13966e9fbffdf7193af71d54a6b35a0bb34997cd6c9519ebeb5005972
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(filedescriptor-0.8/default) >= 0.8.0
Requires:       crate(tempfile-3/default) >= 3.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Currently only *nix operating systems are supported.
Source code for takopackized Rust crate "gag"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
