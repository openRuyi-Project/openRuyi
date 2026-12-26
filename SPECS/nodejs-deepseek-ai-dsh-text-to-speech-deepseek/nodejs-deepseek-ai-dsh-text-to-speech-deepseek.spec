# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-text-to-speech-deepseek
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        DeepSeek speech synthesis through the /v1/tools/tts API, authenticated by the DeepSeek account or API key
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:6ad5751ac0a6ccb25c2aa95622a44c3d4c01d79eb8b123c1e5f39885ea2567b8
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-text-to-speech-deepseek/-/dsh-text-to-speech-deepseek-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-text-to-speech-deepseek) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-credentials) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-deepseek-auth) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-text-to-speech) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-credentials) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-deepseek-auth) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-text-to-speech) = 0.3.0-rc.5

%description
DeepSeek speech synthesis through the /v1/tools/tts API, authenticated by the DeepSeek account or API key

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-text-to-speech-deepseek/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-text-to-speech-deepseek/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-text-to-speech-deepseek

%changelog
%autochangelog
