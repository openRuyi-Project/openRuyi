# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-tool-subagent-control
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Shared messaging, interruption, and child discovery tools for subagents
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:72afb43af9eedcaa587809e59e5c7897f3d081a20f346baff51ae6028a8d4962
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-tool-subagent-control/-/dsh-tool-subagent-control-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-tool-subagent-control) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-subagent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-system-prompt) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-subagent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-system-prompt) = 0.3.0-rc.5

%description
Shared messaging, interruption, and child discovery tools for subagents

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-tool-subagent-control/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-tool-subagent-control/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-tool-subagent-control

%changelog
%autochangelog
