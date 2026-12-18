# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           fileglob
%define go_import_path  github.com/goreleaser/fileglob

Name:           go-github-goreleaser-fileglob
Version:        1.4.0
Release:        %autorelease
Summary:        File glob expansion for Go
License:        MIT
URL:            https://github.com/goreleaser/fileglob
#!RemoteAsset:  sha256:a116dd96eb8c1da257d98b79e5e888c875d168ac58ba6006b5b7234f360f0596
Source0:        https://github.com/goreleaser/fileglob/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/caarlos0/testfs)
BuildRequires:  go(github.com/gobwas/glob)
BuildRequires:  go(github.com/matryer/is)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/gobwas/glob)

%description
Fileglob expands file patterns with exclusion and filesystem options.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
