# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           stdinfo
%define go_import_path  github.com/quasilyte/stdinfo
%define commit_id       f7386bf0256791d0b89fae7718fb9274230edded

Name:           go-github-quasilyte-stdinfo
Version:        0+git20261202.f7386bf02567
Release:        %autorelease
Summary:        Go standard library package metadata
License:        MIT
URL:            https://github.com/quasilyte/stdinfo
#!RemoteAsset:  sha256:12f6e890780fdfc6a957372dd0a9c07e8359f77e90d0128d9cafaaf8560375ed
Source0:        https://github.com/quasilyte/stdinfo/archive/%{commit_id}.tar.gz#/%{_name}-%{commit_id}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/quasilyte/stdinfo) = %{version}

%description
stdinfo provides generated metadata about Go standard library packages
for use by source analysis tools.

%files
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
