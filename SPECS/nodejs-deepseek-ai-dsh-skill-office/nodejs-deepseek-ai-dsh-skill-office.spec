# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-skill-office
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Bundled Word, PowerPoint, and Excel workflows and Office operation guidance
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:fafcfacc713cfcaad17691f69f3bad896147c01c3ec420fffaa658b5587e787a
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-skill-office/-/dsh-skill-office-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-skill-office) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(yaml) = 2.9.1
BuildRequires:  npm(@deepseek-ai/dsh-skill) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(yaml) = 2.9.1
Requires:       npm(@deepseek-ai/dsh-skill) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Bundled Word, PowerPoint, and Excel workflows and Office operation guidance

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-skill-office/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-skill-office/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-skill-office

%changelog
%autochangelog
