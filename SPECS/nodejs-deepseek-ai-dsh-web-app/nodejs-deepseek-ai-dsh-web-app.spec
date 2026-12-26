# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-web-app
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        The dsh browser-surface bundle: the web patch layer over dsh-base plus the runtime glue plugin (frontend dist serving, bash runtime variables, URL line)
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:19fcaf990acc85a5964f026ed1d42671522cd022d41044ac0ec7a16a273861c2
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-web-app/-/dsh-web-app-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-web-app) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-frame-forwarding) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-cua) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-computer-use) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-app-cast) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-cua-animations) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-host-authentication-token) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent-instructions) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent-preset) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent-preset-registry) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent-tool-presentation) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-api-job-controller) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-api-remotes) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-api-session-controller) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-api-settings-controller) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-api-terminal-controller) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-api-workspace-controller) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-api-workspace-files) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-app-boot) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-connection) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-file-upload) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-hmr) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-locale) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-modules) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-product-analytics) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-resources) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-script-realm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-script-realm-iframe) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-shortcuts) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-account-notifications) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-agent-preset) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-agent-team) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-approval) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-attachment) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-brand-official) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-chat) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-commands) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-connector-account) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-context-menu) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-conversation) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-cordis) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-deliverables) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-directory-picker-browse) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-directory-picker-native) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-entry-customization) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-file-actions) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-file-drag) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-goal) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-input-trigger) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-jobs) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-layout) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-message-feedback) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-model-selection) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-open-in-app) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-permission-presets) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-plan) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-plugin-manager) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-reference) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-renderer) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-responsive) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-schedule) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-session-panel) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-secret-mask) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-session) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-session-status) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-settings) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-settings-account) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-settings-agent-loop) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-settings-general) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-settings-models) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-settings-session-log) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-settings-shell) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-settings-subagent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-settings-web-search) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-shortcuts) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-sidebar) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-sidebar-browser) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-sidebar-documentpreview) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-sidebar-files) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-sidebar-right) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-sidebar-terminal) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-skill) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-subagent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-theme) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-tool) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-trajectory) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-user-questions) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-workflow-run) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-workspace) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-cmdline) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-command-compact) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-command-goal) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-compaction-basic) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-compaction-tool-result-pruner) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-cordis-client-runner) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-cordis-host-runner) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-deliverable-file-references) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-file-reference) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-file-reference-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-harness-dev-context) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-host-directory-picker-auto) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-host-directory-picker-browse) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-host-directory-picker-native) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-host-frontend-static) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-host-open-in-app) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-host-plugin-inventory) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-host-product-telemetry-otel) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-host-webserver) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-latest-reminder) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-launch-environment) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-mcp-account) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-mcp-manager) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-message-feedback) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-message-quotes) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-office-kit) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-persona) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-plan-mode) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-plugin-manager) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-plugin-market) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-schedule) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-log-export) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-reference) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-stats) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-turn-outline) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-shared-texture) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-skill-filesystem) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-skill-office) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-terminal) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-terminal-bash) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-time-context) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-ask-user) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-bash) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-bash-persistent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-cordis) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-document) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-registry-native) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-registry-ptc) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-fs) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-fs-search) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-goal) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-jobs) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-present) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-pwsh) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-pwsh-persistent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-schedule) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-session-control) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-skill) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-subagent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-subagent-control) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-todo) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-web) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-workflow) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-workspace-dependencies) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-web-frontend) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-workflow-ptc) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-working-directory-context) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-workspace) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-workspace-changes) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(commander) = 15.1.0
BuildRequires:  npm(open) = 11.0.4
BuildRequires:  npm(@deepseek-ai/dsh-device-hub) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-device-info) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-remote-connection) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-action-cards) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-action-cards) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-creation-recommendations) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-creation-recommendations) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-plugin-recommendations) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-plugin-recommendations) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-react) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-slots) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-primitives) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-dockkit) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-deepseek-chat-import) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-cua-windows) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
BuildRequires:  npm(@deepseek-ai/dsh-shell-env) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-frame-forwarding) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-cua) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-computer-use) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-app-cast) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-cua-animations) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-host-authentication-token) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent-instructions) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent-preset) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent-preset-registry) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent-tool-presentation) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-api-job-controller) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-api-remotes) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-api-session-controller) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-api-settings-controller) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-api-terminal-controller) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-api-workspace-controller) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-api-workspace-files) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-app-boot) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-connection) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-file-upload) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-hmr) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-locale) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-modules) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-product-analytics) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-resources) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-script-realm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-script-realm-iframe) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-shortcuts) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-account-notifications) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-agent-preset) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-agent-team) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-approval) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-attachment) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-brand-official) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-chat) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-commands) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-connector-account) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-context-menu) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-conversation) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-cordis) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-deliverables) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-directory-picker-browse) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-directory-picker-native) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-entry-customization) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-file-actions) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-file-drag) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-goal) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-input-trigger) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-jobs) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-layout) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-message-feedback) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-model-selection) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-open-in-app) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-permission-presets) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-plan) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-plugin-manager) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-reference) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-renderer) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-responsive) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-schedule) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-session-panel) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-secret-mask) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-session) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-session-status) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-settings) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-settings-account) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-settings-agent-loop) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-settings-general) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-settings-models) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-settings-session-log) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-settings-shell) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-settings-subagent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-settings-web-search) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-shortcuts) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-sidebar) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-sidebar-browser) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-sidebar-documentpreview) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-sidebar-files) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-sidebar-right) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-sidebar-terminal) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-skill) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-subagent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-theme) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-tool) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-trajectory) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-user-questions) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-workflow-run) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-workspace) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-cmdline) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-command-compact) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-command-goal) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-compaction-basic) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-compaction-tool-result-pruner) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-cordis-client-runner) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-cordis-host-runner) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-deliverable-file-references) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-file-reference) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-file-reference-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-harness-dev-context) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-host-directory-picker-auto) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-host-directory-picker-browse) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-host-directory-picker-native) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-host-frontend-static) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-host-open-in-app) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-host-plugin-inventory) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-host-product-telemetry-otel) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-host-webserver) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-latest-reminder) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-launch-environment) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-mcp-account) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-mcp-manager) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-message-feedback) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-message-quotes) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-office-kit) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-persona) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-plan-mode) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-plugin-manager) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-plugin-market) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-schedule) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-log-export) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-reference) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-stats) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-turn-outline) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-shared-texture) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-skill-filesystem) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-skill-office) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-terminal) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-terminal-bash) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-time-context) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-ask-user) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-bash) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-bash-persistent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-cordis) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-document) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-registry-native) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-registry-ptc) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-fs) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-fs-search) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-goal) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-jobs) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-present) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-pwsh) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-pwsh-persistent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-schedule) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-session-control) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-skill) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-subagent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-subagent-control) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-todo) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-web) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-workflow) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-workspace-dependencies) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-web-frontend) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-workflow-ptc) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-working-directory-context) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-workspace) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-workspace-changes) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(commander) = 15.1.0
Requires:       npm(open) = 11.0.4
Requires:       npm(@deepseek-ai/dsh-device-hub) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-device-info) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-remote-connection) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-action-cards) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-action-cards) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-creation-recommendations) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-creation-recommendations) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-plugin-recommendations) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-plugin-recommendations) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-react) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-slots) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-primitives) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-dockkit) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-deepseek-chat-import) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-cua-windows) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
Requires:       npm(@deepseek-ai/dsh-shell-env) = 0.3.0-rc.5

%description
The dsh browser-surface bundle: the web patch layer over dsh-base plus the runtime glue plugin (frontend dist serving, bash runtime variables, URL line)

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-web-app/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-web-app/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-web-app

%changelog
%autochangelog
