# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           negroni
%define go_import_path  github.com/urfave/negroni

Name:           go-github-urfave-negroni
Version:        1.0.0
Release:        %autorelease
Summary:        Idiomatic HTTP middleware stack for Go
License:        MIT
URL:            https://github.com/urfave/negroni
#!RemoteAsset:  sha256:67a46587d15cb705e145e08270aa983ba08aadf5a9578850dca2b1e42b7cd561
Source0:        https://github.com/urfave/negroni/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Disable Go 1.26 vet non-constant format-string checks on recovery_test.go.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Negroni is an idiomatic approach to net/http web middleware in Go, providing a
minimal, non-intrusive middleware chain and standard recovery, logging, and
static file handlers.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
