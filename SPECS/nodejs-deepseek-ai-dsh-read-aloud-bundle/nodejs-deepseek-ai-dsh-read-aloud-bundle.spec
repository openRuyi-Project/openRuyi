# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-read-aloud-bundle
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Experimental read-aloud of assistant replies with DeepSeek cloud speech synthesis
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:0d7da26206eaebb70745f84aaa5e8bb7a2517b567e3551d9bcaf8721518aa09a
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-read-aloud-bundle/-/dsh-read-aloud-bundle-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-read-aloud-bundle) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-text-to-speech) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-text-to-speech-deepseek) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-read-aloud) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-read-aloud) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-text-to-speech) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-text-to-speech-deepseek) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-read-aloud) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-read-aloud) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Experimental read-aloud of assistant replies with DeepSeek cloud speech synthesis

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-read-aloud-bundle/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-read-aloud-bundle/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-read-aloud-bundle

%changelog
%autochangelog
