# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-imap-uidplus
%define go_import_path  github.com/emersion/go-imap-uidplus
%define commit_id       e75854c361e9ca518f44d3d3cc04f1e11455602f

Name:           go-github-emersion-go-imap-uidplus
Version:        0+git20261212.e75854c
Release:        %autorelease
Summary:        IMAP UIDPLUS extension for Go
License:        MIT
URL:            https://github.com/emersion/go-imap-uidplus
#!RemoteAsset:  sha256:32a087c80df747dc07f2054d0ddecafeeb81b432cdd6c98d2a858d19669a00e3
Source0:        https://github.com/emersion/go-imap-uidplus/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/emersion/go-imap)

Provides:       go(%{go_import_path}) = %{version}

%description
This library implements the UIDPLUS extension for Go IMAP clients
and servers.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
