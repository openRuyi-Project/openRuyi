# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           bcrypt
%define go_import_path  github.com/ProtonMail/bcrypt
%define commit_id       e235017c1bafa82516bd53fdb8bbfc3127101e65

Name:           go-github-protonmail-bcrypt
Version:        0+git20261212.e235017
Release:        %autorelease
Summary:        Bcrypt password hashing for Go
License:        BSD-3-Clause
URL:            https://github.com/ProtonMail/bcrypt
#!RemoteAsset:  sha256:b7b6299020d6af2926d4b7084f8fd48b41c2dfdb383198c7f29ba944851128e1
Source0:        https://github.com/ProtonMail/bcrypt/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package provides bcrypt password hashing, salt generation, and
verification for applications using Proton's bcrypt implementation.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
