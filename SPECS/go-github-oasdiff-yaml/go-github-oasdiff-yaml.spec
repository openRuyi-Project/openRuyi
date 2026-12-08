# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           yaml
%define go_import_path  github.com/oasdiff/yaml

Name:           go-github-oasdiff-yaml
# v0.1.0 changed go.mod to github.com/invopop/yaml; keep the latest tag that
# still provides github.com/oasdiff/yaml for kin-openapi.
Version:        0.1.1
Release:        %autorelease
Summary:        A better way to marshal and unmarshal YAML in Golang
License:        MIT
URL:            https://github.com/oasdiff/yaml
#!RemoteAsset:  sha256:078bcb77d9d76eac253e37641a466d51847ecdf6b67f6eb62235b306e19e05f1
Source0:        https://github.com/oasdiff/yaml/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/oasdiff/yaml3)

Provides:       go(github.com/oasdiff/yaml) = %{version}

Requires:       go(github.com/oasdiff/yaml3)

%description
YAML marshaling and unmarshaling support for Go.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
