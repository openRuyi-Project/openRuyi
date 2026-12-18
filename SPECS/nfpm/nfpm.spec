# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           nfpm
%define go_import_path  github.com/goreleaser/nfpm/v2

Name:           nfpm
Version:        2.47.0
Release:        %autorelease
Summary:        Package software as deb, RPM, APK, Arch and MSIX archives
License:        MIT
URL:            https://github.com/goreleaser/nfpm
#!RemoteAsset:  sha256:906b8dde0c5626376779f3ebddea3554b0eb6e1b8450a09bdc746cba92ef5dea
Source0:        https://github.com/goreleaser/nfpm/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(dario.cat/mergo)
BuildRequires:  go(github.com/AlekSi/pointer)
BuildRequires:  go(github.com/Masterminds/semver/v3)
BuildRequires:  go(github.com/ProtonMail/go-crypto)
BuildRequires:  go(github.com/ProtonMail/gopenpgp/v2)
BuildRequires:  go(github.com/blakesmith/ar)
BuildRequires:  go(github.com/caarlos0/go-version)
BuildRequires:  go(github.com/charmbracelet/fang)
BuildRequires:  go(github.com/google/rpmpack)
BuildRequires:  go(github.com/goreleaser/chglog)
BuildRequires:  go(github.com/goreleaser/fileglob)
BuildRequires:  go(github.com/invopop/jsonschema)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/klauspost/pgzip)
BuildRequires:  go(github.com/sassoftware/go-rpmutils)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/ulikunitz/xz)
BuildRequires:  go(go.digitalxero.dev/go-msix)
BuildRequires:  go(go.yaml.in/yaml/v3)

%description
NFPM builds native software packages from files and package metadata.

%package     -n go-github-goreleaser-nfpm-v2
Summary:        Go source for nfpm
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}

Requires:       go(dario.cat/mergo)
Requires:       go(github.com/AlekSi/pointer)
Requires:       go(github.com/Masterminds/semver/v3)
Requires:       go(github.com/ProtonMail/go-crypto)
Requires:       go(github.com/blakesmith/ar)
Requires:       go(github.com/caarlos0/go-version)
Requires:       go(github.com/charmbracelet/fang)
Requires:       go(github.com/google/rpmpack)
Requires:       go(github.com/goreleaser/chglog)
Requires:       go(github.com/goreleaser/fileglob)
Requires:       go(github.com/invopop/jsonschema)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/klauspost/pgzip)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/ulikunitz/xz)
Requires:       go(go.digitalxero.dev/go-msix)
Requires:       go(go.yaml.in/yaml/v3)

%description -n go-github-goreleaser-nfpm-v2
NFPM provides libraries for producing Linux software packages from files
and package metadata.

%build
%go_common
export GOTOOLCHAIN=local
go build -v -buildmode=pie -trimpath -ldflags "-X main.version=%{version}" -o nfpm %{go_import_path}/cmd/nfpm

%install -a
rm -f nfpm
%buildsystem_golangmodules_install

%check -p
%{buildroot}%{_bindir}/nfpm --version

%files
%license LICENSE.md
%{_bindir}/nfpm

%files -n go-github-goreleaser-nfpm-v2
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
