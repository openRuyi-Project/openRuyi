# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-mcp-client
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        MCP client bridge: connects to MCP servers and registers their tools on ctx.tools
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:2c96fe71ef44a83ce33469756b43027cab22f7e4252096716460b8c375950493
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-mcp-client/-/dsh-mcp-client-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-mcp-client) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@modelcontextprotocol/client) = 2.2.0
BuildRequires:  npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@modelcontextprotocol/core) = 2.2.0
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/dsh-attachment) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-scope) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-credentials) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-output-retention) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@modelcontextprotocol/client) = 2.2.0
Requires:       npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@modelcontextprotocol/core) = 2.2.0
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/dsh-attachment) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-scope) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-credentials) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-output-retention) = 0.3.0-rc.5

%description
MCP client bridge: connects to MCP servers and registers their tools on ctx.tools

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-mcp-client/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-mcp-client/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-mcp-client

%changelog
%autochangelog
