# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-conventional-commit
%define go_import_path  gitlab.com/digitalxero/go-conventional-commit

Name:           go-gitlab-digitalxero-go-conventional-commit
Version:        1.0.7
Release:        %autorelease
Summary:        Conventional Commit parsing for Go
License:        MIT
URL:            https://gitlab.com/digitalxero/go-conventional-commit
#!RemoteAsset:  sha256:c0e9eb0264fa77de15871b0890e0f6290e780c8048680965d75f3dfa0771fffb
Source0:        https://gitlab.com/digitalxero/go-conventional-commit/-/archive/v%{version}/go-conventional-commit-v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package parses Conventional Commit messages into structured fields.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
