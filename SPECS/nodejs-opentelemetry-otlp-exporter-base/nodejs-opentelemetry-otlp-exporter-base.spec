# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-opentelemetry-otlp-exporter-base
Version:        0.222.0
Release:        %autorelease
Summary:        OpenTelemetry OTLP Exporter base (for internal use only)
License:        Apache-2.0
URL:            open-telemetry/opentelemetry-js
VCS:            git:open-telemetry/opentelemetry-js.git
#!RemoteAsset:  sha256:6cfe8cad24189ad9f6a96e34fa97b786ecb2b5f2eed1ccb4556cc38b9ef6cd2e
Source0:        https://registry.npmjs.org/@opentelemetry/otlp-exporter-base/-/otlp-exporter-base-0.222.0.tgz
Provides:       npm(@opentelemetry/otlp-exporter-base) = 0.222.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@opentelemetry/core) = 2.11.0
BuildRequires:  npm(@opentelemetry/otlp-transformer) = 0.222.0
BuildRequires:  npm(@opentelemetry/api) = 1.9.1
Requires:       npm(@opentelemetry/core) = 2.11.0
Requires:       npm(@opentelemetry/otlp-transformer) = 0.222.0
Requires:       npm(@opentelemetry/api) = 1.9.1

%description
OpenTelemetry OTLP Exporter base (for internal use only)

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry/otlp-exporter-base/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry/otlp-exporter-base/package.json

%files
%{_prefix}/lib/node_modules/@opentelemetry/otlp-exporter-base

%changelog
%autochangelog
