# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-opentelemetry-api-logs
Version:        0.222.0
Release:        %autorelease
Summary:        Public logs API for OpenTelemetry
License:        Apache-2.0
URL:            open-telemetry/opentelemetry-js
VCS:            git:open-telemetry/opentelemetry-js.git
#!RemoteAsset:  sha256:6dcc2337d4ce8c34fe31a4c31cd8c48f96e7a3ae75875020a16bdb16a7515118
Source0:        https://registry.npmjs.org/@opentelemetry/api-logs/-/api-logs-0.222.0.tgz
Provides:       npm(@opentelemetry/api-logs) = 0.222.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@opentelemetry/api) = 1.9.1
Requires:       npm(@opentelemetry/api) = 1.9.1

%description
Public logs API for OpenTelemetry

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry/api-logs/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry/api-logs/package.json

%files
%{_prefix}/lib/node_modules/@opentelemetry/api-logs

%changelog
%autochangelog
