# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name mutants
%global full_version 0.0.4
%global pkgname mutants-0.0.4

Name:           rust-mutants-0.0.4
Version:        0.0.4
Release:        %autorelease
Summary:        Mutation testing attributes for cargo-mutants
License:        MIT
URL:            https://github.com/sourcefrog/cargo-mutants
#!RemoteAsset:  sha256:add0ac067452ff1aca8c5002111bd6b1c895baee6e45fcbc44e0193aea17be56
Source0:        https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
# The published crate omits the workspace license.
#!RemoteAsset:  sha256:479cbeb2506157776cf80abe31df18065d0fe50b5816ff77bfd75d5deb04ab5c
Source1:        https://raw.githubusercontent.com/sourcefrog/cargo-mutants/14011d08c42a7cd368698fe28f77eb4cd0b65bf0/LICENSE#/LICENSE-MIT
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
The mutants crate provides an attribute that marks functions to exclude
from mutation testing with cargo-mutants.

%prep -a
install -pm 0644 %{SOURCE1} LICENSE-MIT

%files
%license LICENSE-MIT
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
