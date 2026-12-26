# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-conversation
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Target-neutral Conversation assembly, shell, composer, queue, and view navigation
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:cd109b88fcf917c55a718ed07b37c4d6d3e447b8215969ef557de008a6633f5d
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-conversation/-/dsh-client-ui-conversation-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-conversation) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Target-neutral Conversation assembly, shell, composer, queue, and view navigation

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-conversation/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-conversation/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-conversation

%changelog
%autochangelog
