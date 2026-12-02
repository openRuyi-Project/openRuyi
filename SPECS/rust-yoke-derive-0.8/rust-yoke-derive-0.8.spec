# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name yoke-derive
%global full_version 0.8.4
%global pkgname yoke-derive-0.8

Name:           rust-yoke-derive-0.8
Version:        0.8.4
Release:        %autorelease
Summary:        Rust crate "yoke-derive"
License:        Unicode-3.0
URL:            https://github.com/unicode-org/icu4x
#!RemoteAsset:  sha256:ec8ebde2db3681e8c9980cc27822030e68752690ddfa9473e739aeb4dbde6d71
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(proc-macro2-1/default) >= 1.0.61
Requires:       crate(quote-1/default) >= 1.0.44
Requires:       crate(syn-3/default) >= 3.0.0
Requires:       crate(syn-3/fold) >= 3.0.0
Requires:       crate(syn-3/visit) >= 3.0.0
Requires:       crate(synstructure-0.14/default) >= 0.14.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "yoke-derive"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
