# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-proxyproto
%define go_import_path  github.com/armon/go-proxyproto
%define commit_id       7e956b284f0a872909d3e91c8bf292a1b7f1252d

Name:           go-github-armon-go-proxyproto
Version:        0+git20261202.7e956b2
Release:        %autorelease
Summary:        PROXY protocol support for Go listeners
License:        MIT
URL:            https://github.com/armon/go-proxyproto
#!RemoteAsset:  sha256:a938aec93c7b89d0141885520e296947a3a67353043ad7631a42d812a66eee04
Source0:        https://github.com/armon/go-proxyproto/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/armon/go-proxyproto) = %{version}

%description
This library wraps Go listeners to read PROXY protocol headers and
expose the original client address to network services.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
