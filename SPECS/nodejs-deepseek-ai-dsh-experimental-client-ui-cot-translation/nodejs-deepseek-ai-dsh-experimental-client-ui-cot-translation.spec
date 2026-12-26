# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-experimental-client-ui-cot-translation
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Optional machine translation of expanded reasoning, preserving original Session text
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:3390efce31ca439db95621516f4241d13b0808f0fdce88fd5da84b5ca5d50439
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-experimental-client-ui-cot-translation/-/dsh-experimental-client-ui-cot-translation-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-experimental-client-ui-cot-translation) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-experimental-translator) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-experimental-translator) = 0.3.0-rc.5

%description
Optional machine translation of expanded reasoning, preserving original Session text

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-client-ui-cot-translation/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-client-ui-cot-translation/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-client-ui-cot-translation

%changelog
%autochangelog
