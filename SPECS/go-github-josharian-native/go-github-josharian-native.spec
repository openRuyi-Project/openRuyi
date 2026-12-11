# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           native
%define go_import_path  github.com/josharian/native

Name:           go-github-josharian-native
Version:        1.1.0
Release:        %autorelease
Summary:        Native byte order detection for Go
License:        MIT
URL:            https://github.com/josharian/native
#!RemoteAsset:  sha256:494efb298dce0716fe01209a12055c424fa12e891eaf05c647637f25d9e3e0cd
Source0:        https://github.com/josharian/native/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Native exposes the platform byte order to Go programs.

%files
%doc readme.md
%license license
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
