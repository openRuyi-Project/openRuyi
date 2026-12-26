# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-device-info
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        On-demand browser device information from User-Agent and browser APIs
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:472b8f81528b2271bb9a0d472150edbc0b4a3f5f91fe93102d15f13342230c71
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-device-info/-/dsh-client-ui-device-info-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-device-info) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
On-demand browser device information from User-Agent and browser APIs

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-device-info/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-device-info/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-device-info

%changelog
%autochangelog
