# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-experimental-inspector-profile
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Optional Web bundle for raw Session logs and Chat node inspection
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:8b07e0d3a1000b1ede749ccbdab36a439685a107ca52c9e26fbb0e9a628f36f8
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-experimental-inspector-profile/-/dsh-experimental-inspector-profile-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-experimental-inspector-profile) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-slot-inspector) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-inspector) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-session-inspector) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-client-ui-stats) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-client-ui-slot-inspector) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-inspector) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-session-inspector) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-client-ui-stats) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Optional Web bundle for raw Session logs and Chat node inspection

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-inspector-profile/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-inspector-profile/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-inspector-profile

%changelog
%autochangelog
