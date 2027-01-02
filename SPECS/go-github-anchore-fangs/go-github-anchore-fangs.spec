# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           fangs
%define go_import_path  github.com/anchore/fangs
%define commit_id       94c22408c232f0f76f5a2fdce632bdadb144b1a8

Name:           go-github-anchore-fangs
Version:        0+git20250716.94c2240
Release:        %autorelease
Summary:        Go library for github.com/anchore/fangs
License:        Apache-2.0
URL:            https://github.com/anchore/fangs
#!RemoteAsset:  sha256:2d38480bf707d044f0058492984c4810e5d3fa7c2b83b719ae0190410b19beb3
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n fangs-%{commit_id}
BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(dario.cat/mergo)
BuildRequires:  go(github.com/adrg/xdg)
BuildRequires:  go(github.com/anchore/go-homedir)
BuildRequires:  go(github.com/anchore/go-logger)
BuildRequires:  go(github.com/go-viper/mapstructure/v2)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/spf13/viper)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(gopkg.in/yaml.v3)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(dario.cat/mergo)
Requires:       go(github.com/adrg/xdg)
Requires:       go(github.com/anchore/go-homedir)
Requires:       go(github.com/anchore/go-logger)
Requires:       go(github.com/go-viper/mapstructure/v2)
Requires:       go(github.com/google/go-cmp)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/pflag)
Requires:       go(github.com/spf13/viper)
Requires:       go(github.com/stretchr/testify)
Requires:       go(gopkg.in/yaml.v3)

%description
This package provides the Go library source for github.com/anchore/fangs.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
