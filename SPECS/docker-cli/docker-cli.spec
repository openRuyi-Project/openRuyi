# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           docker-cli
%define go_import_path  github.com/docker/cli
%define docker_commit   c48360f51c53d2029ab6721ad4d012f9e14df846

Name:           docker-cli
Version:        29.10.1
Release:        %autorelease
Summary:        Docker command-line client
License:        Apache-2.0
URL:            https://github.com/docker/cli
#!RemoteAsset:  sha256:64701a1a4a2d3906f43809cd7b8636246e73432715d1fb279c35b18bca0e4b76
Source0:        https://github.com/docker/cli/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

# The docker/cli release archive extracts to a cli-<version> directory.
BuildOption(prep):  -n cli-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go-md2man
BuildRequires:  git
# Dependencies are taken from upstream vendor.mod; optional modules not
# packaged in openRuyi (moby/swarmkit/v2 and tonistiigi/go-rosetta) are omitted.
BuildRequires:  go(dario.cat/mergo)
BuildRequires:  go(github.com/Azure/go-ansiterm)
BuildRequires:  go(github.com/Microsoft/go-winio)
BuildRequires:  go(github.com/beorn7/perks)
BuildRequires:  go(github.com/cenkalti/backoff/v5)
BuildRequires:  go(github.com/cespare/xxhash/v2)
BuildRequires:  go(github.com/clipperhouse/uax29/v2)
BuildRequires:  go(github.com/containerd/errdefs)
BuildRequires:  go(github.com/containerd/errdefs/pkg)
BuildRequires:  go(github.com/containerd/log)
BuildRequires:  go(github.com/containerd/platforms)
BuildRequires:  go(github.com/cpuguy83/go-md2man/v2)
BuildRequires:  go(github.com/creack/pty)
BuildRequires:  go(github.com/distribution/reference)
BuildRequires:  go(github.com/docker/cli-docs-tool)
BuildRequires:  go(github.com/docker/distribution)
BuildRequires:  go(github.com/docker/docker-credential-helpers)
BuildRequires:  go(github.com/docker/go-connections)
BuildRequires:  go(github.com/docker/go-events)
BuildRequires:  go(github.com/docker/go-metrics)
BuildRequires:  go(github.com/docker/go-units)
BuildRequires:  go(github.com/docker/libtrust)
BuildRequires:  go(github.com/felixge/httpsnoop)
BuildRequires:  go(github.com/fvbommel/sortorder)
BuildRequires:  go(github.com/go-jose/go-jose/v4)
BuildRequires:  go(github.com/go-logr/logr)
BuildRequires:  go(github.com/go-logr/stdr)
BuildRequires:  go(github.com/go-viper/mapstructure/v2)
BuildRequires:  go(github.com/gogo/protobuf)
BuildRequires:  go(github.com/golang/protobuf)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/shlex)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/gorilla/mux)
BuildRequires:  go(github.com/grpc-ecosystem/grpc-gateway/v2)
BuildRequires:  go(github.com/inconshreveable/mousetrap)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/mattn/go-runewidth)
BuildRequires:  go(github.com/moby/docker-image-spec)
BuildRequires:  go(github.com/moby/go-archive)
BuildRequires:  go(github.com/moby/moby/api)
BuildRequires:  go(github.com/moby/moby/client)
BuildRequires:  go(github.com/moby/patternmatcher)
BuildRequires:  go(github.com/moby/sys/atomicwriter)
BuildRequires:  go(github.com/moby/sys/capability)
BuildRequires:  go(github.com/moby/sys/sequential)
BuildRequires:  go(github.com/moby/sys/signal)
BuildRequires:  go(github.com/moby/sys/symlink)
BuildRequires:  go(github.com/moby/sys/user)
BuildRequires:  go(github.com/moby/sys/userns)
BuildRequires:  go(github.com/moby/term)
BuildRequires:  go(github.com/morikuni/aec)
BuildRequires:  go(github.com/munnerz/goautoneg)
BuildRequires:  go(github.com/opencontainers/go-digest)
BuildRequires:  go(github.com/opencontainers/image-spec)
BuildRequires:  go(github.com/pkg/browser)
BuildRequires:  go(github.com/prometheus/client_golang)
BuildRequires:  go(github.com/prometheus/client_model)
BuildRequires:  go(github.com/prometheus/common)
BuildRequires:  go(github.com/prometheus/procfs)
BuildRequires:  go(github.com/russross/blackfriday/v2)
BuildRequires:  go(github.com/santhosh-tekuri/jsonschema/v6)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(go.etcd.io/raft/v3)
BuildRequires:  go(go.opentelemetry.io/auto/sdk)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlptrace)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc)
BuildRequires:  go(go.opentelemetry.io/otel/log)
BuildRequires:  go(go.opentelemetry.io/otel/metric)
BuildRequires:  go(go.opentelemetry.io/otel/sdk)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/metric)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(go.opentelemetry.io/proto/otlp)
BuildRequires:  go(go.yaml.in/yaml/v3)
BuildRequires:  go(golang.org/x/mod)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(golang.org/x/time)
BuildRequires:  go(google.golang.org/genproto/googleapis/api)
BuildRequires:  go(google.golang.org/genproto/googleapis/rpc)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(gotest.tools/v3)
BuildRequires:  go(tags.cncf.io/container-device-interface)

Provides:       docker = %{version}-%{release}
Requires:       moby

%description
The Docker CLI is the command-line client for the Docker daemon. It provides
the docker command used to build, run and manage containers, images, networks
and volumes.

%package     -n go-github-docker-cli
Summary:        Docker CLI Go libraries
BuildArch:      noarch

