# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           secret-detector
%define go_import_path  github.com/DefangLabs/secret-detector

Name:           go-github-defanglabs-secret-detector
Version:        1.1.0
Release:        %autorelease
Summary:        This project it a rewrite of in Go
License:        Apache-2.0
URL:            https://github.com/DefangLabs/secret-detector
#!RemoteAsset:  sha256:a1518a88b631b9dc55af8d97ecf960ae37493875c68d3e6ded36a4a6b232bbe7
Source0:        https://github.com/DefangLabs/secret-detector/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/golang-jwt/jwt/v5)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.yaml.in/yaml/v3)
BuildRequires:  go(gopkg.in/ini.v1)

# No importable Go package is installed at this path, so the macro does not generate it.
Provides:       go(github.com/DefangLabs/secret-detector) = %{version}

Requires:       go(github.com/golang-jwt/jwt/v5)
Requires:       go(github.com/stretchr/testify)
Requires:       go(go.yaml.in/yaml/v3)
Requires:       go(gopkg.in/ini.v1)

%description
Secret detection library and extensible scanning engine for Go.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
