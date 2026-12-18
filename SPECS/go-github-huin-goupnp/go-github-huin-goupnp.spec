# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           goupnp
%define go_import_path  github.com/huin/goupnp

Name:           go-github-huin-goupnp
Version:        1.3.0
Release:        %autorelease
Summary:        UPnP discovery and control for Go
License:        BSD-2-Clause
URL:            https://github.com/huin/goupnp
#!RemoteAsset:  sha256:471ae8a63bfaf8e55c5eb66cab809e0a2f71364d8e23a48c2192844e3f400e60
Source0:        https://github.com/huin/goupnp/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/BurntSushi/toml)
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(golang.org/x/exp/maps)
BuildRequires:  go(golang.org/x/sync/errgroup)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/BurntSushi/toml)
Requires:       go(golang.org/x/exp/maps)
Requires:       go(golang.org/x/sync/errgroup)

%description
Goupnp provides UPnP device discovery, service descriptions and SOAP
control clients, including Internet Gateway Device services.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
