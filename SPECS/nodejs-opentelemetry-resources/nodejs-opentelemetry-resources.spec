# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-opentelemetry-resources
Version:        2.11.0
Release:        %autorelease
Summary:        OpenTelemetry SDK resources
License:        Apache-2.0
URL:            open-telemetry/opentelemetry-js
VCS:            git:open-telemetry/opentelemetry-js.git
#!RemoteAsset:  sha256:a929b701e9e5bef29ab275f27a515a437c7e3992d7ee33d8dc1ab84cc05969fe
Source0:        https://registry.npmjs.org/@opentelemetry/resources/-/resources-2.11.0.tgz
Provides:       npm(@opentelemetry/resources) = 2.11.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@opentelemetry/core) = 2.11.0
BuildRequires:  npm(@opentelemetry/semantic-conventions) = 1.45.0
BuildRequires:  npm(@opentelemetry/api) = 1.9.1
Requires:       npm(@opentelemetry/core) = 2.11.0
Requires:       npm(@opentelemetry/semantic-conventions) = 1.45.0
Requires:       npm(@opentelemetry/api) = 1.9.1

%description
OpenTelemetry SDK resources

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry/resources/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry/resources/package.json

%files
%{_prefix}/lib/node_modules/@opentelemetry/resources

%changelog
%autochangelog