Provides:       go(github.com/docker/cli) = %{version}

Requires:       go(dario.cat/mergo)
Requires:       go(github.com/Azure/go-ansiterm)
Requires:       go(github.com/Microsoft/go-winio)
Requires:       go(github.com/beorn7/perks)
Requires:       go(github.com/cenkalti/backoff/v5)
Requires:       go(github.com/cespare/xxhash/v2)
Requires:       go(github.com/clipperhouse/uax29/v2)
Requires:       go(github.com/containerd/errdefs)
Requires:       go(github.com/containerd/errdefs/pkg)
Requires:       go(github.com/containerd/log)
Requires:       go(github.com/containerd/platforms)
Requires:       go(github.com/cpuguy83/go-md2man/v2)
Requires:       go(github.com/creack/pty)
Requires:       go(github.com/distribution/reference)
Requires:       go(github.com/docker/cli-docs-tool)
Requires:       go(github.com/docker/distribution)
Requires:       go(github.com/docker/docker-credential-helpers)
Requires:       go(github.com/docker/go-connections)
Requires:       go(github.com/docker/go-events)
Requires:       go(github.com/docker/go-metrics)
Requires:       go(github.com/docker/go-units)
Requires:       go(github.com/docker/libtrust)
Requires:       go(github.com/felixge/httpsnoop)
Requires:       go(github.com/fvbommel/sortorder)
Requires:       go(github.com/go-jose/go-jose/v4)
Requires:       go(github.com/go-logr/logr)
Requires:       go(github.com/go-logr/stdr)
Requires:       go(github.com/go-viper/mapstructure/v2)
Requires:       go(github.com/gogo/protobuf)
Requires:       go(github.com/golang/protobuf)
Requires:       go(github.com/google/go-cmp)
Requires:       go(github.com/google/shlex)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/gorilla/mux)
Requires:       go(github.com/grpc-ecosystem/grpc-gateway/v2)
Requires:       go(github.com/inconshreveable/mousetrap)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/mattn/go-runewidth)
Requires:       go(github.com/moby/docker-image-spec)
Requires:       go(github.com/moby/go-archive)
Requires:       go(github.com/moby/moby/api)
Requires:       go(github.com/moby/moby/client)
Requires:       go(github.com/moby/patternmatcher)
Requires:       go(github.com/moby/sys/atomicwriter)
Requires:       go(github.com/moby/sys/capability)
Requires:       go(github.com/moby/sys/sequential)
Requires:       go(github.com/moby/sys/signal)
Requires:       go(github.com/moby/sys/symlink)
Requires:       go(github.com/moby/sys/user)
Requires:       go(github.com/moby/sys/userns)
Requires:       go(github.com/moby/term)
Requires:       go(github.com/morikuni/aec)
Requires:       go(github.com/munnerz/goautoneg)
Requires:       go(github.com/opencontainers/go-digest)
Requires:       go(github.com/opencontainers/image-spec)
Requires:       go(github.com/pkg/browser)
Requires:       go(github.com/prometheus/client_golang)
Requires:       go(github.com/prometheus/client_model)
Requires:       go(github.com/prometheus/common)
Requires:       go(github.com/prometheus/procfs)
Requires:       go(github.com/russross/blackfriday/v2)
Requires:       go(github.com/santhosh-tekuri/jsonschema/v6)
Requires:       go(github.com/sirupsen/logrus)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/pflag)
Requires:       go(go.etcd.io/raft/v3)
Requires:       go(go.opentelemetry.io/auto/sdk)
Requires:       go(go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc)
Requires:       go(go.opentelemetry.io/otel/exporters/otlp/otlptrace)
Requires:       go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc)
Requires:       go(go.opentelemetry.io/otel/log)
Requires:       go(go.opentelemetry.io/otel/metric)
Requires:       go(go.opentelemetry.io/otel/sdk)
Requires:       go(go.opentelemetry.io/otel/sdk/metric)
Requires:       go(go.opentelemetry.io/otel/trace)
Requires:       go(go.opentelemetry.io/proto/otlp)
Requires:       go(go.yaml.in/yaml/v3)
Requires:       go(golang.org/x/mod)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/term)
Requires:       go(golang.org/x/text)
Requires:       go(golang.org/x/time)
Requires:       go(google.golang.org/genproto/googleapis/api)
Requires:       go(google.golang.org/genproto/googleapis/rpc)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/protobuf)
Requires:       go(gotest.tools/v3)
Requires:       go(tags.cncf.io/container-device-interface)

%description -n go-github-docker-cli
Go source libraries for the Docker CLI.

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
# Keep a clean upstream source snapshot for the library subpackage.
rm -rf %{_builddir}/library-source
mkdir -p %{_builddir}/library-source
cp -a ./. %{_builddir}/library-source/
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

# Install the Go library sources for the go-github-docker-cli subpackage.
install -d %{buildroot}%{go_sys_gopath}/%{go_import_path}
cp -a %{_builddir}/library-source/. %{buildroot}%{go_sys_gopath}/%{go_import_path}/
rm -rf %{buildroot}%{go_sys_gopath}/%{go_import_path}/vendor

%check
%{go_common}
cd %{_builddir}/go/src/%{go_import_path}
# Several golden-file tests format timestamps and expect UTC.
export TZ=UTC
# e2e requires a live Docker daemon; cmd/docker-trust is a nested module.
pkgs=$(%{__go} list ./... 2>/dev/null | grep -vE '/e2e(/|$)|/cmd/docker-trust(/|$)')
%{__go} test %{go_test_flags_default} -vet=off -short \
    -skip 'TestRunBuildFromGitHubSpecialCase|TestConnectAndWait' $pkgs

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
