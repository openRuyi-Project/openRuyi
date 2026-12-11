# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           sddl
%define go_import_path  github.com/cloudsoda/sddl
%define commit_id       926454e91efc95daf839e9112b09b6b2344c9e83

Name:           go-github-cloudsoda-sddl
Version:        0+git20261212.926454e
Release:        %autorelease
Summary:        Windows security descriptor conversion for Go
License:        LGPL-3.0-only
URL:            https://github.com/cloudsoda/sddl
#!RemoteAsset:  sha256:19336d9a799ffbdf5e14e25ecaac1ded846dc472aef33f5a8642c586840027f9
Source0:        https://github.com/cloudsoda/sddl/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
SDDL parses and serializes Windows security descriptors in binary and
Security Descriptor Definition Language formats across platforms.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
