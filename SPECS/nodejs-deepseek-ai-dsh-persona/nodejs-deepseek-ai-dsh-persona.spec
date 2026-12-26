# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-persona
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Composition-authored deployment persona section for the DeepSeek Harness
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:d1a34d8f2dac7a71620a1af97ede0edb1dc380fff708d0d6ee5dbe3e78eb993f
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-persona/-/dsh-persona-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-persona) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/dsh-system-prompt) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/dsh-system-prompt) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Composition-authored deployment persona section for the DeepSeek Harness

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-persona/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-persona/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-persona

%changelog
%autochangelog
