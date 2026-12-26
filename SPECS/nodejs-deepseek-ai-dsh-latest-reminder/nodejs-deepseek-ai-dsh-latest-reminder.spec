# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-latest-reminder
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Durable per-turn user metadata in the DeepSeek chat application's reminder format
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:257449614ef8f0c5aabfd3991bb2b4da4ac456cafbf13655aea59d86f67213c4
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-latest-reminder/-/dsh-latest-reminder-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-latest-reminder) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5

%description
Durable per-turn user metadata in the DeepSeek chat application's reminder format

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-latest-reminder/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-latest-reminder/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-latest-reminder

%changelog
%autochangelog
