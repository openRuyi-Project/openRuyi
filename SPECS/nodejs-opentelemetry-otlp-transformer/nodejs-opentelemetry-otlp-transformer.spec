# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-opentelemetry-otlp-transformer
Version:        0.222.0
Release:        %autorelease
Summary:        Transform OpenTelemetry SDK data into OTLP
License:        Apache-2.0
URL:            open-telemetry/opentelemetry-js
VCS:            git:open-telemetry/opentelemetry-js.git
#!RemoteAsset:  sha256:1c9c09c5ffa109e89e913b088789b4812458dc0f44ccba30adecfb42e3a9990a
Source0:        https://registry.npmjs.org/@opentelemetry/otlp-transformer/-/otlp-transformer-0.222.0.tgz
Provides:       npm(@opentelemetry/otlp-transformer) = 0.222.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@opentelemetry/api-logs) = 0.222.0
BuildRequires:  npm(@opentelemetry/core) = 2.11.0
BuildRequires:  npm(@opentelemetry/resources) = 2.11.0
BuildRequires:  npm(@opentelemetry/sdk-logs) = 0.222.0
BuildRequires:  npm(@opentelemetry/sdk-metrics) = 2.11.0
BuildRequires:  npm(@opentelemetry/sdk-trace) = 2.11.0
BuildRequires:  npm(@opentelemetry/api) = 1.9.1
Requires:       npm(@opentelemetry/api-logs) = 0.222.0
Requires:       npm(@opentelemetry/core) = 2.11.0
Requires:       npm(@opentelemetry/resources) = 2.11.0
Requires:       npm(@opentelemetry/sdk-logs) = 0.222.0
Requires:       npm(@opentelemetry/sdk-metrics) = 2.11.0
Requires:       npm(@opentelemetry/sdk-trace) = 2.11.0
Requires:       npm(@opentelemetry/api) = 1.9.1

%description
Transform OpenTelemetry SDK data into OTLP

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry/otlp-transformer/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry/otlp-transformer/package.json

%files
%{_prefix}/lib/node_modules/@opentelemetry/otlp-transformer

%changelog
%autochangelog
