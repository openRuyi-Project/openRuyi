# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-deepseek-llm-api-extensions
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Additive request-field registry for the official DeepSeek LLM API adapter
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:ed6229e62601abb63a25905cb964aee34d484f1a69a6709497252c9d6546ca27
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-deepseek-llm-api-extensions/-/dsh-deepseek-llm-api-extensions-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-deepseek-llm-api-extensions) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Additive request-field registry for the official DeepSeek LLM API adapter

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-deepseek-llm-api-extensions/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-deepseek-llm-api-extensions/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-deepseek-llm-api-extensions

%changelog
%autochangelog
