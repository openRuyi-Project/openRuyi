# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-experimental-voice-input-bundle
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Experimental voice input with DeepSeek cloud recognition through a DeepSeek account or API key, and optional local SenseVoice
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:b17878a9687b773e5eb296c33b61e213f0e9a65bb2c77924d5ea5260670e9b0c
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-experimental-voice-input-bundle/-/dsh-experimental-voice-input-bundle-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-experimental-voice-input-bundle) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-experimental-speech-to-text) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-speech-to-text-sensevoice) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-speech-to-text-deepseek) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-api-speech-to-text) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-client-ui-voice-input) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-experimental-speech-to-text) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-speech-to-text-sensevoice) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-speech-to-text-deepseek) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-api-speech-to-text) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-client-ui-voice-input) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Experimental voice input with DeepSeek cloud recognition through a DeepSeek account or API key, and optional local SenseVoice

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-voice-input-bundle/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-voice-input-bundle/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-voice-input-bundle

%changelog
%autochangelog
