# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gpt
%define go_import_path  github.com/rekby/gpt
%define commit_id a930afbc6edcc89c83d39b79e52025698156178d

Name:           go-github-rekby-gpt
Version:        0+git20200219.a930afb
Release:        %autorelease
Summary:        GUID partition table support for Go
License:        MIT
URL:            https://github.com/rekby/gpt
#!RemoteAsset:  sha256:45a639e9bc5034d0ae19c2ad70c500c776d4cba57723e68262a860830da257cd
Source0:        https://github.com/rekby/gpt/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Go 1.27 vet rejects legacy formatting in the upstream test and error paths.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package reads and writes GUID partition tables and validates
partition table checksums.

%files
%doc README.txt
%license LICENSE.txt
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
