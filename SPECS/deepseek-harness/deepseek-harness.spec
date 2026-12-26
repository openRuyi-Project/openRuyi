# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           deepseek-harness
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        DeepSeek Harness command-line agent
%global npm_version %{lua:print((rpm.expand("%{version}"):gsub("~", "-")))}
License:        (BSD-2-Clause AND MIT) AND (MIT OR CC0-1.0) AND 0BSD AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND BlueOak-1.0.0 AND ISC AND LGPL-3.0-or-later AND MIT AND MPL-2.0 AND Python-2.0
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:ddae093cb441714092e8c32693771e16dbaafdf4a736d9c63be2389371b247d7
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh/-/dsh-%{npm_version}.tgz
BuildArch:      noarch

BuildRequires:  nodejs >= 26.13.1
Requires:       nodejs >= 26.13.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-hmr) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis-plugin-include) = 1.2.1
BuildRequires:  npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
BuildRequires:  npm(@deepseek-ai/cordis-plugin-timer) = 1.3.1
BuildRequires:  npm(@deepseek-ai/dsh-acp-app) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent-instructions) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent-tool-presentation) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-app-boot) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-base) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-agent-preset) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-cordis) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-cmdline) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-command-compact) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-command-goal) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-compaction-basic) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-compaction-tool-result-pruner) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-cordis-client-runner) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-inspector-profile) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-fs-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-goal) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-goal-round-driver) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-headless) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-home-paths) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-jobs-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-latest-reminder) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-launch-environment) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-mcp-client) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-official-bundles) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-persona) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-plan-mode) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-pwsh-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-pwsh-sandbox) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-schedule) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sdk-app) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sdk-minimal) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sdk-preset) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-persistence-sqlite) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-projection) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-reference) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-skill) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-skill-filesystem) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-skill-office) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-workspace-dependencies) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-terminal) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-terminal-bash) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-time-context) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tmux-context) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-token-meter) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-ask-user) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-bash) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-bash-persistent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-cordis) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-present) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-fs) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-fs-search) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-goal) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-jobs) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-pwsh) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-pwsh-persistent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-schedule) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-skill) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-str-replace-editor) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-subagent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-subagent-control) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-todo) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-web) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-workflow) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-web-app) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-workflow-ptc) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(commander) = 15.1.0
BuildRequires:  npm(js-yaml) = 4.3.3
BuildRequires:  npm(node-addon-require-builtin) = 0.1.10
BuildRequires:  npm(@deepseek-ai/dsh-http-proxy) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-mcp-resources) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-plugin-manager) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-atomic-write) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent-preset) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-voice-input-bundle) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-read-aloud-bundle) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-auto-review) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-cot-translation-bundle) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-badge-skill-bundle) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-ralph-bundle) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-session-titles-bundle) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-terminal-bundle) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-liveshare) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-session-search) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-tool-worktree) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-cua-mcp) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-timeline) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-plugin-market-bundle) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-forge-bundle) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-connectors) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-office-frame-forwarding-bundle) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-auto-resume) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-exec-host) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-hmr) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis-plugin-include) = 1.2.1
Requires:       npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
Requires:       npm(@deepseek-ai/cordis-plugin-timer) = 1.3.1
Requires:       npm(@deepseek-ai/dsh-acp-app) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent-instructions) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent-tool-presentation) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-app-boot) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-base) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-agent-preset) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-cordis) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-cmdline) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-command-compact) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-command-goal) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-compaction-basic) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-compaction-tool-result-pruner) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-cordis-client-runner) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-inspector-profile) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-fs-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-goal) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-goal-round-driver) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-headless) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-home-paths) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-jobs-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-latest-reminder) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-launch-environment) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-mcp-client) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-official-bundles) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-persona) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-plan-mode) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-pwsh-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-pwsh-sandbox) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-schedule) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sdk-app) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sdk-minimal) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sdk-preset) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-persistence-sqlite) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-projection) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-reference) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-skill) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-skill-filesystem) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-skill-office) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-workspace-dependencies) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-terminal) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-terminal-bash) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-time-context) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tmux-context) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-token-meter) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-ask-user) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-bash) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-bash-persistent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-cordis) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-present) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-fs) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-fs-search) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-goal) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-jobs) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-pwsh) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-pwsh-persistent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-schedule) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-skill) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-str-replace-editor) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-subagent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-subagent-control) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-todo) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-web) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-workflow) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-web-app) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-workflow-ptc) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(commander) = 15.1.0
Requires:       npm(js-yaml) = 4.3.3
Requires:       npm(node-addon-require-builtin) = 0.1.10
Requires:       npm(@deepseek-ai/dsh-http-proxy) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-mcp-resources) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-plugin-manager) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-atomic-write) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent-preset) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-voice-input-bundle) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-read-aloud-bundle) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-auto-review) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-cot-translation-bundle) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-badge-skill-bundle) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-ralph-bundle) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-session-titles-bundle) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-terminal-bundle) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-liveshare) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-session-search) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-tool-worktree) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-cua-mcp) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-timeline) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-plugin-market-bundle) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-forge-bundle) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-connectors) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-office-frame-forwarding-bundle) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-auto-resume) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-exec-host) = 0.3.0-rc.5

%description
DeepSeek Harness is a command-line agent for code understanding, editing,
and execution. It provides the dsh CLI.

%prep
%setup -q -n package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a . %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh
install -d -m 0755 %{buildroot}%{_bindir}
ln -s ../lib/node_modules/@deepseek-ai/dsh/lib/bin.js %{buildroot}%{_bindir}/dsh

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh/lib/bin.js

%files
%license LICENSE
%doc README.md
%{_prefix}/lib/node_modules/@deepseek-ai/dsh
%{_bindir}/dsh

%changelog
%autochangelog
