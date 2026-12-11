# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           chi
%define go_import_path  github.com/go-chi/chi/v5

Name:           go-github-go-chi-chi-v5
Version:        5.5.0
Release:        %autorelease
Summary:        Lightweight, idiomatic, composable HTTP router for Go (v5)
License:        MIT
URL:            https://github.com/go-chi/chi
#!RemoteAsset:  sha256:169b74d78e1481a26243b6e84857c02ad5ac29368467326153dba03b121b8102
Source0:        https://github.com/go-chi/chi/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/andybalholm/brotli)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/andybalholm/brotli)

%description
chi/v5 is a lightweight, idiomatic, and composable router for building Go HTTP
services compatible with net/http handlers and middleware.

%prep -a
rm -rf _examples

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
