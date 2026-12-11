# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-httpclient
%define go_import_path  github.com/koofr/go-httpclient
%define commit_id       e20f8f20398868debb99135f13f6fc0e3ea3cb36

Name:           go-github-koofr-go-httpclient
Version:        0+git20261212.e20f8f2
Release:        %autorelease
Summary:        HTTP client helpers for Go
License:        MIT
URL:            https://github.com/koofr/go-httpclient
#!RemoteAsset:  sha256:18bd7011a3deb5fe0a833cf198d6b819ac18b41bed8de4caa3d4c9a8bf0a9614
Source0:        https://github.com/koofr/go-httpclient/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/go-logr/logr)
BuildRequires:  go(github.com/go-task/slim-sprig/v3)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/pprof)
BuildRequires:  go(github.com/onsi/ginkgo/v2)
BuildRequires:  go(github.com/onsi/gomega)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(golang.org/x/tools)
BuildRequires:  go(gopkg.in/yaml.v3)

Provides:       go(%{go_import_path}) = %{version}

%description
This library provides HTTP client helpers for request construction,
authentication, response handling, and streaming transfers.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
