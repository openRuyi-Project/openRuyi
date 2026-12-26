# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-session-title-first-prompt-llm
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        First-message LLM provider plugin for DeepSeek Harness session titles
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:f77dc41ed8f70df7cf2d68207a72ad2452e2158acc07f9c3786a5c413628a49f
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-session-title-first-prompt-llm/-/dsh-session-title-first-prompt-llm-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-session-title-first-prompt-llm) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-title) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-title-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-title) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-title-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
First-message LLM provider plugin for DeepSeek Harness session titles

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-title-first-prompt-llm/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-title-first-prompt-llm/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-title-first-prompt-llm

%changelog
%autochangelog
