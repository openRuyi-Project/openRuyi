# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-experimental-cot-translation-bundle
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Experimental machine translation of expanded reasoning
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:706e8566ed2621d80c12e5e5ded8610a9c715fda039608f870c58bc592b9dbc8
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-experimental-cot-translation-bundle/-/dsh-experimental-cot-translation-bundle-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-experimental-cot-translation-bundle) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-experimental-translator) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-client-ui-cot-translation) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-experimental-translator) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-client-ui-cot-translation) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Experimental machine translation of expanded reasoning

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-cot-translation-bundle/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-cot-translation-bundle/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-cot-translation-bundle

%changelog
%autochangelog
