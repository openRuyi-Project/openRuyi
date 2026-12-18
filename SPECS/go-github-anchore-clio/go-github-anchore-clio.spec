# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           clio
%define go_import_path  github.com/anchore/clio
%define commit_id       a0fa658e508430ccb6ddee965923e3a54f34a7c7

Name:           go-github-anchore-clio
Version:        0+git20250715.a0fa658
Release:        %autorelease
Summary:        Go library for github.com/anchore/clio
License:        Apache-2.0
URL:            https://github.com/anchore/clio
#!RemoteAsset:  sha256:35469866bc4752848b6b417ff2907ba02e5755b59afd68dd3204c43d668a85ca
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n clio-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/anchore/fangs)
BuildRequires:  go(github.com/anchore/go-homedir)
BuildRequires:  go(github.com/anchore/go-logger)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/gookit/color)
BuildRequires:  go(github.com/iancoleman/strcase)
BuildRequires:  go(github.com/pborman/indent)
BuildRequires:  go(github.com/pkg/profile)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/wagoodman/go-partybus)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(gopkg.in/yaml.v3)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/anchore/fangs)
Requires:       go(github.com/anchore/go-homedir)
Requires:       go(github.com/anchore/go-logger)
Requires:       go(github.com/google/go-cmp)
Requires:       go(github.com/gookit/color)
Requires:       go(github.com/iancoleman/strcase)
Requires:       go(github.com/pborman/indent)
Requires:       go(github.com/pkg/profile)
Requires:       go(github.com/sirupsen/logrus)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/pflag)
Requires:       go(github.com/stretchr/testify)
Requires:       go(github.com/wagoodman/go-partybus)
Requires:       go(golang.org/x/term)
Requires:       go(gopkg.in/yaml.v3)

%description
This package provides the Go library source for github.com/anchore/clio.

%prep -a
# Align config_command_test expected YAML with LoggingConfig's yaml:"-" on Verbosity in fangs.
sed -i '/MY_APP_LOG_VERBOSITY/,+2d' config_command_test.go

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
