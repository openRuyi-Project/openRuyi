# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           jsonschema
%define go_import_path  github.com/santhosh-tekuri/jsonschema/v6
# Example_fromHTTPS fetches raw.githubusercontent.com; OBS builders do not
# have network access during %check - HNO3Miracle
%define go_test_exclude_glob %{go_import_path}*

Name:           go-github-santhosh-tekuri-jsonschema-v6
Version:        6.0.3
Release:        %autorelease
Summary:        JSON Schema validation library for Go
License:        Apache-2.0
URL:            https://github.com/santhosh-tekuri/jsonschema
#!RemoteAsset:  sha256:f94a43d08c6b8f1f80069f44e996090ce89e2abb3b6dd997e8f1e61ac6d9fb9f
Source0:        https://github.com/santhosh-tekuri/jsonschema/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# https://github.com/santhosh-tekuri/jsonschema/pull/303
Patch2000:      2000-Keep-the-instance-location-of-propertyNames-errors.patch
# https://github.com/pb33f/jsonschema/commit/3e70fe6f6c1b
Patch2001:      2001-Keep-all-errors-behind-a-reference-in-the-output.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/dlclark/regexp2)
BuildRequires:  go(golang.org/x/text)

Requires:       go(golang.org/x/text)

%description
jsonschema provides JSON Schema validation support for Go.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}
# Nested Go modules are packaged separately; do not let this module own
# their source directories, otherwise RPM can hit file conflicts. - HNO3Miracle
%exclude %{go_sys_gopath}/%{go_import_path}/cmd/jv

%changelog
%autochangelog
