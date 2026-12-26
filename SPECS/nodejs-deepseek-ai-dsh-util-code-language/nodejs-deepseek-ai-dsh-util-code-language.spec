# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-util-code-language
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Single file-extension to syntax-highlighting language table shared by Client code surfaces and the Host read card
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:ac5c2c15b0e89a2c19b9268d9ad60d14579a94d715ca48bd288422563a1dcb46
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-util-code-language/-/dsh-util-code-language-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-util-code-language) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Single file-extension to syntax-highlighting language table shared by Client code surfaces and the Host read card

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-code-language/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-code-language/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-code-language

%changelog
%autochangelog
