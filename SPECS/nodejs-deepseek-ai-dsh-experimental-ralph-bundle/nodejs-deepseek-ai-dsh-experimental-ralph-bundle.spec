# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-experimental-ralph-bundle
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Run explicitly requested repeated work with fresh agents.
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:515bb78fd2add2e963bd3041776d00dd0ff7e8f01a1b5a404d49b024ce58fe69
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-experimental-ralph-bundle/-/dsh-experimental-ralph-bundle-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-experimental-ralph-bundle) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-tool-ralph) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-workflow-ptc) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-tool-ralph) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-workflow-ptc) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Run explicitly requested repeated work with fresh agents.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-ralph-bundle/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-ralph-bundle/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-ralph-bundle

%changelog
%autochangelog
