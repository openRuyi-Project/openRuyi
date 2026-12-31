# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           eventkit
%define go_import_path  storj.io/eventkit
%define commit_id       6861a92e2aa585fcd75ed69f85e1127f8a412ec6

Name:           go-storj-eventkit
Version:        0+git20261212.6861a92
Release:        %autorelease
Summary:        Structured event collection for Go
License:        MIT
URL:            https://github.com/storj/eventkit
#!RemoteAsset:  sha256:f11ed5764787dd9781b72b24ecb36bb765359bedf9f97fcdfccde9604a594ff3
Source0:        https://github.com/storj/eventkit/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# tests: use a standard context for the UDP client
Patch2000:      2000-use-standard-test-context.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/apache/arrow/go/v15)
BuildRequires:  go(cloud.google.com/go)
BuildRequires:  go(cloud.google.com/go/compute)
BuildRequires:  go(cloud.google.com/go/compute/metadata)
BuildRequires:  go(cloud.google.com/go/iam)
BuildRequires:  go(github.com/atotto/clipboard)
BuildRequires:  go(github.com/aymanbagabas/go-osc52/v2)
BuildRequires:  go(github.com/charmbracelet/bubbles)
BuildRequires:  go(github.com/charmbracelet/bubbletea)
BuildRequires:  go(github.com/charmbracelet/lipgloss)
BuildRequires:  go(github.com/containerd/console)
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/felixge/httpsnoop)
BuildRequires:  go(github.com/fsnotify/fsnotify)
BuildRequires:  go(github.com/go-logr/logr)
BuildRequires:  go(github.com/go-logr/stdr)
BuildRequires:  go(github.com/goccy/go-json)
BuildRequires:  go(github.com/golang/groupcache)
BuildRequires:  go(github.com/golang/protobuf)
BuildRequires:  go(github.com/google/flatbuffers)
BuildRequires:  go(github.com/google/gopacket)
BuildRequires:  go(github.com/google/pprof)
BuildRequires:  go(github.com/google/s2a-go)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/googleapis/enterprise-certificate-proxy)
BuildRequires:  go(github.com/googleapis/gax-go/v2)
BuildRequires:  go(github.com/hashicorp/hcl)
BuildRequires:  go(github.com/inconshreveable/mousetrap)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/klauspost/cpuid/v2)
BuildRequires:  go(github.com/lucasb-eyer/go-colorful)
BuildRequires:  go(github.com/magiconair/properties)
BuildRequires:  go(github.com/mattn/go-isatty)
BuildRequires:  go(github.com/mattn/go-localereader)
BuildRequires:  go(github.com/mattn/go-runewidth)
BuildRequires:  go(github.com/mitchellh/mapstructure)
BuildRequires:  go(github.com/muesli/ansi)
BuildRequires:  go(github.com/muesli/cancelreader)
BuildRequires:  go(github.com/muesli/reflow)
BuildRequires:  go(github.com/muesli/termenv)
BuildRequires:  go(github.com/pelletier/go-toml/v2)
BuildRequires:  go(github.com/pierrec/lz4/v4)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/rivo/uniseg)
BuildRequires:  go(github.com/sagikazarmark/locafero)
BuildRequires:  go(github.com/sagikazarmark/slog-shim)
BuildRequires:  go(github.com/sourcegraph/conc)
BuildRequires:  go(github.com/spacemonkeygo/monkit/v3)
BuildRequires:  go(github.com/spf13/afero)
BuildRequires:  go(github.com/spf13/cast)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/spf13/viper)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(github.com/subosito/gotenv)
BuildRequires:  go(github.com/zeebo/errs)
BuildRequires:  go(github.com/zeebo/errs/v2)
BuildRequires:  go(github.com/zeebo/xxh3)
BuildRequires:  go(go.opencensus.io)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/metric)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(go.uber.org/multierr)
BuildRequires:  go(go.uber.org/zap)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/mod)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/oauth2)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sync/errgroup)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(golang.org/x/time)
BuildRequires:  go(golang.org/x/tools)
BuildRequires:  go(golang.org/x/xerrors)
BuildRequires:  go(google.golang.org/api)
BuildRequires:  go(google.golang.org/api/googleapi)
BuildRequires:  go(google.golang.org/api/option)
BuildRequires:  go(google.golang.org/appengine)
BuildRequires:  go(google.golang.org/genproto)
BuildRequires:  go(google.golang.org/genproto/googleapis/api)
BuildRequires:  go(google.golang.org/genproto/googleapis/rpc)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/reflect)
BuildRequires:  go(google.golang.org/protobuf/reflect/protoreflect)
BuildRequires:  go(google.golang.org/protobuf/types)
BuildRequires:  go(gopkg.in/ini.v1)
BuildRequires:  go(gopkg.in/yaml.v3)
BuildRequires:  go(storj.io/picobuf)

Provides:       go(%{go_import_path}) = %{version}

%description
Eventkit provides structured event collection, buffering, and delivery
interfaces for instrumenting applications.

%prep -a
# The interactive event viewer is development tooling.
rm -rf tools/eventkit-tui

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
