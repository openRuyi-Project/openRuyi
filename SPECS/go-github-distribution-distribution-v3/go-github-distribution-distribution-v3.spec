# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           distribution
%define go_import_path  github.com/distribution/distribution/v3

Name:           go-github-distribution-distribution-v3
Version:        3.0.0
Release:        %autorelease
Summary:        Go library for github.com/distribution/distribution/v3
License:        Apache-2.0
URL:            https://github.com/distribution/distribution
#!RemoteAsset:  sha256:92f4c81ea8cdbc190dea4109dffc6ffbc9f1724c00410913e9e17278d006bf9f
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# -short skips 5GB RAM TestWriteReadLargeStreams stress test natively;
# -vet=off avoids Infof %s warning on net/url.URL in registry/proxy/proxyregistry.go;
# TestHTTPChecker queries live www.google.pt; TestGracefulShutdown races localhost:5000 + sleep.
BuildOption(check):  -vet=off -short -skip '^TestHTTPChecker$|^TestGracefulShutdown$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(cloud.google.com/go/storage)
BuildRequires:  go(github.com/AdaLogics/go-fuzz-headers)
BuildRequires:  go(github.com/Azure/azure-sdk-for-go)
BuildRequires:  go(github.com/aws/aws-sdk-go)
BuildRequires:  go(github.com/bshuster-repo/logrus-logstash-hook)
BuildRequires:  go(github.com/coreos/go-systemd/v22)
BuildRequires:  go(github.com/distribution/reference)
BuildRequires:  go(github.com/docker/docker-credential-helpers)
BuildRequires:  go(github.com/docker/go-events)
BuildRequires:  go(github.com/docker/go-metrics)
BuildRequires:  go(github.com/go-jose/go-jose/v4)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/gorilla/handlers)
BuildRequires:  go(github.com/gorilla/mux)
BuildRequires:  go(github.com/hashicorp/golang-lru/arc/v2)
BuildRequires:  go(github.com/hashicorp/golang-lru/v2)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/mitchellh/mapstructure)
BuildRequires:  go(github.com/opencontainers/go-digest)
BuildRequires:  go(github.com/opencontainers/image-spec)
BuildRequires:  go(github.com/redis/go-redis/extra/redisotel/v9)
BuildRequires:  go(github.com/redis/go-redis/v9)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlptrace)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/stdout/stdouttrace)
BuildRequires:  go(go.opentelemetry.io/otel/sdk)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/oauth2)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(google.golang.org/api)
BuildRequires:  go(gopkg.in/yaml.v2)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(cloud.google.com/go/storage)
Requires:       go(github.com/AdaLogics/go-fuzz-headers)
Requires:       go(github.com/Azure/azure-sdk-for-go)
Requires:       go(github.com/aws/aws-sdk-go)
Requires:       go(github.com/bshuster-repo/logrus-logstash-hook)
Requires:       go(github.com/coreos/go-systemd/v22)
Requires:       go(github.com/distribution/reference)
Requires:       go(github.com/docker/docker-credential-helpers)
Requires:       go(github.com/docker/go-events)
Requires:       go(github.com/docker/go-metrics)
Requires:       go(github.com/go-jose/go-jose/v4)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/gorilla/handlers)
Requires:       go(github.com/gorilla/mux)
Requires:       go(github.com/hashicorp/golang-lru/arc/v2)
Requires:       go(github.com/hashicorp/golang-lru/v2)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/mitchellh/mapstructure)
Requires:       go(github.com/opencontainers/go-digest)
Requires:       go(github.com/opencontainers/image-spec)
Requires:       go(github.com/redis/go-redis/extra/redisotel/v9)
Requires:       go(github.com/redis/go-redis/v9)
Requires:       go(github.com/sirupsen/logrus)
Requires:       go(github.com/spf13/cobra)
Requires:       go(go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/exporters/otlp/otlptrace)
Requires:       go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc)
Requires:       go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp)
Requires:       go(go.opentelemetry.io/otel/exporters/stdout/stdouttrace)
Requires:       go(go.opentelemetry.io/otel/sdk)
Requires:       go(go.opentelemetry.io/otel/trace)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/oauth2)
Requires:       go(golang.org/x/sync)
Requires:       go(google.golang.org/api)
Requires:       go(gopkg.in/yaml.v2)

