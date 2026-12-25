# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           noiseconn
%define go_import_path  github.com/jtolio/noiseconn
%define commit_id       f6d9ecbf1de7b10363578e02677aa87c2c4567f2

Name:           go-github-jtolio-noiseconn
Version:        0+git20261212.f6d9ecb
Release:        %autorelease
Summary:        Noise-encrypted network connections for Go
License:        MIT
URL:            https://github.com/jtolio/noiseconn
#!RemoteAsset:  sha256:95941ec73c32d28866480f9e90c30ddbec8276df4491e63240643d0148eb049d
Source0:        https://github.com/jtolio/noiseconn/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/dsnet/try)
BuildRequires:  go(github.com/flynn/noise)
BuildRequires:  go(github.com/zeebo/errs)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sync/errgroup)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(%{go_import_path}) = %{version}

%description
Noiseconn wraps network connections with authenticated encryption using
the Noise protocol framework.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
