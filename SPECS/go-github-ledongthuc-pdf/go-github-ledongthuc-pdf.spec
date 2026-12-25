# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           pdf
%define go_import_path  github.com/ledongthuc/pdf
%define commit_id 0c2507a12d80ea66bd21ae4be7c64da34c773576

Name:           go-github-ledongthuc-pdf
Version:        0+git20220302.0c2507a
Release:        %autorelease
Summary:        PDF reader for Go
License:        BSD-3-Clause
URL:            https://github.com/ledongthuc/pdf
#!RemoteAsset:  sha256:b06956662283cd39a76ec04f5290198c1b63fcbce443aaace39323aae4a9975b
Source0:        https://github.com/ledongthuc/pdf/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# The bundled password utility passes a printf directive to log.Fatal.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package reads PDF objects, pages, fonts and text content.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
