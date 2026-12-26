# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-otel
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Cordis service for independent ordinary-event and byte-bounded Session-log OTLP channels
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:470cd1a6df6187c4fa536e3a5789be9accda678ec7cd984bcd506155697b0f6e
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-otel/-/dsh-otel-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-otel) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@opentelemetry/api) = 1.9.1
BuildRequires:  npm(@opentelemetry/api-logs) = 0.222.0
BuildRequires:  npm(@opentelemetry/otlp-exporter-base) = 0.222.0
BuildRequires:  npm(@opentelemetry/resources) = 2.11.0
BuildRequires:  npm(@opentelemetry/sdk-logs) = 0.222.0
BuildRequires:  npm(@opentelemetry/core) = 2.11.0
BuildRequires:  npm(@opentelemetry/otlp-transformer) = 0.222.0
BuildRequires:  npm(got) = 14.6.6
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-sandbox) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sandbox-policy) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-shell) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-working-directory) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@opentelemetry/api) = 1.9.1
Requires:       npm(@opentelemetry/api-logs) = 0.222.0
Requires:       npm(@opentelemetry/otlp-exporter-base) = 0.222.0
Requires:       npm(@opentelemetry/resources) = 2.11.0
Requires:       npm(@opentelemetry/sdk-logs) = 0.222.0
Requires:       npm(@opentelemetry/core) = 2.11.0
Requires:       npm(@opentelemetry/otlp-transformer) = 0.222.0
Requires:       npm(got) = 14.6.6
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-sandbox) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sandbox-policy) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-shell) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-working-directory) = 0.3.0-rc.5

%description
Cordis service for independent ordinary-event and byte-bounded Session-log OTLP channels

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-otel/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-otel/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-otel

%changelog
%autochangelog
