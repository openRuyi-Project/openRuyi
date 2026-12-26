# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-account-notifications
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Display account notifications and refresh localized content
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:7d83b6db81c251e01cb50cf02b5a9ab3227af60aceb72e2028cfaa098a0811c9
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-account-notifications/-/dsh-client-ui-account-notifications-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-account-notifications) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Display account notifications and refresh localized content

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-account-notifications/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-account-notifications/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-account-notifications

%changelog
%autochangelog
