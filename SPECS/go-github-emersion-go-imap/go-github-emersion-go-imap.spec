# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-imap
%define go_import_path  github.com/emersion/go-imap

Name:           go-github-emersion-go-imap
Version:        1.2.1
Release:        %autorelease
Summary:        IMAP client and server library for Go
License:        MIT
URL:            https://github.com/emersion/go-imap
#!RemoteAsset:  sha256:5491725275b90e05f2ed98e5273688e5f05a8a488b0c5ce504f60aa19c9d8791
Source0:        https://github.com/emersion/go-imap/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Do not lose an immediate APPEND rejection before the writer starts waiting.
Patch2000:      2000-synchronize-literal-cancellation.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/emersion/go-message)
BuildRequires:  go(github.com/emersion/go-sasl)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(golang.org/x/text/transform)

Requires:       go(github.com/emersion/go-sasl)
Requires:       go(golang.org/x/text)

%description
Go-imap implements IMAP clients and servers with extension interfaces
for mail storage and protocol commands.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
