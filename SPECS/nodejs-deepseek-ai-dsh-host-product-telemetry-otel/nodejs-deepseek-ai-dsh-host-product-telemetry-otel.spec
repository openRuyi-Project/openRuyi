# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-host-product-telemetry-otel
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Explicit product usage events exported through OpenTelemetry HTTP logs
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:f98fb5097d7f193d6923cef4136c8dec7d1b10ea9df359612c13fd05d55a15ed
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-host-product-telemetry-otel/-/dsh-host-product-telemetry-otel-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-host-product-telemetry-otel) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@opentelemetry/api-logs) = 0.222.0
BuildRequires:  npm(@opentelemetry/otlp-exporter-base) = 0.222.0
BuildRequires:  npm(@opentelemetry/sdk-logs) = 0.222.0
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-otel) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@opentelemetry/api-logs) = 0.222.0
Requires:       npm(@opentelemetry/otlp-exporter-base) = 0.222.0
Requires:       npm(@opentelemetry/sdk-logs) = 0.222.0
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-otel) = 0.3.0-rc.5

%description
Explicit product usage events exported through OpenTelemetry HTTP logs

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-product-telemetry-otel/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-product-telemetry-otel/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-product-telemetry-otel

%changelog
%autochangelog
