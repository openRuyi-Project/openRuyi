# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-harness-dev-context
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Model context naming the DeepSeek Harness checkout and Web GUI URL without letting either change the system prompt
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:734ea7d791b80849bcb14a02c071fd80eb85e71bf8eefb58aee0e40b8311253a
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-harness-dev-context/-/dsh-harness-dev-context-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-harness-dev-context) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-projection) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-system-prompt) = 0.3.0-rc.5
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-projection) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-system-prompt) = 0.3.0-rc.5

%description
Model context naming the DeepSeek Harness checkout and Web GUI URL without letting either change the system prompt

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-harness-dev-context/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-harness-dev-context/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-harness-dev-context

%changelog
%autochangelog
