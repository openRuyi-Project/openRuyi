# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-plugin-recommendations
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Official plugin suggestions with explicit user activation and persistent conversation decisions
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:aefd949780acce7e9855ab927a067c37bd6c1b2fc0595882da7ab1a6916f15d8
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-plugin-recommendations/-/dsh-plugin-recommendations-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-plugin-recommendations) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-plugin-recommendations) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-action-cards) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-action-cards) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-official-bundles) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-plugin-manager) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-app-boot) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-skill) = 0.3.0-rc.5
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/dsh-client-ui-plugin-recommendations) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-action-cards) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-action-cards) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-official-bundles) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-plugin-manager) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-app-boot) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-skill) = 0.3.0-rc.5

%description
Official plugin suggestions with explicit user activation and persistent conversation decisions

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-plugin-recommendations/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-plugin-recommendations/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-plugin-recommendations

%changelog
%autochangelog
