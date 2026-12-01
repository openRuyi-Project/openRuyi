# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           cli-docs
%define go_import_path  github.com/urfave/cli-docs/v3

Name:           go-github-urfave-cli-docs-v3
Version:        3.2.0
Release:        %autorelease
Summary:        Documentation generator extensions for urfave/cli/v3
License:        MIT
URL:            https://github.com/urfave/cli-docs
#!RemoteAsset:  sha256:39eec4ef044dcf993dc1ddf4a5d4fef08772c7f1f4eec7a00f551cda84b7aa7c
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# go-md2man v2.0.7 emits .EX/.EE and omits extra .PP lines vs upstream v2.0.2 golden output.
BuildOption(check):  -skip '^TestToMan$|^TestToManWithSection$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/cpuguy83/go-md2man/v2)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/urfave/cli/v3)

Provides:       go(github.com/urfave/cli-docs/v3) = %{version}

Requires:       go(github.com/cpuguy83/go-md2man/v2)
Requires:       go(github.com/urfave/cli/v3)

%description
cli-docs v3 generates Markdown and man-page documentation from urfave/cli/v3
command definitions.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
