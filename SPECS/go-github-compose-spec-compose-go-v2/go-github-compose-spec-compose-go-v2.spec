# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           compose-go
%define go_import_path  github.com/compose-spec/compose-go/v2

# These tests require external fixtures/network state unavailable in OBS builds.
%define go_test_exclude %{shrink:
    github.com/compose-spec/compose-go/v2/loader
    github.com/compose-spec/compose-go/v2/transform
    github.com/compose-spec/compose-go/v2/types
}

Name:           go-github-compose-spec-compose-go-v2
Version:        2.17.0
Release:        %autorelease
Summary:        Go reference library for parsing and loading Compose files as specified by the Compose specification https://github.com/compose-spec/compose-spec
License:        Apache-2.0
URL:            https://github.com/compose-spec/compose-go
#!RemoteAsset:  sha256:f4082e401feea7a3cb34153dc27f674779c8b9d36ad552e9477f4badacbc18ad
Source0:        https://github.com/compose-spec/compose-go/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/distribution/reference)
BuildRequires:  go(github.com/docker/go-connections)
BuildRequires:  go(github.com/go-viper/mapstructure/v2)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/mattn/go-shellwords)
BuildRequires:  go(github.com/opencontainers/go-digest)
BuildRequires:  go(github.com/santhosh-tekuri/jsonschema/v6)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/xhit/go-str2duration/v2)
BuildRequires:  go(go.yaml.in/yaml/v4)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(gotest.tools/v3/assert)

Provides:       go(github.com/compose-spec/compose-go/v2) = %{version}

Requires:       go(github.com/distribution/reference)
Requires:       go(github.com/docker/go-connections)
Requires:       go(github.com/go-viper/mapstructure/v2)
Requires:       go(github.com/mattn/go-shellwords)
Requires:       go(github.com/opencontainers/go-digest)
Requires:       go(github.com/santhosh-tekuri/jsonschema/v6)
Requires:       go(github.com/sirupsen/logrus)
Requires:       go(github.com/xhit/go-str2duration/v2)
Requires:       go(go.yaml.in/yaml/v4)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/text)

%description
Go implementation of the Compose specification.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
