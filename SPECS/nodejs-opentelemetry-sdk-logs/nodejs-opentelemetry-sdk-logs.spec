# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-opentelemetry-sdk-logs
Version:        0.222.0
Release:        %autorelease
Summary:        OpenTelemetry logs SDK
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-js
VCS:            git:https://github.com/open-telemetry/opentelemetry-js.git
#!RemoteAsset:  sha256:3aa0b1f29dc7ff665bbb6c4634f2c54546e5524d2f375e18b4e2840578c67471
Source0:        https://registry.npmjs.org/@opentelemetry/sdk-logs/-/sdk-logs-0.222.0.tgz
Provides:       npm(@opentelemetry/sdk-logs) = 0.222.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@opentelemetry/api-logs) = 0.222.0
BuildRequires:  npm(@opentelemetry/core) = 2.11.0
BuildRequires:  npm(@opentelemetry/resources) = 2.11.0
BuildRequires:  npm(@opentelemetry/semantic-conventions) = 1.45.0
BuildRequires:  npm(@opentelemetry/api) = 1.9.1
Requires:       npm(@opentelemetry/api-logs) = 0.222.0
Requires:       npm(@opentelemetry/core) = 2.11.0
Requires:       npm(@opentelemetry/resources) = 2.11.0
Requires:       npm(@opentelemetry/semantic-conventions) = 1.45.0
Requires:       npm(@opentelemetry/api) = 1.9.1

%description
OpenTelemetry logs SDK

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry/sdk-logs/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry/sdk-logs/package.json

%files
%{_prefix}/lib/node_modules/@opentelemetry/sdk-logs

%changelog
%autochangelog
