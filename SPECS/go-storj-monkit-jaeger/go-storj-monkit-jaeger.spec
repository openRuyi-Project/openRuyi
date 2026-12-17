# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           monkit-jaeger
%define go_import_path  storj.io/monkit-jaeger
%define commit_id       454c1b072fadae13e65e0b8e5f6c0297e61e577c

Name:           go-storj-monkit-jaeger
Version:        0+git20261212.454c1b0
Release:        %autorelease
Summary:        Jaeger tracing integration for Monkit
License:        Apache-2.0
URL:            https://github.com/storj/monkit-jaeger
#!RemoteAsset:  sha256:de37265cf6742feb702ba59d776dbcd2daec47c85ab16987ad1a5838f1386001
Source0:        https://github.com/storj/monkit-jaeger/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
# Use the matching common source only to break the build dependency cycle.
#!RemoteAsset:  sha256:89076096c4e2b17362b839663a4a521f5f659d2a380fb3ba4a34928881a95fd8
Source1:        https://github.com/storj/common/archive/d38275a3768ba356144814f3ec5d62eeca670e49.tar.gz#/common-d38275a3768ba356144814f3ec5d62eeca670e49.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go(cloud.google.com/go)
BuildRequires:  go(cloud.google.com/go/auth)
BuildRequires:  go(cloud.google.com/go/auth/oauth2adapt)
BuildRequires:  go(cloud.google.com/go/compute/metadata)
BuildRequires:  go(cloud.google.com/go/iam)
BuildRequires:  go(github.com/apache/arrow/go/v15)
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
BuildRequires:  go(go.uber.org/atomic)
BuildRequires:  go(go.uber.org/multierr)
BuildRequires:  go(go.uber.org/zap)
BuildRequires:  go(go.uber.org/zap/zapcore)
BuildRequires:  go(go.yaml.in/yaml/v3)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/lint)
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
BuildRequires:  go(storj.io/picobuf)
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This library exports Monkit trace information to Jaeger collectors
using the Jaeger agent protocol.

%prep -a
mkdir -p %{_builddir}/common-test-source
tar -xf %{SOURCE1} -C %{_builddir}/common-test-source --strip-components=1
# The graphical trace receiver is a separately versioned application.
rm -rf receiver

%check -p
mkdir -p %{_builddir}/go/src/storj.io
ln -s %{_builddir}/common-test-source %{_builddir}/go/src/storj.io/common

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
