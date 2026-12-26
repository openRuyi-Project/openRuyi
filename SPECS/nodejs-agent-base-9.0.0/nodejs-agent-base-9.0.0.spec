# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-agent-base-9.0.0
Version:        9.0.0
Release:        %autorelease
Summary:        Turn a function into an `http.Agent` instance
License:        MIT
URL:            https://github.com/TooTallNate/proxy-agents
VCS:            git:https://github.com/TooTallNate/proxy-agents.git
#!RemoteAsset:  sha256:db297ac36d650c51114da190ee8101bcc13308a2ad5d906d977fcaafac46e3f4
Source0:        https://registry.npmjs.org/agent-base/-/agent-base-9.0.0.tgz
Provides:       npm(agent-base) = 9.0.0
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
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/agent-base-9.0.0/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/agent-base-9.0.0/package.json

%files
%{_prefix}/lib/node_modules/agent-base-9.0.0

%changelog
%autochangelog
