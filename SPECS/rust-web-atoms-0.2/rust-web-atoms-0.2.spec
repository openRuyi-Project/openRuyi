# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name web_atoms
%global full_version 0.2.6
%global pkgname web-atoms-0.2

Name:           rust-web-atoms-0.2
Version:        0.2.6
Release:        %autorelease
Summary:        Interned names and character tables for web parsers
License:        MIT OR Apache-2.0
URL:            https://github.com/servo/html5ever
#!RemoteAsset:  sha256:ba8b815c1b593dc0baf78dd0f4fc8fdb2de53198fb1163738093e9a311c33fb3
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

Requires:       crate(phf-0.13/default) >= 0.13.0
Requires:       crate(phf-codegen-0.13) >= 0.13.0
Requires:       crate(string-cache-0.9) >= 0.9.0
Requires:       crate(string-cache-codegen-0.6) >= 0.6.1

%description
web_atoms supplies interned names, namespaces, and character reference
tables for html5ever and xml5ever.

%package     -n %{name}+serde
Summary:        Atoms for xml5ever and html5ever - feature "serde"
Provides:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(string-cache-0.9/serde-support) >= 0.9.0

%description -n %{name}+serde
This package pulls in the dependencies for the "serde" feature of the
web_atoms crate.

%files
%license LICENSE-APACHE
%license LICENSE-MIT
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
