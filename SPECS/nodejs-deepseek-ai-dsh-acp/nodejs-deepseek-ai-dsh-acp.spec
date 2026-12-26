# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-acp
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Automation-only Agent Client Protocol server for driving DeepSeek Harness agents over JSON-RPC stdio
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:219295a547a805ac2cac8af394f599e973b355552e643c7ac5c226cbc3b08645
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-acp/-/dsh-acp-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-acp) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@agentclientprotocol/sdk) = 1.4.0
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-attachment) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-mcp-client) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-persistence) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-user-approval) = 0.3.0-rc.5
Requires:       npm(@agentclientprotocol/sdk) = 1.4.0
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-attachment) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-mcp-client) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-persistence) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-user-approval) = 0.3.0-rc.5

%description
Automation-only Agent Client Protocol server for driving DeepSeek Harness agents over JSON-RPC stdio

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-acp/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-acp/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-acp

%changelog
%autochangelog
