# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gowrap
%define go_import_path  github.com/hexdigest/gowrap

Name:           gowrap
Version:        1.1.8
Release:        %autorelease
Summary:        Generate Go interface wrappers from templates
License:        MIT
URL:            https://github.com/hexdigest/gowrap
#!RemoteAsset:  sha256:ad5948df5f2a20b8856608d67d76ccd4a734ef080804ff9e2bea821860ba672f
Source0:        https://github.com/hexdigest/gowrap/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
# Bootstrap the test-only minimock dependency without its generator cycle.
#!RemoteAsset:  sha256:16e758a411a335e484eb3f0b40002428eee16fabb3a1c7974b8592f30cd4ec57
Source1:        https://github.com/gojuno/minimock/archive/v3.0.8.tar.gz#/minimock-3.0.8.tar.gz
BuildSystem:    golang

# Test: update context and tracing fixtures.
Patch2000:      2000-update-context-and-tracer-fixtures.patch
# Propagate cancellation from the retry template and generated fixture.
Patch2001:      2001-return-the-context-error-when-retry-is-canceled.patch

# Go 1.27 vet rejects legacy dynamic fmt.Errorf calls; retain all runtime tests.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/opentracing/opentracing-go)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/prometheus/client_golang)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/twitchtv/twirp)
BuildRequires:  go(golang.org/x/tools)
BuildRequires:  go(google.golang.org/grpc)

Requires:       go

%description
Gowrap generates wrappers for Go interfaces using user-selectable templates.

%package     -n go-github-hexdigest-gowrap
Summary:        Go source for gowrap
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/opentracing/opentracing-go)
Requires:       go(github.com/pkg/errors)
Requires:       go(github.com/prometheus/client_golang)
Requires:       go(github.com/sirupsen/logrus)
Requires:       go(github.com/twitchtv/twirp)
Requires:       go(golang.org/x/tools)
Requires:       go(google.golang.org/grpc)

%description -n go-github-hexdigest-gowrap
Gowrap parses Go interfaces and generates wrappers from templates.

%build
%go_common
export GOTOOLCHAIN=local
go build -v -buildmode=pie -trimpath -o gowrap %{go_import_path}/cmd/gowrap

%install -a
rm -f gowrap
%buildsystem_golangmodules_install

%check -p
%{buildroot}%{_bindir}/gowrap help
install -d %{_builddir}/go/src/github.com/gojuno/minimock/v3
tar -xf %{SOURCE1} --strip-components=1 \
    -C %{_builddir}/go/src/github.com/gojuno/minimock/v3

%files
%license LICENSE
%{_bindir}/gowrap

%files -n go-github-hexdigest-gowrap
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
