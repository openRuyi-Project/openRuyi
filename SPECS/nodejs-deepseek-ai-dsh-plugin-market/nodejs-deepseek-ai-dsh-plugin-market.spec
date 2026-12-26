# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-plugin-market
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Configured plugin market indexes for the Web Discover page and the plugin_market agent tool
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:bffac2f1a8b4161682c46af5edf5efb9bc4be21c385ab8aa300065c5a6eb0a28
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-plugin-market/-/dsh-plugin-market-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-plugin-market) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-app-boot) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-atomic-write) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-package-manifest) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-plugin-detail) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-plugin-market-index) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(execa) = 10.2.1
BuildRequires:  npm(hosted-git-info) = 9.0.3
BuildRequires:  npm(minisearch) = 7.3.0
BuildRequires:  npm(semver) = 7.8.6
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
BuildRequires:  npm(@deepseek-ai/dsh-plugin-manager) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-app-boot) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-atomic-write) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-package-manifest) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-plugin-detail) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-plugin-market-index) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(execa) = 10.2.1
Requires:       npm(hosted-git-info) = 9.0.3
Requires:       npm(minisearch) = 7.3.0
Requires:       npm(semver) = 7.8.6
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
Requires:       npm(@deepseek-ai/dsh-plugin-manager) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5

%description
Configured plugin market indexes for the Web Discover page and the plugin_market agent tool

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-plugin-market/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-plugin-market/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-plugin-market

%changelog
%autochangelog
