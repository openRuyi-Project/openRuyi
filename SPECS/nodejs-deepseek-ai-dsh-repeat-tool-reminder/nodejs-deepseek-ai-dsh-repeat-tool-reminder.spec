# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-repeat-tool-reminder
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Repeat-tool-call guard plugin: advisory reminders when an agent loops on identical tool calls
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:12acf05f34bbb336407265d8be3ebf9f5a4d1642f862a463c5edbe44f9ccdb87
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-repeat-tool-reminder/-/dsh-repeat-tool-reminder-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-repeat-tool-reminder) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Repeat-tool-call guard plugin: advisory reminders when an agent loops on identical tool calls

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-repeat-tool-reminder/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-repeat-tool-reminder/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-repeat-tool-reminder

%changelog
%autochangelog
