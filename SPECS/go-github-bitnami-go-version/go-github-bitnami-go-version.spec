# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-version
%define go_import_path  github.com/bitnami/go-version
%define commit_id       452e8c5ee607d3f5bfa880b2f0d5561dd589f79d

Name:           go-github-bitnami-go-version
Version:        0+git20250505.452e8c5
Release:        %autorelease
Summary:        Go library for github.com/bitnami/go-version
License:        Apache-2.0
URL:            https://github.com/bitnami/go-version
#!RemoteAsset:  sha256:8b5db71995268dceaee95ecd8f3cdea68d2495a316e57b40f6670b34d686cab1
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n go-version-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/aquasecurity/go-version)
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/aquasecurity/go-version)
Requires:       go(github.com/stretchr/testify)

%description
This package provides the Go library source for github.com/bitnami/go-version.

%files
%doc CONTRIBUTING.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
