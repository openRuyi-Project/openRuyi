# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-proxyproto
%define go_import_path  github.com/pires/go-proxyproto

Name:           go-github-pires-go-proxyproto
Version:        0.15.0
Release:        %autorelease
Summary:        PROXY protocol support for Go
License:        Apache-2.0
URL:            https://github.com/pires/go-proxyproto
#!RemoteAsset:  sha256:825275ddfad1a3ccc68bdafe9264eed4d056176a40285dfa1363649b445f59f8
Source0:        https://github.com/pires/go-proxyproto/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/net)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(golang.org/x/net)

%description
This package reads and writes PROXY protocol headers and wraps network
listeners to preserve client connection information.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
