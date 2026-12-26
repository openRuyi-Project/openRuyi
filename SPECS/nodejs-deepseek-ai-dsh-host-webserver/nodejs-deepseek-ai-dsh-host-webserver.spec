# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-host-webserver
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Web route-registration plugin: HTTP and upgrade routes, per-Peer index transform taps, and static dist fallback
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:b2ce11868df91ae3fd25db1290e2cd145571d2c585b0baed6ef3d1949892cd36
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-host-webserver/-/dsh-host-webserver-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-host-webserver) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(compression) = 1.8.2
BuildRequires:  npm(ipaddr.js) = 2.5.0
BuildRequires:  npm(negotiator) = 1.1.0
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(compression) = 1.8.2
Requires:       npm(ipaddr.js) = 2.5.0
Requires:       npm(negotiator) = 1.1.0
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Web route-registration plugin: HTTP and upgrade routes, per-Peer index transform taps, and static dist fallback

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-webserver/
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-webserver/node_modules
ln -s %{_prefix}/lib/node_modules/negotiator-1.1.0 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-webserver/node_modules/negotiator

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-webserver/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-webserver

%changelog
%autochangelog
