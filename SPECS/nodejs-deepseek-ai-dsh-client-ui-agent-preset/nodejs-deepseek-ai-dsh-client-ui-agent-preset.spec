# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-agent-preset
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Agent-preset surfaces: the default for later sessions, this session's seat, and the composition editor
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:9e7be6442ca2b5a22cec841c330e195b6b70c79b3bb24daf0e58ad4f60964963
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-agent-preset/-/dsh-client-ui-agent-preset-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-agent-preset) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Agent-preset surfaces: the default for later sessions, this session's seat, and the composition editor

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-agent-preset/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-agent-preset/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-agent-preset

%changelog
%autochangelog
