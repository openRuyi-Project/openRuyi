# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-cua-windows
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Windows C# computer use through shared application and window objects
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:21176386a20e4161b6eb6c8dd30f94e3094f0149020a919fa843025513b1975b
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-cua-windows/-/dsh-cua-windows-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-cua-windows) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/dsh-cua) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/dsh-native-command) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-atomic-write) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-computer-use) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-system-prompt) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-user-questions) = 0.3.0-rc.5
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/dsh-cua) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/dsh-native-command) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-atomic-write) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-computer-use) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-system-prompt) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-user-questions) = 0.3.0-rc.5

%description
Windows C# computer use through shared application and window objects

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-cua-windows/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-cua-windows/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-cua-windows

%changelog
%autochangelog
