# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-settings-agent-loop
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Settings page of the agent loop on the dsh web client's Plugins page: the parallel tool-call cap of the agent-loop namespace
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:e3acc1be736711fefa2a067983a4ebb8fb1299185e89413e7b423de5d2e6aad8
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-settings-agent-loop/-/dsh-client-ui-settings-agent-loop-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-settings-agent-loop) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Settings page of the agent loop on the dsh web client's Plugins page: the parallel tool-call cap of the agent-loop namespace

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-settings-agent-loop/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-settings-agent-loop/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-settings-agent-loop

%changelog
%autochangelog
