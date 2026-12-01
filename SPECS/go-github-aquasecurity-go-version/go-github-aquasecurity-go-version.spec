# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-version
%define go_import_path  github.com/aquasecurity/go-version

Name:           go-github-aquasecurity-go-version
Version:        0.0.1
Release:        %autorelease
Summary:        Go library for github.com/aquasecurity/go-version
License:        Apache-2.0
URL:            https://github.com/aquasecurity/go-version
#!RemoteAsset:  sha256:f5e86158b6a9a8ea2dd58de96b31001af077cf521cd47c2962f92a201c4fc1c9
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/urfave/cli/v2)
BuildRequires:  go(golang.org/x/xerrors)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/stretchr/testify)
Requires:       go(github.com/urfave/cli/v2)
Requires:       go(golang.org/x/xerrors)

%description
This package provides the Go library source for github.com/aquasecurity/go-version.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
