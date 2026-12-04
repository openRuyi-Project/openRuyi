# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name xml5ever
%global full_version 0.39.0
%global pkgname xml5ever-0.39

Name:           rust-xml5ever-0.39
Version:        0.39.0
Release:        %autorelease
Summary:        Streaming XML parser for Rust
License:        MIT OR Apache-2.0
URL:            https://github.com/servo/html5ever/blob/main/xml5ever/README.md
VCS:            git:https://github.com/servo/html5ever.git
#!RemoteAsset:  sha256:5ab627f34ff61b80d756180d556f9c68801d836d271b3b8c094504ceca69d221
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/trace-tokenizer) = %{version}

Requires:       crate(log-0.4/default) >= 0.4.0
Requires:       crate(markup5ever-0.39/default) >= 0.39.0

%description
xml5ever tokenizes XML input incrementally and passes the resulting tokens
to a tree builder.

%package     -n %{name}+serde
Summary:        Push based streaming parser for XML - feature "serde"
Provides:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(markup5ever-0.39/serde) >= 0.39.0

%description -n %{name}+serde
This package pulls in the dependencies for the "serde" feature of the
xml5ever crate.

%files
%license LICENSE-APACHE
%license LICENSE-MIT
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
