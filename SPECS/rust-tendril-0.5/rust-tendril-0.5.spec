# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name tendril
%global full_version 0.5.1
%global pkgname tendril-0.5

Name:           rust-tendril-0.5
Version:        0.5.1
Release:        %autorelease
Summary:        Compact buffers for zero-copy parsing
License:        MIT OR Apache-2.0
URL:            https://github.com/servo/html5ever
#!RemoteAsset:  sha256:5fed54709c5b3a53d09bb1c113ea4f5ceafd1e772ddcb0030a82e1d56c087b08
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

Requires:       crate(new-debug-unreachable-1/default) >= 1.0.2

%description
tendril provides compact buffers for text and bytes that parsers can share
and slice without copying.

%package     -n %{name}+encoding-rs
Summary:        Compact buffer/string type for zero-copy parsing - feature "encoding_rs"
Provides:       crate(%{pkgname}/encoding-rs) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(encoding-rs-0.8/default) >= 0.8.12

%description -n %{name}+encoding-rs
This package pulls in the dependencies for the "encoding_rs" feature of the
tendril crate.

%files
%license LICENSE-APACHE
%license LICENSE-MIT
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
