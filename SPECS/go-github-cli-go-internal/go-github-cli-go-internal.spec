# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-internal
%define go_import_path  github.com/cli/go-internal
%define commit_id       6c48bcd5ce24768590e572f4065590d9baddb275

Name:           go-github-cli-go-internal
Version:        0+git20261128.6c48bcd
Release:        %autorelease
Summary:        GitHub CLI fork of rogpeppe/go-internal and testscript
License:        BSD-3-Clause
URL:            https://github.com/cli/go-internal
#!RemoteAsset:  sha256:963fb5b84c764dbf769a266f0a0d32265a9f387e68248a61382851d400b62ba7
Source0:        https://github.com/cli/go-internal/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Disable Go 1.26 vet format check on testscript/cmd.go and skip tests requiring GOPROXY or module cover mode.
BuildOption(check):  -vet=off -skip '^(TestScripts|TestSimple|TestTestwork)$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/mod)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/tools)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(golang.org/x/mod)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/tools)

%description
github.com/cli/go-internal is GitHub CLI's fork of github.com/rogpeppe/go-internal,
providing txtar, testscript, gotooltest, goproxytest, and related Go testing utilities.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
