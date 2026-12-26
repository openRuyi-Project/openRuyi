# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-session-telemetry-otel
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Feedback-authorized Session logs over byte-bounded OpenTelemetry HTTP requests
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:16905747eeb18a059cccf18787d1f539f50f3a6ab9f1ec179293744d2e430512
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-session-telemetry-otel/-/dsh-session-telemetry-otel-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-session-telemetry-otel) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@opentelemetry/api-logs) = 0.222.0
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/dsh-host-environment) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-command-feedback) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-message-feedback) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-store) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-telemetry) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-anonymous-user-id) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-otel) = 0.3.0-rc.5
Requires:       npm(@opentelemetry/api-logs) = 0.222.0
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/dsh-host-environment) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-command-feedback) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-message-feedback) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-store) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-telemetry) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-anonymous-user-id) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-otel) = 0.3.0-rc.5

%description
Feedback-authorized Session logs over byte-bounded OpenTelemetry HTTP requests

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-telemetry-otel/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-telemetry-otel/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-telemetry-otel

%changelog
%autochangelog
