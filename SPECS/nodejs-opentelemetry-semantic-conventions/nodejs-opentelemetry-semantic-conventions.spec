# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-opentelemetry-semantic-conventions
Version:        1.45.0
Release:        %autorelease
Summary:        OpenTelemetry semantic conventions
License:        Apache-2.0
URL:            open-telemetry/opentelemetry-js
VCS:            git:open-telemetry/opentelemetry-js.git
#!RemoteAsset:  sha256:3c892d0fd07fc574c1692b2b65d9c4dd86335b683306332ac4a629cf21db214d
Source0:        https://registry.npmjs.org/@opentelemetry/semantic-conventions/-/semantic-conventions-1.45.0.tgz
Provides:       npm(@opentelemetry/semantic-conventions) = 1.45.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
OpenTelemetry semantic conventions

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry/semantic-conventions/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@opentelemetry/semantic-conventions/package.json

%files
%{_prefix}/lib/node_modules/@opentelemetry/semantic-conventions

%changelog
%autochangelog
