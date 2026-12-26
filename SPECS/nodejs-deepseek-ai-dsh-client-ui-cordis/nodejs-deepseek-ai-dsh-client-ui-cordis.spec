# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-cordis
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Cordis dynamic-plugin definition card: the keyed cordis_define tool row with its run/stop switch
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:2fe99576aa3666457bab3d2bc11b731fe18c0e7d0f08468b0f5da92f10eba7d6
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-cordis/-/dsh-client-ui-cordis-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-cordis) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Cordis dynamic-plugin definition card: the keyed cordis_define tool row with its run/stop switch

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-cordis/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-cordis/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-cordis

%changelog
%autochangelog
