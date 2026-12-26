# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-upstream-skills
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Host Service of CLI app plugins: each plugin registers its entry skill and a pinned directory of the vendor's GitHub repository, and the Service downloads that directory into the DSH cache and lists the entry skill over it
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:9b2c5a43864dc8a2746ca7c2e95e7c26834cf89dd4647c5f2e5bab9ab1fc5644
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-upstream-skills/-/dsh-upstream-skills-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-upstream-skills) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-home-paths) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(tar) = 7.5.24
BuildRequires:  npm(yaml) = 2.9.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-skill) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-home-paths) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(tar) = 7.5.24
Requires:       npm(yaml) = 2.9.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-skill) = 0.3.0-rc.5

%description
Host Service of CLI app plugins: each plugin registers its entry skill and a pinned directory of the vendor's GitHub repository, and the Service downloads that directory into the DSH cache and lists the entry skill over it

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-upstream-skills/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-upstream-skills/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-upstream-skills

%changelog
%autochangelog
