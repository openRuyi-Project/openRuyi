# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-sdk-minimal
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        The standalone minimal SDK profile bundle: JSON-RPC, one DeepSeek adapter, persistent shell, and JSONL sessions
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:5f562a8750aa94fdb5ee0e6f2c80cab9462515d356ba00cd07a6a079992630aa
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-sdk-minimal/-/dsh-sdk-minimal-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-sdk-minimal) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis-plugin-timer) = 1.3.1
BuildRequires:  npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent-loop) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-attachment-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-compaction-basic) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-compaction-image-offload) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-deepseek-llm-api-extensions) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-jobs-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm-deepseek-api-key) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm-retry) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-mcp-resources) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-plugin-package-inventory-deepseek) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sandbox-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sandbox-policy) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sdk-app) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sdk-jsonrpc-server) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-checkpoint-policy) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-data-persisted) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-log-deepseek) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-persistence-jsonl) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-projection) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-store) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-title) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-subprocess-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-system-prompt) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-terminal) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-terminal-bash) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-token-meter) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-bash-persistent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-registry-native) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-fs) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-pwsh-persistent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-working-directory) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-working-directory-context) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-fs-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-deepseek-auth) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis-plugin-timer) = 1.3.1
Requires:       npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent-loop) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-attachment-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-compaction-basic) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-compaction-image-offload) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-deepseek-llm-api-extensions) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-jobs-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm-deepseek-api-key) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm-retry) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-mcp-resources) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-plugin-package-inventory-deepseek) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sandbox-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sandbox-policy) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sdk-app) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sdk-jsonrpc-server) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-checkpoint-policy) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-data-persisted) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-log-deepseek) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-persistence-jsonl) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-projection) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-store) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-title) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-subprocess-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-system-prompt) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-terminal) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-terminal-bash) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-token-meter) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-bash-persistent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-registry-native) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-fs) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-pwsh-persistent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-working-directory) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-working-directory-context) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-fs-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-deepseek-auth) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
The standalone minimal SDK profile bundle: JSON-RPC, one DeepSeek adapter, persistent shell, and JSONL sessions

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-sdk-minimal/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-sdk-minimal/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-sdk-minimal

%changelog
%autochangelog
