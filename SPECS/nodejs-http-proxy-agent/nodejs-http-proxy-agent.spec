# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-http-proxy-agent
Version:        9.1.0
Release:        %autorelease
Summary:        An HTTP(s) proxy `http.Agent` implementation for HTTP
License:        MIT
URL:            https://github.com/TooTallNate/proxy-agents
VCS:            git:https://github.com/TooTallNate/proxy-agents.git
#!RemoteAsset:  sha256:f2ed1cb76e17c20a8e89dfb79709567b5feb673c9b53b7d731e3329f55e5a72e
Source0:        https://registry.npmjs.org/http-proxy-agent/-/http-proxy-agent-9.1.0.tgz
Provides:       npm(http-proxy-agent) = 9.1.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(debug) = 4.4.3
BuildRequires:  npm(agent-base) = 9.0.0
BuildRequires:  npm(proxy-agent-negotiate) = 1.1.0
Requires:       npm(debug) = 4.4.3
Requires:       npm(agent-base) = 9.0.0
Requires:       npm(proxy-agent-negotiate) = 1.1.0

%description
An HTTP(s) proxy `http.Agent` implementation for HTTP

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/http-proxy-agent/
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/http-proxy-agent/node_modules
ln -s %{_prefix}/lib/node_modules/debug-4.4.3 %{buildroot}%{_prefix}/lib/node_modules/http-proxy-agent/node_modules/debug
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/http-proxy-agent/node_modules
ln -s %{_prefix}/lib/node_modules/agent-base-9.0.0 %{buildroot}%{_prefix}/lib/node_modules/http-proxy-agent/node_modules/agent-base

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/http-proxy-agent/package.json

%files
%{_prefix}/lib/node_modules/http-proxy-agent

%changelog
%autochangelog
