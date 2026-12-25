# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           diff
%define go_import_path  github.com/pkg/diff
%define commit_id       4e6772a4315c211e75d179250699dede5881c54c

Name:           go-github-pkg-diff
Version:        0+git20261202.4e6772a4315c
Release:        %autorelease
Summary:        Text difference algorithms and formatting for Go
License:        BSD-3-Clause
URL:            https://github.com/pkg/diff
#!RemoteAsset:  sha256:e8190696399bbf1b72c01af0baf99641f40c5a04829a90e7c284290162f9e1d7
Source0:        https://github.com/pkg/diff/archive/%{commit_id}.tar.gz#/%{_name}-%{commit_id}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Associate examples with exported functions for current Go vet.
Patch2000:      2000-fix-example-function-names.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/pkg/diff) = %{version}

%description
This library creates, modifies, and formats text differences. Its public
subpackages expose edit operations, the Myers algorithm, context selection,
and unified diff output.

%files
%doc readme.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
