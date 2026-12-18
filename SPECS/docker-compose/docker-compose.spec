# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           compose
%define go_import_path  github.com/docker/compose/v5

Name:           docker-compose
Version:        5.8.1
Release:        %autorelease
Summary:        Docker Compose
License:        Apache-2.0
URL:            https://github.com/docker/compose
#!RemoteAsset:  sha256:5ed75d95a0aface6495a2aefc0a46c1fb56d0889abdf0840dc02c372a2ae7430
Source0:        https://github.com/docker/compose/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz

BuildRequires:  go >= 1.26.11
BuildRequires:  go-rpm-macros
BuildRequires:  gcc
BuildRequires:  go(github.com/DefangLabs/secret-detector)
BuildRequires:  go(github.com/acarl005/stripansi)
BuildRequires:  go(github.com/buger/goterm)
BuildRequires:  go(github.com/compose-spec/compose-go/v2)
BuildRequires:  go(github.com/containerd/console)
BuildRequires:  go(github.com/containerd/containerd/v2)
BuildRequires:  go(github.com/containerd/errdefs)
BuildRequires:  go(github.com/containerd/platforms)
BuildRequires:  go(github.com/creack/pty)
BuildRequires:  go(github.com/distribution/reference)
BuildRequires:  go(github.com/docker/cli)
BuildRequires:  go(github.com/docker/cli-docs-tool)
BuildRequires:  go(github.com/docker/go-units)
BuildRequires:  go(github.com/docker/secrets-engine)
BuildRequires:  go(github.com/eiannone/keyboard)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/hashicorp/go-version)
BuildRequires:  go(github.com/mattn/go-runewidth)
BuildRequires:  go(github.com/mattn/go-shellwords)
BuildRequires:  go(github.com/moby/buildkit)
BuildRequires:  go(github.com/moby/extensions)
BuildRequires:  go(github.com/moby/go-archive)
BuildRequires:  go(github.com/moby/moby/api)
BuildRequires:  go(github.com/moby/moby/client)
BuildRequires:  go(github.com/moby/patternmatcher)
BuildRequires:  go(github.com/moby/sys)
BuildRequires:  go(github.com/morikuni/aec)
BuildRequires:  go(github.com/opencontainers/go-digest)
BuildRequires:  go(github.com/opencontainers/image-spec)
BuildRequires:  go(github.com/otiai10/copy)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/skratchdot/open-golang)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/tilt-dev/fsnotify)
BuildRequires:  go(github.com/tonistiigi/go-csvvalue)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/attribute)
BuildRequires:  go(go.opentelemetry.io/otel/codes)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlptrace)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetrichttp)
BuildRequires:  go(go.opentelemetry.io/otel/metric)
BuildRequires:  go(go.opentelemetry.io/otel/propagation)
BuildRequires:  go(go.opentelemetry.io/otel/sdk)
BuildRequires:  go(go.opentelemetry.io/otel/semconv/v1.19.0)
BuildRequires:  go(go.opentelemetry.io/otel/semconv/v1.21.0)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(go.uber.org/goleak)
BuildRequires:  go(go.uber.org/mock/gomock)
BuildRequires:  go(go.yaml.in/yaml/v4)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/grpc/codes)
BuildRequires:  go(google.golang.org/grpc/credentials)
BuildRequires:  go(google.golang.org/grpc/status)
BuildRequires:  go(google.golang.org/protobuf/reflect)
BuildRequires:  go(google.golang.org/protobuf/runtime)
BuildRequires:  go(google.golang.org/protobuf/types)
BuildRequires:  go(gotest.tools/v3/assert)
BuildRequires:  go(gotest.tools/v3/icmd)
BuildRequires:  go(gotest.tools/v3/poll)
BuildRequires:  go(tags.cncf.io/container-device-interface/pkg/parser)

Requires:       docker-cli

BuildSystem:    golang

# The release archive extracts to a compose-<version> directory.
BuildOption(prep):  -n compose-%{version}

%description
Docker Compose is a tool for defining and running multi-container applications.
It provides the Docker CLI Compose plugin and standalone docker-compose command.

%build
%{go_common}
cd %{_builddir}/go/src/%{go_import_path}
export GOTOOLCHAIN=local
# PIE builds on riscv64 need external (cgo) linking.
export CGO_ENABLED=1
# The distribution's debugedit does not support Go's DWARF 5 output.
export GOEXPERIMENT=nodwarf5
%{__go} build -buildmode=pie -trimpath -tags e2e \
    -ldflags "-s -w -X %{go_import_path}/internal.Version=v%{version}" \
    -o docker-compose ./cmd

%install
install -D -m 0755 %{_builddir}/go/src/%{go_import_path}/docker-compose \
    %{buildroot}%{_bindir}/docker-compose
# Make Compose discoverable as a Docker CLI plugin.
install -d %{buildroot}%{_libexecdir}/docker/cli-plugins
ln -s %{_bindir}/docker-compose \
    %{buildroot}%{_libexecdir}/docker/cli-plugins/docker-compose

%check
%{go_common}
cd %{_builddir}/go/src/%{go_import_path}
export GOTOOLCHAIN=local
export CGO_ENABLED=1
%{__go} build -buildmode=pie -trimpath -tags e2e \
    -ldflags "-X %{go_import_path}/internal.Version=v%{version}" \
    -o /tmp/docker-compose-check ./cmd
/tmp/docker-compose-check version
rm -f /tmp/docker-compose-check

%files
%doc README.md docs
%license LICENSE
%{_bindir}/docker-compose
%{_libexecdir}/docker/cli-plugins/docker-compose

%changelog
%autochangelog
