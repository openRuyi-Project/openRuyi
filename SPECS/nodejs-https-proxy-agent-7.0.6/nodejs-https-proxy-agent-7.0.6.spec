# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-https-proxy-agent-7.0.6
Version:        7.0.6
Release:        %autorelease
Summary:        An HTTP(s) proxy `http.Agent` implementation for HTTPS
License:        MIT
URL:            https://github.com/TooTallNate/proxy-agents
VCS:            git:https://github.com/TooTallNate/proxy-agents.git
#!RemoteAsset:  sha256:673d549c6d4a9a6cc5ce1e772447ff5406cc8f8574b7726af6590232ed98e80a
Source0:        https://registry.npmjs.org/https-proxy-agent/-/https-proxy-agent-7.0.6.tgz
Provides:       npm(https-proxy-agent) = 7.0.6
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(agent-base) = 7.1.4
BuildRequires:  npm(debug) = 4.4.3
Requires:       npm(agent-base) = 7.1.4
Requires:       npm(debug) = 4.4.3

%description
An HTTP(s) proxy `http.Agent` implementation for HTTPS

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/https-proxy-agent-7.0.6/
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/https-proxy-agent-7.0.6/node_modules
ln -s %{_prefix}/lib/node_modules/agent-base-7.1.4 %{buildroot}%{_prefix}/lib/node_modules/https-proxy-agent-7.0.6/node_modules/agent-base
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/https-proxy-agent-7.0.6/node_modules
ln -s %{_prefix}/lib/node_modules/debug-4.4.3 %{buildroot}%{_prefix}/lib/node_modules/https-proxy-agent-7.0.6/node_modules/debug

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/https-proxy-agent-7.0.6/package.json

%files
%{_prefix}/lib/node_modules/https-proxy-agent-7.0.6

%changelog
%autochangelog
