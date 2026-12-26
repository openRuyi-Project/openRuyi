# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-opentelemetry-api
Version:        1.9.1
Release:        %autorelease
Summary:        Public API for OpenTelemetry
License:        Apache-2.0
URL:            open-telemetry/opentelemetry-js
VCS:            git:open-telemetry/opentelemetry-js.git
#!RemoteAsset:  sha256:c7bae112727603804c147b1e4280827687037b4537725b2fb69385db8b0177e2
Source0:        https://registry.npmjs.org/@opentelemetry/api/-/api-1.9.1.tgz
Provides:       npm(@opentelemetry/api) = 1.9.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Public API for OpenTelemetry

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry/api/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry/api/package.json

%files
%{_prefix}/lib/node_modules/@opentelemetry/api

%changelog
%autochangelog
