# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-session-persistence-jsonl
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        JSONL durable session persistence backend for the DeepSeek Harness
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:aeb8b65888faf3f4a70983dd0cc0d217119be096ad51bfa9c6b7ec55cb935934
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-session-persistence-jsonl/-/dsh-session-persistence-jsonl-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-session-persistence-jsonl) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-format) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-format-catalog) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-format-v3-to-v4) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/node-addon-system) = 0.1.2
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(koffi) = 3.1.1
BuildRequires:  npm(p-limit) = 7.3.3
BuildRequires:  npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-store) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-persistence) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-format) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-format-catalog) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-format-v3-to-v4) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/node-addon-system) = 0.1.2
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(koffi) = 3.1.1
Requires:       npm(p-limit) = 7.3.3
Requires:       npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-store) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-persistence) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
JSONL durable session persistence backend for the DeepSeek Harness

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-persistence-jsonl/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-persistence-jsonl/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-persistence-jsonl

%changelog
%autochangelog
