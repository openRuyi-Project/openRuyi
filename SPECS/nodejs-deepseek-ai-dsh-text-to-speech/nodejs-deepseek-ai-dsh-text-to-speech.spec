# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-text-to-speech
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Experimental speech synthesis with independently registered providers
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:87665eb26df3dbc9d5a1b5d81f2436c4818785a024d27a24dc9c946e3215b264
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-text-to-speech/-/dsh-text-to-speech-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-text-to-speech) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-settings) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-settings) = 0.3.0-rc.5

%description
Experimental speech synthesis with independently registered providers

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-text-to-speech/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-text-to-speech/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-text-to-speech

%changelog
%autochangelog
