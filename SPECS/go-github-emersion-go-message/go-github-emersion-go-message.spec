# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-message
%define go_import_path  github.com/emersion/go-message

Name:           go-github-emersion-go-message
Version:        0.18.2
Release:        %autorelease
Summary:        Internet message processing for Go
License:        MIT
URL:            https://github.com/emersion/go-message
#!RemoteAsset:  sha256:9e37b922775a3bbad413a8269542ec3ebdf5195165b1640a4e6433bc41c28413
Source0:        https://github.com/emersion/go-message/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/text)

Provides:       go(%{go_import_path}) = %{version}

%description
Go-message reads and writes Internet messages with support for MIME
headers, multipart bodies, and character set conversion.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
