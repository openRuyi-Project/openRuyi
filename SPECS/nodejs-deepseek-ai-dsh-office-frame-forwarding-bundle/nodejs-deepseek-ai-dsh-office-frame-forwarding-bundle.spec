# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-office-frame-forwarding-bundle
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Experimental native read-only Office preview; disabled by default, renders only in Desktop
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:a7f397a0928a44860ff116ed6570e592ca179a4ff75d456a63ac9f63f2383d8c
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-office-frame-forwarding-bundle/-/dsh-office-frame-forwarding-bundle-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-office-frame-forwarding-bundle) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-client-ui-office-frame-forwarding) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-frame-forwarding) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-client-ui-office-frame-forwarding) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-frame-forwarding) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Experimental native read-only Office preview; disabled by default, renders only in Desktop

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-office-frame-forwarding-bundle/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-office-frame-forwarding-bundle/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-office-frame-forwarding-bundle

%changelog
%autochangelog
