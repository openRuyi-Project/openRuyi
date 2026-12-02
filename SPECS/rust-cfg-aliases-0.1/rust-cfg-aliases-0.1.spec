# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name cfg_aliases
%global full_version 0.1.1
%global pkgname cfg-aliases-0.1

Name:           rust-cfg-aliases-0.1
Version:        0.1.1
Release:        %autorelease
Summary:        Rust crate "cfg_aliases"
License:        MIT
URL:            https://github.com/katharostech/cfg_aliases
#!RemoteAsset:  sha256:fd16c4719339c4530435d38e511904438d07cce7950afa3718a84ac36c10e89e
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "cfg_aliases"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
