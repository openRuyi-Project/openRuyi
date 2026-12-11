# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           goconfig
%define go_import_path  github.com/unknwon/goconfig

Name:           go-github-unknwon-goconfig
Version:        1.0.0
Release:        %autorelease
Summary:        INI configuration file parser for Go
License:        Apache-2.0
URL:            https://github.com/unknwon/goconfig
#!RemoteAsset:  sha256:2b78e6828a65deea4233ba0c4d88eb9c6907cd37fcc01cdce6350b7eadc0266d
Source0:        https://github.com/unknwon/goconfig/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/smartystreets/goconvey)

Provides:       go(%{go_import_path}) = %{version}

%description
Goconfig reads and writes INI-style configuration files with support for
sections, comments, and typed value conversion.

%files
%doc README.md README_ZH.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
