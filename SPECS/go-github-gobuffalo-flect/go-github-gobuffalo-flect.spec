# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           flect
%define go_import_path  github.com/gobuffalo/flect

Name:           go-github-gobuffalo-flect
Version:        1.0.3
Release:        %autorelease
Summary:        Word inflection and identifier formatting for Go
License:        MIT
URL:            https://github.com/gobuffalo/flect
#!RemoteAsset:  sha256:4bb10fe798f5601b2ff7247c35f19dfd667d419ec2194f1a93cecc7fd373e14b
Source0:        https://github.com/gobuffalo/flect/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(github.com/gobuffalo/flect) = %{version}

%description
Flect provides English noun inflection and text transformations, including
pluralization, singularization, capitalization, and identifier formatting.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
