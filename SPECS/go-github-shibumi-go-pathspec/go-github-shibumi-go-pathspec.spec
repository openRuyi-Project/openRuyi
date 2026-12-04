# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-pathspec
%define go_import_path  github.com/shibumi/go-pathspec

Name:           go-github-shibumi-go-pathspec
Version:        1.3.0
Release:        %autorelease
Summary:        Git-compatible gitignore pattern matching library for Go
License:        Apache-2.0
URL:            https://github.com/shibumi/go-pathspec
#!RemoteAsset:  sha256:855f475e49e0192bbd7e6ca8c1dffa3e38366afedc56217fa118368e9f14f0c5
Source0:        https://github.com/shibumi/go-pathspec/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
go-pathspec implements gitignore-style path pattern matching semantics in Go,
including recursive glob operators.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
