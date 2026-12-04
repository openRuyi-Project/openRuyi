# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           docker-cli
%define go_import_path  github.com/docker/cli
%define docker_commit   a82e528901260c8df6073311379eac65f92db204

Name:           docker-cli
Version:        29.9.2
Release:        %autorelease
Summary:        Docker command-line client
License:        Apache-2.0
URL:            https://github.com/docker/cli
#!RemoteAsset:  sha256:e3b1fab5e2ee2d6b63b8ce0e8bbd08d6f54c0537c470332f2c345ab997233409
Source0:        https://github.com/docker/cli/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

# The docker/cli release archive extracts to a cli-<version> directory.
BuildOption(prep):  -n cli-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go-md2man
BuildRequires:  git
BuildRequires:  go(github.com/docker/docker-credential-helpers)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(gotest.tools/v3)

Provides:       docker = %{version}-%{release}
Requires:       moby

%description
The Docker CLI is the command-line client for the Docker daemon. It provides
the docker command used to build, run and manage containers, images, networks
and volumes.

%package     -n go-github-docker-cli
Summary:        Docker CLI Go client configuration and connection helper libraries
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Provides:       go(%{go_import_path}/cli/config) = %{version}
Provides:       go(%{go_import_path}/cli/config/configfile) = %{version}
Provides:       go(%{go_import_path}/cli/config/credentials) = %{version}
Provides:       go(%{go_import_path}/cli/config/memorystore) = %{version}
Provides:       go(%{go_import_path}/cli/config/types) = %{version}
Provides:       go(%{go_import_path}/cli/connhelper) = %{version}
Provides:       go(%{go_import_path}/cli/connhelper/commandconn) = %{version}
Provides:       go(%{go_import_path}/cli/connhelper/ssh) = %{version}
Requires:       go(github.com/docker/docker-credential-helpers)
Requires:       go(github.com/sirupsen/logrus)

%description -n go-github-docker-cli
This package provides the self-contained Docker CLI Go configuration and
connection-helper packages for downstream container tools.

%build
# docker/cli has no root main package for %build from the golang buildsystem.
# Upstream encapsulated the actual `go build` into `scripts/build/binary`,
# which builds ./cmd/docker with version ldflags and tags into build/docker.
%{go_common}
cd %{_builddir}/go/src/%{go_import_path}
export VERSION=%{version}
export GITCOMMIT=%{docker_commit}
export GOTOOLCHAIN=local
export GO_LINKMODE=dynamic
./scripts/build/binary
# Upstream has no go.mod; its helper temporarily links vendor.mod as go.mod.
GO111MODULE=on GO_MD2MAN=%{_bindir}/go-md2man \
    ./scripts/with-go-mod.sh ./scripts/docs/generate-man.sh
./scripts/build/shell-completion

%install
cd %{_builddir}/go/src/%{go_import_path}
install -D -m 0755 build/docker %{buildroot}%{_bindir}/docker
install -d %{buildroot}%{_mandir}/man1 %{buildroot}%{_mandir}/man5
install -p -m 0644 man/man1/*.1 %{buildroot}%{_mandir}/man1/
install -p -m 0644 man/man5/*.5 %{buildroot}%{_mandir}/man5/
install -D -m 0644 build/completion/bash/docker %{buildroot}%{bash_completions_dir}/docker
install -D -m 0644 build/completion/zsh/_docker %{buildroot}%{zsh_completions_dir}/_docker
install -D -m 0644 build/completion/fish/docker.fish %{buildroot}%{fish_completions_dir}/docker.fish
install -d %{buildroot}%{go_sys_gopath}/%{go_import_path}/cli
cp -a cli/config cli/connhelper %{buildroot}%{go_sys_gopath}/%{go_import_path}/cli/

%check
%{go_common}
cd %{_builddir}/go/src/%{go_import_path}
# Several golden-file tests format timestamps and expect UTC.
export TZ=UTC
# e2e requires a live Docker daemon; cmd/docker-trust is a nested module.
pkgs=$(%{__go} list ./... 2>/dev/null | grep -vE '/e2e(/|$)|/cmd/docker-trust(/|$)')
%{__go} test %{go_test_flags_default} -vet=off -short \
    -skip 'TestRunBuildFromGitHubSpecialCase|TestConnectAndWait' $pkgs
# Verify exported cli/config and cli/connhelper subpackages compile and pass tests against distro packages.
rm -rf %{_builddir}/gocheck
install -d %{_builddir}/gocheck/src/%{go_import_path}/cli
cp -a %{buildroot}%{go_sys_gopath}/%{go_import_path}/cli/config %{buildroot}%{go_sys_gopath}/%{go_import_path}/cli/connhelper %{_builddir}/gocheck/src/%{go_import_path}/cli/
GO111MODULE=off GOPATH=%{_builddir}/gocheck:%{_datadir}/gocode \
    %{__go} test %{go_test_flags_default} -vet=off %{go_import_path}/cli/config/... %{go_import_path}/cli/connhelper/...

%files
%doc README.md
%license LICENSE NOTICE
%{_bindir}/docker
%{_mandir}/man1/docker*.1*
%{_mandir}/man5/docker-config-json.5*
%{_mandir}/man5/Dockerfile.5*
%{bash_completions_dir}/docker
%{zsh_completions_dir}/_docker
%{fish_completions_dir}/docker.fish

%files -n go-github-docker-cli
%doc README.md
%license LICENSE NOTICE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
