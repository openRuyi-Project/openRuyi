# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gopass
%define go_import_path  github.com/howeyc/gopass
%define commit_id       c8aef6fb66ef7d9c2ed6c50cb19976480238d63c

Name:           go-github-howeyc-gopass
Version:        0+git20210920.c8aef6f
Release:        %autorelease
Summary:        Hidden terminal password input reader for Go
License:        ISC AND CDDL-1.0
URL:            https://github.com/howeyc/gopass
#!RemoteAsset:  sha256:cc2c2e93c49729badd8fb3fe1c27d5f4206f93bbcb44573fd776b0f9d654f079
Source0:        https://github.com/howeyc/gopass/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Disable Go 1.26 vet check on misplaced legacy +build constraint in terminal.go.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/sys)

%description
github.com/howeyc/gopass provides cross-platform routines for reading masked
or silent password input from terminals in Go.

%files
%doc README.md
%license LICENSE.txt OPENSOLARIS.LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
