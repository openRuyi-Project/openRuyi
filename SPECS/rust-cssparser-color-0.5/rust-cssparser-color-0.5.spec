# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name cssparser-color
%global full_version 0.5.0
%global pkgname cssparser-color-0.5

Name:           rust-cssparser-color-0.5
Version:        0.5.0
Release:        %autorelease
Summary:        CSS color parser for cssparser
License:        MPL-2.0
URL:            https://github.com/servo/rust-cssparser
#!RemoteAsset:  sha256:bbaa233e1dcd9c13a5d3e3a8a2c0f5a727bac380398345dbcb31db4597edc86b
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}

Requires:       crate(cssparser-0.37) >= 0.37.0

%description
cssparser-color parses CSS color values and serializes them back to CSS
using cssparser.

%package     -n %{name}+default
Summary:        Color implementation based on cssparser - feature "default"
Provides:       crate(%{pkgname}/default) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(cssparser-0.37/default) >= 0.37.0

%description -n %{name}+default
This package pulls in the dependencies for the "default" feature of the
cssparser-color crate.

%package     -n %{name}+serde
Summary:        Color implementation based on cssparser - feature "serde"
Provides:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(cssparser-0.37/serde) >= 0.37.0
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0

%description -n %{name}+serde
This package pulls in the dependencies for the "serde" feature of the
cssparser-color crate.

%files
%license LICENSE
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
