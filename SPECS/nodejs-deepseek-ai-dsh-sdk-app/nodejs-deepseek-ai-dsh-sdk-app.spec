# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-sdk-app
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        The dsh SDK profile bundle: stdio JSON-RPC serving and process lifecycle over dsh-base
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:abaf904f5769e834cf60ceb46a658218a498bff0ce1d12ccc948d9ad42f45621
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-sdk-app/-/dsh-sdk-app-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-sdk-app) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-action-cards) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent-preset) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-cmdline) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-creation-recommendations) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-office-kit) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-plugin-recommendations) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sdk-jsonrpc-server) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-document) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(commander) = 15.1.0
BuildRequires:  npm(@deepseek-ai/dsh-skill-office) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-workspace-dependencies) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-connection) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-file-upload) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-workspace) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-schedule) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-time-context) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-schedule) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-ask-user) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-present) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-file-reference) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-file-reference-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-deliverable-file-references) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-cordis-host-runner) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-cordis) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-mcp-manager) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-action-cards) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent-preset) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-cmdline) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-creation-recommendations) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-office-kit) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-plugin-recommendations) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sdk-jsonrpc-server) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-document) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(commander) = 15.1.0
Requires:       npm(@deepseek-ai/dsh-skill-office) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-workspace-dependencies) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-connection) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-file-upload) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-workspace) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-schedule) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-time-context) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-schedule) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-ask-user) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-present) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-file-reference) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-file-reference-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-deliverable-file-references) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-cordis-host-runner) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-cordis) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-mcp-manager) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
The dsh SDK profile bundle: stdio JSON-RPC serving and process lifecycle over dsh-base

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-sdk-app/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-sdk-app/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-sdk-app

%changelog
%autochangelog
