# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name const-random
%global full_version 0.1.20
%global pkgname const-random-0.1

Name:           rust-const-random-0.1
Version:        0.1.20
Release:        %autorelease
Summary:        Rust crate "const-random"
License:        MIT OR Apache-2.0
URL:            https://github.com/tkaitchuck/constrandom
#!RemoteAsset:  sha256:d38d4bb3e79c716fd0330d8da84171b0135e59e01076e99f22b75a64c56e952c
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(const-random-macro-0.1/default) >= 0.1.17

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "const-random"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
