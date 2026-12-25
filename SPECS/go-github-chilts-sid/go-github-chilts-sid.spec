# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           sid
%define go_import_path  github.com/chilts/sid
%define commit_id       660e94789ec9b45634f588d40881e81b56de92a0

Name:           go-github-chilts-sid
Version:        0+git20261212.660e947
Release:        %autorelease
Summary:        Sortable identifier generation for Go
License:        MIT
URL:            https://github.com/chilts/sid
#!RemoteAsset:  sha256:22652bcf001114c60659442336df38f70fb3653d5115049350026a2ab1bd7681
Source0:        https://github.com/chilts/sid/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Sid generates identifiers that combine a timestamp with random data
to support chronological sorting.

%files
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
