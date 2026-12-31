# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           common
%define go_import_path  storj.io/common
%define commit_id       d38275a3768ba356144814f3ec5d62eeca670e49

Name:           go-storj-common
Version:        0+git20261212.d38275a
Release:        %autorelease
Summary:        Shared Storj libraries for Go
License:        MIT
URL:            https://github.com/storj/common
#!RemoteAsset:  sha256:89076096c4e2b17362b839663a4a521f5f659d2a380fb3ba4a34928881a95fd8
Source0:        https://github.com/storj/common/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# The child fixture tests embedded module version metadata.
Patch2000:      2000-enable-modules-for-buildinfo-fixture.patch
# Exercise hostname resolution without public DNS.
Patch2001:      2001-resolve-localhost-in-rpc-address-tests.patch
# Preserve module metadata when compiling the separate fixture.
Patch2002:      2002-enable-module-mode-for-module-compile-fixture.patch
# Match the public import path after the package moved into common.
Patch2003:      2003-correct-process-canonical-import-path.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/apache/arrow/go/v15)
BuildRequires:  go(cloud.google.com/go)
BuildRequires:  go(cloud.google.com/go/auth)
BuildRequires:  go(cloud.google.com/go/auth/oauth2adapt)
BuildRequires:  go(cloud.google.com/go/compute/metadata)
BuildRequires:  go(cloud.google.com/go/iam)
BuildRequires:  go(github.com/apache/thrift)
BuildRequires:  go(github.com/bmkessler/fastdiv)
BuildRequires:  go(github.com/calebcase/tmpfile)
BuildRequires:  go(github.com/cespare/xxhash/v2)
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/felixge/httpsnoop)
BuildRequires:  go(github.com/flynn/noise)
BuildRequires:  go(github.com/fsnotify/fsnotify)
BuildRequires:  go(github.com/go-logr/logr)
BuildRequires:  go(github.com/go-logr/stdr)
BuildRequires:  go(github.com/go-viper/mapstructure/v2)
BuildRequires:  go(github.com/goccy/go-json)
BuildRequires:  go(github.com/gogo/protobuf)
BuildRequires:  go(github.com/google/flatbuffers)
BuildRequires:  go(github.com/google/gopacket)
BuildRequires:  go(github.com/google/pprof)
BuildRequires:  go(github.com/google/s2a-go)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/googleapis/enterprise-certificate-proxy)
BuildRequires:  go(github.com/googleapis/gax-go/v2)
BuildRequires:  go(github.com/inconshreveable/mousetrap)
BuildRequires:  go(github.com/jtolds/tracetagger/v2)
BuildRequires:  go(github.com/jtolio/crawlspace)
BuildRequires:  go(github.com/jtolio/noiseconn)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/klauspost/cpuid/v2)
BuildRequires:  go(github.com/kr/pretty)
BuildRequires:  go(github.com/kr/text)
BuildRequires:  go(github.com/pelletier/go-toml/v2)
BuildRequires:  go(github.com/pierrec/lz4/v4)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/quic-go/quic-go)
BuildRequires:  go(github.com/rogpeppe/go-internal)
BuildRequires:  go(github.com/sagikazarmark/locafero)
BuildRequires:  go(github.com/shopspring/decimal)
BuildRequires:  go(github.com/sourcegraph/conc)
BuildRequires:  go(github.com/spacemonkeygo/monkit/v3)
BuildRequires:  go(github.com/spf13/afero)
BuildRequires:  go(github.com/spf13/cast)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/spf13/viper)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(github.com/subosito/gotenv)
BuildRequires:  go(github.com/zeebo/admission/v3)
BuildRequires:  go(github.com/zeebo/blake3)
BuildRequires:  go(github.com/zeebo/errs)
BuildRequires:  go(github.com/zeebo/errs/v2)
BuildRequires:  go(github.com/zeebo/float16)
BuildRequires:  go(github.com/zeebo/goof)
BuildRequires:  go(github.com/zeebo/incenc)
BuildRequires:  go(github.com/zeebo/mwc)
BuildRequires:  go(github.com/zeebo/structs)
BuildRequires:  go(github.com/zeebo/sudo)
BuildRequires:  go(github.com/zeebo/xxh3)
BuildRequires:  go(go.opencensus.io)
BuildRequires:  go(go.opentelemetry.io/auto/sdk)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/metric)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(go.uber.org/multierr)
BuildRequires:  go(go.uber.org/zap)
BuildRequires:  go(go.uber.org/zap/zapcore)
BuildRequires:  go(go.yaml.in/yaml/v3)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/mod)
BuildRequires:  go(golang.org/x/mod/module)
BuildRequires:  go(golang.org/x/mod/semver)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/oauth2)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sync/errgroup)
BuildRequires:  go(golang.org/x/sync/semaphore)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/sys/unix)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(golang.org/x/time)
BuildRequires:  go(golang.org/x/tools)
BuildRequires:  go(golang.org/x/xerrors)
BuildRequires:  go(google.golang.org/api)
BuildRequires:  go(google.golang.org/genproto)
BuildRequires:  go(google.golang.org/genproto/googleapis/api)
BuildRequires:  go(google.golang.org/genproto/googleapis/rpc)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(gopkg.in/yaml.v2)
BuildRequires:  go(gopkg.in/yaml.v3)
BuildRequires:  go(storj.io/drpc)
BuildRequires:  go(storj.io/eventkit)
BuildRequires:  go(storj.io/monkit-jaeger)
BuildRequires:  go(storj.io/picobuf)

Provides:       go(%{go_import_path}) = %{version}

%description
This module provides Storj's common networking, encryption, identity,
configuration, and observability libraries.

%prep -a
# Resolve the fixture's only external import from the distribution sources.
cat >> version/buildinfo/testbuild/go.mod <<'EOF'

replace github.com/zeebo/errs => %{go_sys_gopath}/github.com/zeebo/errs
EOF

%check -p
export GOPROXY=off
export GOSUMDB=off

%files
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
