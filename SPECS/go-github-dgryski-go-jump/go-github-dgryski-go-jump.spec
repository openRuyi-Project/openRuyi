# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-jump
%define go_import_path  github.com/dgryski/go-jump
%define git_commit      ba001c3ffce0e68cf0b1bb7780dee8e9f45f7786

Name:           go-github-dgryski-go-jump
Version:        0+git20211018.ba001c3
Release:        %autorelease
Summary:        Go implementation of jump consistent hashing
License:        MIT
URL:            https://github.com/dgryski/go-jump
#!RemoteAsset:  sha256:e96db689c32f97554e89ba0fcd960a4f3c763772b002bfb0704507b7a1adb2a1
Source0:        %{url}/archive/%{git_commit}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{git_commit}

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/dgryski/go-jump) = %{version}

%description
This package provides a Go implementation of the jump consistent hash
algorithm by John Lamping and Eric Veach.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
