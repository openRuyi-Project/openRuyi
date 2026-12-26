# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-proxy-agent-negotiate
Version:        1.1.0
Release:        %autorelease
Summary:        Negotiate/SPNEGO proxy authentication for proxy-agents
License:        MIT
URL:            https://github.com/TooTallNate/proxy-agents
VCS:            git:https://github.com/TooTallNate/proxy-agents.git
#!RemoteAsset:  sha256:cde2dd8f051fcda47a90a33008c15c7caf99316102f2cf946448a08c286e8137
Source0:        https://registry.npmjs.org/proxy-agent-negotiate/-/proxy-agent-negotiate-1.1.0.tgz
Provides:       npm(proxy-agent-negotiate) = 1.1.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Negotiate/SPNEGO proxy authentication for proxy-agents

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/proxy-agent-negotiate/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/proxy-agent-negotiate/package.json

%files
%{_prefix}/lib/node_modules/proxy-agent-negotiate

%changelog
%autochangelog
