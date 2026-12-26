# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-base
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        The shared dsh core as a profile bundle: the first patch layer of base-backed profiles, inserting core rows over the empty profile root
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:bfca282a5380afebafece5901a31ff1c5a91fb1d98a6441c0471c8c81935740d
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-base/-/dsh-base-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-base) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis-plugin-timer) = 1.3.1
BuildRequires:  npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent-default-model) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent-instructions) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent-loop) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent-preset-registry) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent-team) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-api-gateway) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-api-remote-access) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-attachment-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-authorization) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-bash-sandbox) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-cli-account) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-command-compact) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-command-feedback) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-command-goal) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-commands) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-compaction-basic) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-compaction-image-offload) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-compaction-tool-result-pruner) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-config-editor) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-credentials-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-deepseek-account) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-deepseek-auth) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-deepseek-llm-api-extensions) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-fs-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-fs-observation-policy) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-fs-sandbox) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-goal) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-goal-round-driver) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-hmr) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-jobs-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm-deepseek-account) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm-deepseek-api-key) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm-pi-ai) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm-retry) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-mcp-resources) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-otel) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-permission-presets) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-plan-mode) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-plugin-manager) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-plugin-package-inventory-deepseek) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-ptc-runtime-node) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-pwsh-sandbox) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-repeat-tool-reminder) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sandbox-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sandbox-policy) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-checkpoint-policy) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-data-persisted) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-log-deepseek) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-persistence-jsonl) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-projection) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-projection-cache) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-query-sqlite) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-store) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-telemetry-otel) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-title) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-title-first-prompt-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-settings) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-shell-env) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-skill) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-skill-filesystem) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-spill-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-spill-policy) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-storage) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-storage-domain) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-storage-json) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-subagent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-subagent-fork-in-process) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-subagent-spawn-in-process) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-subprocess-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-system-prompt) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-token-meter) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-agent-team) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-bash) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-call-timeout-policy) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-registry-native) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-registry-ptc) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-fs) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-fs-search) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-goal) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-jobs) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-present) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-pwsh) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-skill) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-subagent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-subagent-control) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-todo) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-web) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-workflow) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-typert-loader) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-typert-registry) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-upstream-skills) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-user-approval) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-user-questions) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-web) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-web-deepseek-api) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-web-fetch-http) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-web-search-deepseek) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-workflow-ptc) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-working-directory) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-working-directory-context) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis-plugin-timer) = 1.3.1
Requires:       npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent-default-model) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent-instructions) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent-loop) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent-preset-registry) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent-team) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-api-gateway) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-api-remote-access) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-attachment-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-authorization) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-bash-sandbox) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-cli-account) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-command-compact) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-command-feedback) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-command-goal) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-commands) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-compaction-basic) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-compaction-image-offload) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-compaction-tool-result-pruner) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-config-editor) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-credentials-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-deepseek-account) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-deepseek-auth) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-deepseek-llm-api-extensions) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-fs-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-fs-observation-policy) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-fs-sandbox) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-goal) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-goal-round-driver) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-hmr) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-jobs-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm-deepseek-account) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm-deepseek-api-key) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm-pi-ai) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm-retry) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-mcp-resources) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-otel) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-permission-presets) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-plan-mode) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-plugin-manager) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-plugin-package-inventory-deepseek) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-ptc-runtime-node) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-pwsh-sandbox) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-repeat-tool-reminder) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sandbox-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sandbox-policy) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-checkpoint-policy) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-data-persisted) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-log-deepseek) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-persistence-jsonl) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-projection) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-projection-cache) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-query-sqlite) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-store) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-telemetry-otel) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-title) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-title-first-prompt-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-settings) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-shell-env) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-skill) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-skill-filesystem) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-spill-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-spill-policy) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-storage) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-storage-domain) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-storage-json) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-subagent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-subagent-fork-in-process) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-subagent-spawn-in-process) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-subprocess-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-system-prompt) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-token-meter) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-agent-team) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-bash) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-call-timeout-policy) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-registry-native) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-registry-ptc) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-fs) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-fs-search) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-goal) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-jobs) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-present) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-pwsh) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-skill) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-subagent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-subagent-control) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-todo) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-web) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-workflow) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-typert-loader) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-typert-registry) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-upstream-skills) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-user-approval) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-user-questions) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-web) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-web-deepseek-api) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-web-fetch-http) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-web-search-deepseek) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-workflow-ptc) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-working-directory) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-working-directory-context) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
The shared dsh core as a profile bundle: the first patch layer of base-backed profiles, inserting core rows over the empty profile root

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-base/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-base/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-base

%changelog
%autochangelog
