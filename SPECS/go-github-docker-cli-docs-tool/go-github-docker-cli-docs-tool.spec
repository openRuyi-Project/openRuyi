# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           cli-docs-tool
%define go_import_path  github.com/docker/cli-docs-tool

# The example package needs extra demonstration-only dependencies.
%define go_test_exclude_glob %{go_import_path}/example*

Name:           go-github-docker-cli-docs-tool
Version:        0.11.0
Release:        %autorelease
Summary:        Provides tools for generating CLI documentation
License:        Apache-2.0
URL:            https://github.com/docker/cli-docs-tool
#!RemoteAsset:  sha256:0b7995062acd1c51790ed89c96c171a9cd753fe415e444506917727f52d8e86e
Source0:        https://github.com/docker/cli-docs-tool/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.yaml.in/yaml/v3)

Provides:       go(github.com/docker/cli-docs-tool) = %{version}

Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/pflag)
Requires:       go(go.yaml.in/yaml/v3)

%description
Documentation generator for Docker CLI plugins.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
