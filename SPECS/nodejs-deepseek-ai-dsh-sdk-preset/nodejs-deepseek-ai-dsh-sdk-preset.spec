# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-sdk-preset
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        The dsh SDK preset profile bundle: the Web agent presets over the SDK application
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:a608f75947fc77d7159d577b18dfa47d865338b16f147d38e0592fcd2cbb3543
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-sdk-preset/-/dsh-sdk-preset-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-sdk-preset) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-agent-instructions) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent-preset) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-command-compact) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-command-goal) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-compaction-basic) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-compaction-tool-result-pruner) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-latest-reminder) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-persona) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-plan-mode) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-plugin-manager) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-plugin-market) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-skill-filesystem) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-terminal) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-terminal-bash) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-time-context) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-ask-user) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-bash) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-bash-persistent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-cordis) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-document) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-fs) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-fs-search) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-goal) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-jobs) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-present) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-pwsh) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-pwsh-persistent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-registry-native) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-registry-ptc) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-schedule) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-skill) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-subagent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-subagent-control) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-todo) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-web) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-workflow) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-workflow-ptc) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-working-directory-context) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-agent-instructions) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent-preset) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-command-compact) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-command-goal) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-compaction-basic) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-compaction-tool-result-pruner) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-latest-reminder) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-persona) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-plan-mode) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-plugin-manager) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-plugin-market) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-skill-filesystem) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-terminal) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-terminal-bash) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-time-context) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-ask-user) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-bash) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-bash-persistent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-cordis) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-document) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-fs) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-fs-search) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-goal) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-jobs) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-present) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-pwsh) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-pwsh-persistent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-registry-native) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-registry-ptc) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-schedule) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-skill) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-subagent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-subagent-control) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-todo) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-web) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-workflow) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-workflow-ptc) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-working-directory-context) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
The dsh SDK preset profile bundle: the Web agent presets over the SDK application

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-sdk-preset/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-sdk-preset/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-sdk-preset

%changelog
%autochangelog
