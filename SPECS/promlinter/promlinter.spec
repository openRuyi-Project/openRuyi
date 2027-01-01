# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           promlinter
%define go_import_path  github.com/yeya24/promlinter

Name:           promlinter
Version:        0.3.0
Release:        %autorelease
Summary:        Check Prometheus metric names in Go source
License:        Apache-2.0
URL:            https://github.com/yeya24/promlinter
#!RemoteAsset:  sha256:4a4975e7cc519ba68173bdc854723d9e9ffa5edc1caaa0759bbad1c04bdf2708
Source0:        https://github.com/yeya24/promlinter/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

# Use the maintained module import path for the same Kingpin v2 API.
Patch2000:      2000-use-kingpin-v2-module-path.patch
# Report the packaged release instead of the stale hard-coded version.
Patch2001:      2001-allow-build-time-version.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/alecthomas/kingpin/v2)
BuildRequires:  go(github.com/prometheus/client_golang)
BuildRequires:  go(github.com/prometheus/client_model)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(gopkg.in/yaml.v2)

%description
promlinter lists metric declarations and checks their names, help text
and types using the Prometheus metric linter.

%package     -n go-github-yeya24-promlinter
Summary:        Go source for promlinter
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/prometheus/client_golang)
Requires:       go(github.com/prometheus/client_model)
Requires:       go(github.com/alecthomas/kingpin/v2)
Requires:       go(gopkg.in/yaml.v2)

%description -n go-github-yeya24-promlinter
This package contains the complete promlinter library, command and test sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -ldflags="-X main.version=v%{version}" -o %{_builddir}/promlinter ./cmd/promlinter

%install
install -D -m 0755 %{_builddir}/promlinter %{buildroot}%{_bindir}/promlinter
%buildsystem_golangmodules_install

%check -a
test "$(%{buildroot}%{_bindir}/promlinter --version 2>&1)" = "v%{version}"
# Exercise the installed command with accepted and rejected input offline.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/promlinter-smoke/good %{_builddir}/promlinter-smoke/bad
cd %{_builddir}/promlinter-smoke
cat > good/sample.go <<'EOF'
package smoke
import "github.com/prometheus/client_golang/prometheus"
var metric = prometheus.NewCounter(prometheus.CounterOpts{Name: "requests_total", Help: "Requests handled."})
EOF
cat > bad/sample.go <<'EOF'
package smoke
import "github.com/prometheus/client_golang/prometheus"
var metric = prometheus.NewCounter(prometheus.CounterOpts{Name: "requestCount", Help: "Requests handled."})
EOF
%{buildroot}%{_bindir}/promlinter list good > metrics
grep -F 'requests_total' metrics
%{buildroot}%{_bindir}/promlinter lint good
if %{buildroot}%{_bindir}/promlinter lint bad > diagnostics 2>&1; then
    exit 1
fi
grep -F 'requestCount' diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/promlinter

%files -n go-github-yeya24-promlinter
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
