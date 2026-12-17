# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name enquote
%global full_version 1.1.0
%global pkgname enquote-1

Name:           rust-enquote-1
Version:        1.1.0
Release:        %autorelease
Summary:        Rust crate "enquote"
License:        Unlicense
URL:            https://github.com/reujab/enquote
#!RemoteAsset:  sha256:06c36cb11dbde389f4096111698d8b567c0720e3452fd5ac3e6b4e47e1939932
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(thiserror-1/default) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "enquote"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
