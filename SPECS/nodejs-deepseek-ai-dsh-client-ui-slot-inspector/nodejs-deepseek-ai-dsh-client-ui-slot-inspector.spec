# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-slot-inspector
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Experimental Slot and Factory tree inspector tab in the Developer tools bottom panel
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:117498a1de2e9175afc52b56d9fb3d2deaf2597fd73b0e1e22628badf306a24a
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-slot-inspector/-/dsh-client-ui-slot-inspector-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-slot-inspector) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Experimental Slot and Factory tree inspector tab in the Developer tools bottom panel

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-slot-inspector/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-slot-inspector/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-slot-inspector

%changelog
%autochangelog
