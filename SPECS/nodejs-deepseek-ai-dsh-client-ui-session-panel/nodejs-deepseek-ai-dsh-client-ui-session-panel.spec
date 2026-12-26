# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-session-panel
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Floating Session panel opened from the Session header, composed of sections that plugins register
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:2e89322fa26ecc90da037e5de869a2ee2e7be84e6d4ca7b113a3d8cd7cd207dc
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-session-panel/-/dsh-client-ui-session-panel-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-session-panel) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Floating Session panel opened from the Session header, composed of sections that plugins register

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-session-panel/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-session-panel/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-session-panel

%changelog
%autochangelog
