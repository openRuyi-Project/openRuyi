# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           csaf
%define go_import_path  github.com/gocsaf/csaf/v3

Name:           go-github-gocsaf-csaf-v3
Version:        3.5.1
Release:        %autorelease
Summary:        Go library for github.com/gocsaf/csaf/v3
License:        Apache-2.0
URL:            https://github.com/gocsaf/csaf
#!RemoteAsset:  sha256:dcc74719e6975bd078bb1bde8b539c82db854b609647008c94b96bee49f2aa78
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# util/set_test.go uses %q on Set[int] and []int, triggering Go vet.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/BurntSushi/toml)
BuildRequires:  go(github.com/Intevation/gval)
BuildRequires:  go(github.com/Intevation/jsonpath)
BuildRequires:  go(github.com/ProtonMail/gopenpgp/v2)
BuildRequires:  go(github.com/PuerkitoBio/goquery)
BuildRequires:  go(github.com/gofrs/flock)
BuildRequires:  go(github.com/jessevdk/go-flags)
BuildRequires:  go(github.com/mitchellh/go-homedir)
BuildRequires:  go(github.com/santhosh-tekuri/jsonschema/v6)
BuildRequires:  go(go.etcd.io/bbolt)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/time)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/BurntSushi/toml)
Requires:       go(github.com/Intevation/gval)
Requires:       go(github.com/Intevation/jsonpath)
Requires:       go(github.com/ProtonMail/gopenpgp/v2)
Requires:       go(github.com/PuerkitoBio/goquery)
Requires:       go(github.com/gofrs/flock)
Requires:       go(github.com/jessevdk/go-flags)
Requires:       go(github.com/mitchellh/go-homedir)
Requires:       go(github.com/santhosh-tekuri/jsonschema/v6)
Requires:       go(go.etcd.io/bbolt)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/term)
Requires:       go(golang.org/x/time)

%description
This package provides the Go library source for github.com/gocsaf/csaf/v3.

%files
%doc README.md
%license LICENSE-Apache-2.0.txt
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
