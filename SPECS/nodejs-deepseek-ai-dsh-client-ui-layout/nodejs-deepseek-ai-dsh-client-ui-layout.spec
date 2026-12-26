# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-layout
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Shell plugin: three-column AppFrame with drag handles, ctx.layout viewing-state service (navigation + panels)
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:2a50f892f23d503a15e180c0ca6591a59c6bc8b3c99e2300b74ae2d7a57dd7e5
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-layout/-/dsh-client-ui-layout-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-layout) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Shell plugin: three-column AppFrame with drag handles, ctx.layout viewing-state service (navigation + panels)

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-layout/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-layout/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-layout

%changelog
%autochangelog