%description
This package provides the Go library source for github.com/distribution/distribution/v3.

%prep -a
rm -rf vendor
# Replace unpackaged go.opentelemetry.io/contrib/exporters/autoexport with an
# in-repo OTEL_TRACES_EXPORTER factory backed by packaged OTLP and stdout exporters.
cat <<'EOF' > tracing/tracing.go
package tracing

import (
	"context"
	"fmt"
	"os"
	"strings"

	"github.com/distribution/distribution/v3/internal/dcontext"
	"github.com/distribution/distribution/v3/version"
	"go.opentelemetry.io/otel"
	"go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc"
	"go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp"
	"go.opentelemetry.io/otel/exporters/stdout/stdouttrace"
	"go.opentelemetry.io/otel/propagation"
	"go.opentelemetry.io/otel/sdk/resource"
	sdktrace "go.opentelemetry.io/otel/sdk/trace"
	semconv "go.opentelemetry.io/otel/semconv/v1.4.0"
)

const (
	// ServiceName is trace service name
	serviceName = "distribution"

	// DefaultSamplingRatio default sample ratio
	defaultSamplingRatio = 1

	// AttributePrefix defines a standardized prefix for custom telemetry attributes
	// associated with the CNCF Distribution project.
	AttributePrefix = "io.cncf.distribution."
)

type noopSpanExporter struct{}

func (noopSpanExporter) ExportSpans(context.Context, []sdktrace.ReadOnlySpan) error { return nil }
func (noopSpanExporter) Shutdown(context.Context) error                             { return nil }

func newSpanExporter(ctx context.Context) (sdktrace.SpanExporter, error) {
	switch strings.ToLower(strings.TrimSpace(os.Getenv("OTEL_TRACES_EXPORTER"))) {
	case "", "otlp":
		proto := strings.TrimSpace(os.Getenv("OTEL_EXPORTER_OTLP_TRACES_PROTOCOL"))
		if proto == "" {
			proto = strings.TrimSpace(os.Getenv("OTEL_EXPORTER_OTLP_PROTOCOL"))
		}
		if strings.EqualFold(proto, "grpc") {
			return otlptracegrpc.New(ctx)
		}
		return otlptracehttp.New(ctx)
	case "console":
		return stdouttrace.New()
	case "none":
		return noopSpanExporter{}, nil
	default:
		return nil, fmt.Errorf("unsupported OTEL_TRACES_EXPORTER %q", os.Getenv("OTEL_TRACES_EXPORTER"))
	}
}

// InitOpenTelemetry initializes OpenTelemetry for the application. This function sets up the
// necessary components for collecting telemetry data, such as traces.
func InitOpenTelemetry(ctx context.Context) error {
	res := resource.NewWithAttributes(
		semconv.SchemaURL,
		semconv.ServiceNameKey.String(serviceName),
		semconv.ServiceVersionKey.String(version.Version()),
	)

	autoExp, err := newSpanExporter(ctx)
	if err != nil {
		return err
	}

	lw := &loggerWriter{
		logger: dcontext.GetLogger(ctx),
	}

	loggerExp, err := stdouttrace.New(stdouttrace.WithWriter(lw))
	if err != nil {
		return err
	}

	compositeExp := newCompositeExporter(autoExp, loggerExp)

	sp := sdktrace.NewBatchSpanProcessor(compositeExp)
	provider := sdktrace.NewTracerProvider(
		sdktrace.WithSampler(sdktrace.TraceIDRatioBased(defaultSamplingRatio)),
		sdktrace.WithResource(res),
		sdktrace.WithSpanProcessor(sp),
	)
	otel.SetTracerProvider(provider)
	otel.SetErrorHandler(lw)

	pr := propagation.NewCompositeTextMapPropagator(propagation.TraceContext{}, propagation.Baggage{})
	otel.SetTextMapPropagator(pr)

	return nil
}
EOF

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
