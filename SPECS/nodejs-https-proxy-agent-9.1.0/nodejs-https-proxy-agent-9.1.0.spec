# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-https-proxy-agent-9.1.0
Version:        9.1.0
Release:        %autorelease
Summary:        An HTTP(s) proxy `http.Agent` implementation for HTTPS
License:        MIT
URL:            https://github.com/TooTallNate/proxy-agents
VCS:            git:https://github.com/TooTallNate/proxy-agents.git
#!RemoteAsset:  sha256:83f0437965488900299d36489c7c2e25a05baa6583d388ce0d41d1e5d5c8c369
Source0:        https://registry.npmjs.org/https-proxy-agent/-/https-proxy-agent-9.1.0.tgz
Provides:       npm(https-proxy-agent) = 9.1.0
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
An HTTP(s) proxy `http.Agent` implementation for HTTPS

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/https-proxy-agent-9.1.0/
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/https-proxy-agent-9.1.0/node_modules
ln -s %{_prefix}/lib/node_modules/debug-4.4.3 %{buildroot}%{_prefix}/lib/node_modules/https-proxy-agent-9.1.0/node_modules/debug
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/https-proxy-agent-9.1.0/node_modules
ln -s %{_prefix}/lib/node_modules/agent-base-9.0.0 %{buildroot}%{_prefix}/lib/node_modules/https-proxy-agent-9.1.0/node_modules/agent-base

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/https-proxy-agent-9.1.0/package.json

%files
%{_prefix}/lib/node_modules/https-proxy-agent-9.1.0

%changelog
%autochangelog
