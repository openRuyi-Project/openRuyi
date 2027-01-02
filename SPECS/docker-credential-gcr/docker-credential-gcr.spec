# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           docker-credential-gcr
%define go_import_path  github.com/GoogleCloudPlatform/docker-credential-gcr

Name:           docker-credential-gcr
Version:        2.0.5
Release:        %autorelease
Summary:        Docker credential helper for Google Container Registry and Artifact Registry
License:        Apache-2.0
URL:            https://github.com/GoogleCloudPlatform/docker-credential-gcr
#!RemoteAsset:  sha256:a5e1784d3227eb985f91bdec65144bae43937873c0f80c296b27ac16f4a7fcbd
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/docker/cli/cli/config)
BuildRequires:  go(github.com/docker/docker-credential-helpers)
BuildRequires:  go(github.com/golang/mock)
BuildRequires:  go(github.com/google/subcommands)
BuildRequires:  go(github.com/toqueteos/webbrowser)
BuildRequires:  go(golang.org/x/oauth2)
BuildRequires:  go(golang.org/x/oauth2/google)

%description
docker-credential-gcr is Google Container Registry's standalone Docker
credential helper. It clears the path for simple, automated authentication with
Google Container Registry and Artifact Registry.

%package     -n go-github-googlecloudplatform-docker-credential-gcr
Summary:        Go library for %{name}
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/docker/cli/cli/config)
Requires:       go(github.com/docker/docker-credential-helpers)
Requires:       go(github.com/golang/mock)
Requires:       go(github.com/google/subcommands)
Requires:       go(github.com/toqueteos/webbrowser)
Requires:       go(golang.org/x/oauth2)
Requires:       go(golang.org/x/oauth2/google)

%description -n go-github-googlecloudplatform-docker-credential-gcr
This package provides the reusable Go library source for %{name}.

%prep -a
rm -rf vendor %{_builddir}/go/src/%{go_import_path}/vendor

%install -a
rm -f %{_name}
%buildsystem_golangmodules_install

%check -p
install -Dpm0755 %{buildroot}%{_bindir}/%{_name} %{_builddir}/go/src/%{go_import_path}/test/testdata/%{_name}

%check -a
rm -f %{_builddir}/go/src/%{go_import_path}/test/testdata/%{_name}

%files
%doc README.md
%license LICENSE
%{_bindir}/%{_name}

%files -n go-github-googlecloudplatform-docker-credential-gcr
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
