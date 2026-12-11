# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           minimock
%define go_import_path  github.com/gojuno/minimock/v3

Name:           minimock
Version:        3.0.8
Release:        %autorelease
Summary:        Generate concurrency-safe Go mocks
License:        MIT
URL:            https://github.com/gojuno/minimock
#!RemoteAsset:  sha256:16e758a411a335e484eb3f0b40002428eee16fabb3a1c7974b8592f30cd4ec57
Source0:        https://github.com/gojuno/minimock/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/hexdigest/gowrap)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/tools)

Requires:       go

%description
Minimock generates Go mocks and provides expectation tracking for tests.

%package     -n go-github-gojuno-minimock-v3
Summary:        Go source for minimock
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/davecgh/go-spew)
Requires:       go(github.com/hexdigest/gowrap)
Requires:       go(github.com/pkg/errors)
Requires:       go(github.com/pmezard/go-difflib)
Requires:       go(golang.org/x/tools)

%description -n go-github-gojuno-minimock-v3
Minimock provides generated mock support, expectation tracking and
concurrency-safe checks for Go tests.

%build
%go_common
export GOTOOLCHAIN=local
go build -v -buildmode=pie -trimpath -ldflags "-X main.version=%{version}" -o minimock %{go_import_path}/cmd/minimock

%install -a
rm -f minimock
%buildsystem_golangmodules_install

%check -p
%{buildroot}%{_bindir}/minimock -h

%files
%license LICENSE
%{_bindir}/minimock

%files -n go-github-gojuno-minimock-v3
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
