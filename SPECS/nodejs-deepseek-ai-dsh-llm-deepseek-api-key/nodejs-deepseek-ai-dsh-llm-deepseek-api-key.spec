# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-llm-deepseek-api-key
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        DeepSeek api-key provider authentication and discovery
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:421932809a34bfbce44ce0277e835c581020d3ff692ef5acf1bd2f5f69c4e8af
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-llm-deepseek-api-key/-/dsh-llm-deepseek-api-key-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-llm-deepseek-api-key) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm-deepseek) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-launch-environment) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-credentials) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-deepseek-auth) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm-deepseek) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-launch-environment) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-credentials) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-deepseek-auth) = 0.3.0-rc.5

%description
DeepSeek api-key provider authentication and discovery

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-llm-deepseek-api-key/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-llm-deepseek-api-key/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-llm-deepseek-api-key

%changelog
%autochangelog
