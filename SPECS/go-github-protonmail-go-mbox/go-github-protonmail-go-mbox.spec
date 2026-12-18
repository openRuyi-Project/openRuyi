# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-mbox
%define go_import_path  github.com/ProtonMail/go-mbox

Name:           go-github-protonmail-go-mbox
Version:        1.1.0
Release:        %autorelease
Summary:        Mbox message processing for Go
License:        MIT
URL:            https://github.com/ProtonMail/go-mbox
#!RemoteAsset:  sha256:213bbe2c73dc99d03df7f2fd89656f0aca396c32f85b37db4a8e093cd24c9579
Source0:        https://github.com/ProtonMail/go-mbox/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This library reads and writes mailboxes in the mbox format, including
message boundaries and escaped From lines.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
