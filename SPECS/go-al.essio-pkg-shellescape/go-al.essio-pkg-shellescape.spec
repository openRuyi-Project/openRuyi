# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           shellescape
%define go_import_path  al.essio.dev/pkg/shellescape

Name:           go-al.essio-pkg-shellescape
Version:        1.5.1
Release:        %autorelease
Summary:        POSIX shell argument quoting for Go
License:        MIT
URL:            https://github.com/alessio/shellescape
#!RemoteAsset:  sha256:6fb4be97a408ebe5ff266f4748be6c42aed18f9400851c126fcbf7a3730a39a9
Source0:        https://github.com/alessio/shellescape/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/shlex)

Provides:       go(%{go_import_path}) = %{version}

%description
Shellescape quotes arbitrary strings and argument lists for POSIX shells.
It also provides token scanning and whitespace handling helpers.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
