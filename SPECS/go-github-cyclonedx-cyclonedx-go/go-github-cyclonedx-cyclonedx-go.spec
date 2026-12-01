# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           cyclonedx-go
%define go_import_path  github.com/CycloneDX/cyclonedx-go

Name:           go-github-cyclonedx-cyclonedx-go
Version:        0.10.0
Release:        %autorelease
Summary:        Go library for github.com/CycloneDX/cyclonedx-go
License:        Apache-2.0
URL:            https://github.com/CycloneDX/cyclonedx-go
#!RemoteAsset:  sha256:38ae5fc2b2c6b64ebbe6418011309010827bc00d3a8ef46e1c1aa54c033f4184
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Skip schema/fixture validation tests that fetch remote HTTP assets from cyclonedx.org/github.com.
BuildOption(check):  -skip '^TestJsonBOMEncoder_EncodeVersion$|^TestRoundTripJSON$|^Example_decode$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/bradleyjkemp/cupaloy/v2)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/terminalstatic/go-xsd-validate)
BuildRequires:  go(github.com/xeipuuv/gojsonschema)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/bradleyjkemp/cupaloy/v2)
Requires:       go(github.com/stretchr/testify)
Requires:       go(github.com/terminalstatic/go-xsd-validate)
Requires:       go(github.com/xeipuuv/gojsonschema)

%description
This package provides the Go library source for github.com/CycloneDX/cyclonedx-go.

%files
%doc README.md
%license LICENSE NOTICE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
