# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-plugin-market
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Discover tab of the dsh web Plugins page: browse configured plugin market indexes and install their bundles
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:047ed5d6c6be106454cd8cd6aef54059f9c0b21e94bb4d7fc5e2c2d21a595514
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-plugin-market/-/dsh-client-ui-plugin-market-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-plugin-market) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Discover tab of the dsh web Plugins page: browse configured plugin market indexes and install their bundles

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-plugin-market/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-plugin-market/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-plugin-market

%changelog
%autochangelog
