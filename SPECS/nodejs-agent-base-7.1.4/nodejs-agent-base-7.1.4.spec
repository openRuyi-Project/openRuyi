# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-agent-base-7.1.4
Version:        7.1.4
Release:        %autorelease
Summary:        Turn a function into an `http.Agent` instance
License:        MIT
URL:            https://github.com/TooTallNate/proxy-agents
VCS:            git:https://github.com/TooTallNate/proxy-agents.git
#!RemoteAsset:  sha256:181ea3e9246344550085a3e2c3bc0e7aacac7cd333d37c12ffd2c6ceb8ea0df6
Source0:        https://registry.npmjs.org/agent-base/-/agent-base-7.1.4.tgz
Provides:       npm(agent-base) = 7.1.4
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Turn a function into an `http.Agent` instance

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/agent-base-7.1.4/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/agent-base-7.1.4/package.json

%files
%{_prefix}/lib/node_modules/agent-base-7.1.4

%changelog
%autochangelog
