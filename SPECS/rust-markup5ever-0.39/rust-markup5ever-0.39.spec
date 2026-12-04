# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name markup5ever
%global full_version 0.39.0
%global pkgname markup5ever-0.39

Name:           rust-markup5ever-0.39
Version:        0.39.0
Release:        %autorelease
Summary:        Shared interfaces for HTML and XML parsers
License:        MIT OR Apache-2.0
URL:            https://github.com/servo/html5ever
#!RemoteAsset:  sha256:7122d987ec5f704ee56f6e5b41a7d93722e9aae27ae07cafa4036c4d3f9757de
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

Requires:       crate(log-0.4/default) >= 0.4.0
Requires:       crate(tendril-0.5/default) >= 0.5.0
Requires:       crate(web-atoms-0.2/default) >= 0.2.3

%description
markup5ever provides the names, namespaces, and tree-building interfaces
shared by html5ever and xml5ever.

%package     -n %{name}+serde
Summary:        Common code for xml5ever and html5ever - feature "serde"
Provides:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(web-atoms-0.2/serde) >= 0.2.3

%description -n %{name}+serde
This package pulls in the dependencies for the "serde" feature of the
markup5ever crate.

%files
%license LICENSE-APACHE
%license LICENSE-MIT
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
