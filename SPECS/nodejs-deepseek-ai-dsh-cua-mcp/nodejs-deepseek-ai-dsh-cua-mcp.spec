# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-cua-mcp
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Computer Use as an MCP stdio server: a dsh profile bundle that exposes cua_run_code to external agent harnesses
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:5705641e2f605b3bc91299edc6d26c915329e1b6d87c80040bce8efe0ebc839c
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-cua-mcp/-/dsh-cua-mcp-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-cua-mcp) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent-loop) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent-preset) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent-preset-registry) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-attachment-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-cmdline) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-computer-use) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-cua) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-fs-sandbox) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sandbox-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sandbox-policy) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-data-persisted) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-persistence-jsonl) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-projection) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-store) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-storage) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-storage-domain) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-storage-json) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-subprocess-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-system-prompt) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-registry-native) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-user-approval) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-user-questions) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-working-directory) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@modelcontextprotocol/server) = 2.2.0
BuildRequires:  npm(commander) = 15.1.0
BuildRequires:  npm(@deepseek-ai/dsh-cua-windows) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-attachment) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-app-boot) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent-loop) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent-preset) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent-preset-registry) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-attachment-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-cmdline) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-computer-use) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-cua) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-fs-sandbox) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sandbox-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sandbox-policy) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-data-persisted) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-persistence-jsonl) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-projection) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-store) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-storage) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-storage-domain) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-storage-json) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-subprocess-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-system-prompt) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-registry-native) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-user-approval) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-user-questions) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-working-directory) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@modelcontextprotocol/server) = 2.2.0
Requires:       npm(commander) = 15.1.0
Requires:       npm(@deepseek-ai/dsh-cua-windows) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-attachment) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-app-boot) = 0.3.0-rc.5

%description
Computer Use as an MCP stdio server: a dsh profile bundle that exposes cua_run_code to external agent harnesses

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-cua-mcp/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-cua-mcp/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-cua-mcp

%changelog
%autochangelog
