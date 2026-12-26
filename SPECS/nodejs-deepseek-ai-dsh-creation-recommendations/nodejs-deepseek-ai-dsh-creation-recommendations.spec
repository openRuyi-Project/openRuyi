# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-creation-recommendations
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Create persistent removable interface plugins from explicit conversation needs
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:bb5b84d70ddd73100451e44d7a544cc101669baf664a764655511efdddf33430
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-creation-recommendations/-/dsh-creation-recommendations-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-creation-recommendations) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(yaml) = 2.9.1
BuildRequires:  npm(resolve.exports) = 2.0.4
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-creation-recommendations) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-action-cards) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-action-cards) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-official-bundles) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-plugin-manager) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-skill) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(yaml) = 2.9.1
Requires:       npm(resolve.exports) = 2.0.4
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/dsh-client-ui-creation-recommendations) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-action-cards) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-client-ui-action-cards) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-official-bundles) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-plugin-manager) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-skill) = 0.3.0-rc.5

%description
Create persistent removable interface plugins from explicit conversation needs

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-creation-recommendations/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-creation-recommendations/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-creation-recommendations

%changelog
%autochangelog
