# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-earendil-works-pi-ai
Version:        1.11.0
Release:        %autorelease
Summary:        Unified LLM API with automatic model discovery and provider configuration
License:        MIT
URL:            https://github.com/earendil-works/pi
VCS:            git:https://github.com/earendil-works/pi.git
#!RemoteAsset:  sha256:b1ccd2f7bdb787ed8d7ee7255e7354a691f9a0a6108addbc6637ef751453ee01
Source0:        https://registry.npmjs.org/@earendil-works/pi-ai/-/pi-ai-1.11.0.tgz
Provides:       npm(@earendil-works/pi-ai) = 1.11.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@anthropic-ai/sdk) = 0.129.0
BuildRequires:  npm(@aws-sdk/client-bedrock-runtime) = 3.1127.0
BuildRequires:  npm(@aws-sdk/credential-provider-node) = 3.972.82
BuildRequires:  npm(@earendil-works/pi-schema) = 1.11.0
BuildRequires:  npm(@earendil-works/pi-telemetry) = 1.11.0
BuildRequires:  npm(@google/genai) = 3.6.1
BuildRequires:  npm(@smithy/node-http-handler) = 4.12.1
BuildRequires:  npm(http-proxy-agent) = 9.1.0
BuildRequires:  npm(https-proxy-agent) = 9.1.0
BuildRequires:  npm(openai) = 7.59.0
BuildRequires:  npm(partial-json) = 0.1.7
Requires:       npm(@anthropic-ai/sdk) = 0.129.0
Requires:       npm(@aws-sdk/client-bedrock-runtime) = 3.1127.0
Requires:       npm(@aws-sdk/credential-provider-node) = 3.972.82
Requires:       npm(@earendil-works/pi-schema) = 1.11.0
Requires:       npm(@earendil-works/pi-telemetry) = 1.11.0
Requires:       npm(@google/genai) = 3.6.1
Requires:       npm(@smithy/node-http-handler) = 4.12.1
Requires:       npm(http-proxy-agent) = 9.1.0
Requires:       npm(https-proxy-agent) = 9.1.0
Requires:       npm(openai) = 7.59.0
Requires:       npm(partial-json) = 0.1.7

%description
Unified LLM API with automatic model discovery and provider configuration

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@earendil-works
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@earendil-works/pi-ai/
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@earendil-works/pi-ai/node_modules/@smithy
ln -s %{_prefix}/lib/node_modules/smithy-node-http-handler-4.12.1 %{buildroot}%{_prefix}/lib/node_modules/@earendil-works/pi-ai/node_modules/@smithy/node-http-handler
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@earendil-works/pi-ai/node_modules
ln -s %{_prefix}/lib/node_modules/https-proxy-agent-9.1.0 %{buildroot}%{_prefix}/lib/node_modules/@earendil-works/pi-ai/node_modules/https-proxy-agent

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@earendil-works/pi-ai/package.json

%files
%{_prefix}/lib/node_modules/@earendil-works/pi-ai

%changelog
%autochangelog
