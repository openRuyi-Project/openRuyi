# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           container-device-interface
%define go_import_path  tags.cncf.io/container-device-interface
%define specs_ver       1.1.1

Name:           go-tags-cncf-container-device-interface
Version:        1.1.2
Release:        %autorelease
Summary:        Container Device Interface (CDI) specification and Go libraries
License:        Apache-2.0
URL:            https://github.com/cncf-tags/container-device-interface
#!RemoteAsset:  sha256:8f3572939905e5f6cf4d586ce6904da894497ed29e5b9fc101ab6bd1ce2e1cd3
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/fsnotify/fsnotify)
BuildRequires:  go(github.com/opencontainers/runtime-spec)
BuildRequires:  go(github.com/santhosh-tekuri/jsonschema/v6)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.yaml.in/yaml/v3)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(tags.cncf.io/container-device-interface) = %{version}
Provides:       go(tags.cncf.io/container-device-interface/schema) = %{version}
Provides:       go(tags.cncf.io/container-device-interface/specs-go) = %{specs_ver}

Requires:       go(github.com/fsnotify/fsnotify)
Requires:       go(github.com/opencontainers/runtime-spec)
Requires:       go(github.com/santhosh-tekuri/jsonschema/v6)
Requires:       go(github.com/spf13/cobra)
Requires:       go(go.yaml.in/yaml/v3)
Requires:       go(golang.org/x/sys)

%description
Container Device Interface (CDI) is a specification and Go library set for
container runtimes to support third-party devices cleanly.

%files
%doc CONTRIBUTING.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
