# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-mime
%define go_import_path  github.com/ProtonMail/go-mime
%define commit_id 7d82a3887f2f309b99a465c2025e74b117c3fac6

Name:           go-github-protonmail-go-mime
Version:        0+git20230322.7d82a38
Release:        %autorelease
Summary:        MIME message support for Go
License:        MIT
URL:            https://github.com/ProtonMail/go-mime
#!RemoteAsset:  sha256:9453908512a6d9568f7d3e33d25e878bf435930ebe14d61821e44dc4b5bbb81e
Source0:        https://github.com/ProtonMail/go-mime/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/text)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(golang.org/x/text)

%description
This package parses and constructs MIME messages for OpenPGP applications.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
