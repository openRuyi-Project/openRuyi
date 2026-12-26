# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-opentelemetry-sdk-metrics
Version:        2.11.0
Release:        %autorelease
Summary:        OpenTelemetry metrics SDK
License:        Apache-2.0
URL:            open-telemetry/opentelemetry-js
VCS:            git:open-telemetry/opentelemetry-js.git
#!RemoteAsset:  sha256:b367c721c592c2eda42e05f364b6b07d0cf780e58cc9c45d58eaee56ae89066e
Source0:        https://registry.npmjs.org/@opentelemetry/sdk-metrics/-/sdk-metrics-2.11.0.tgz
Provides:       npm(@opentelemetry/sdk-metrics) = 2.11.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@opentelemetry/core) = 2.11.0
BuildRequires:  npm(@opentelemetry/resources) = 2.11.0
BuildRequires:  npm(@opentelemetry/api) = 1.9.1
Requires:       npm(@opentelemetry/core) = 2.11.0
Requires:       npm(@opentelemetry/resources) = 2.11.0
Requires:       npm(@opentelemetry/api) = 1.9.1

%description
OpenTelemetry metrics SDK

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry/sdk-metrics/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry/sdk-metrics/package.json

%files
%{_prefix}/lib/node_modules/@opentelemetry/sdk-metrics

%changelog
%autochangelog
