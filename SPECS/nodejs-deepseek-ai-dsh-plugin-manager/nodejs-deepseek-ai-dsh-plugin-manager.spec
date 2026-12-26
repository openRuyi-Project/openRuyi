# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-plugin-manager
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Current-profile plugin and bundle management shared by dsh CLI, Web and agent tools
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:1309bf255c48ecb4a5dc6fbe843cb3ff1f3447085eb1854b24d64895a5d03618
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-plugin-manager/-/dsh-plugin-manager-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-plugin-manager) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-app-boot) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-atomic-write) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-official-bundles) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(execa) = 10.2.1
BuildRequires:  npm(semver) = 7.8.6
BuildRequires:  npm(yaml) = 2.9.1
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-plugin-detail) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
BuildRequires:  npm(hosted-git-info) = 9.0.3
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
BuildRequires:  npm(@deepseek-ai/dsh-host-plugin-inventory) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sandbox-policy) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sandbox) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-app-boot) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-atomic-write) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-official-bundles) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(execa) = 10.2.1
Requires:       npm(semver) = 7.8.6
Requires:       npm(yaml) = 2.9.1
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-plugin-detail) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
Requires:       npm(hosted-git-info) = 9.0.3
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
Requires:       npm(@deepseek-ai/dsh-host-plugin-inventory) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sandbox-policy) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sandbox) = 0.3.0-rc.5

%description
Current-profile plugin and bundle management shared by dsh CLI, Web and agent tools

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-plugin-manager/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-plugin-manager/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-plugin-manager

%changelog
%autochangelog
