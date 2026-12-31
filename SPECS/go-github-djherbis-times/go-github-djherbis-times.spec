# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           times
%define go_import_path  github.com/djherbis/times

Name:           go-github-djherbis-times
Version:        1.6.0
Release:        %autorelease
Summary:        Portable file timestamps for Go
License:        MIT
URL:            https://github.com/djherbis/times
#!RemoteAsset:  sha256:4f36c92caaa3b12f91cefb3d2c3d512f964b2d85f798bdc6d5b7dabffeaa6942
Source0:        https://github.com/djherbis/times/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/sys/unix)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(golang.org/x/sys/unix)

%description
Times exposes file access, modification, change and creation timestamps
where the operating system and filesystem make them available.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
