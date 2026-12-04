# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           chglog
%define go_import_path  github.com/goreleaser/chglog

Name:           chglog
Version:        0.7.4
Release:        %autorelease
Summary:        Generate structured changelogs from Git history
License:        MIT
URL:            https://github.com/goreleaser/chglog
#!RemoteAsset:  sha256:07942438f6a4329a86ded3f5048f43bc2f9d07cdf26ecbcf247e78e7ec75005c
Source0:        https://github.com/goreleaser/chglog/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/Masterminds/semver/v3)
BuildRequires:  go(github.com/Masterminds/sprig/v3)
BuildRequires:  go(github.com/go-git/go-billy/v5)
BuildRequires:  go(github.com/go-git/go-git/v5)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/smartystreets/goconvey)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/viper)
BuildRequires:  go(gitlab.com/digitalxero/go-conventional-commit)
BuildRequires:  go(go.yaml.in/yaml/v3)

%description
Chglog reads Git history and generates structured changelog files.

%package     -n go-github-goreleaser-chglog
Summary:        Go source for chglog
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/Masterminds/semver/v3)
Requires:       go(github.com/Masterminds/sprig/v3)
Requires:       go(github.com/go-git/go-git/v5)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/viper)
Requires:       go(gitlab.com/digitalxero/go-conventional-commit)
Requires:       go(go.yaml.in/yaml/v3)

%description -n go-github-goreleaser-chglog
Chglog reads Git history and produces structured changelog entries.

%build
%go_common
export GOTOOLCHAIN=local
install -d %{_builddir}/program-bin
go build -v -buildmode=pie -trimpath -o %{_builddir}/program-bin/%{name} %{go_import_path}/cmd/chglog

%install
install -Dpm0755 %{_builddir}/program-bin/%{name} %{buildroot}%{_bindir}/%{name}
%buildsystem_golangmodules_install

%check -p
%{buildroot}%{_bindir}/%{name} --help

%files
%doc README.md
%license LICENSE
%{_bindir}/%{name}

%files -n go-github-goreleaser-chglog
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
