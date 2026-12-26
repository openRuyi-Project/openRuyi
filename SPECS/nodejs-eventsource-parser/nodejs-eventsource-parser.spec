# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-eventsource-parser
Version:        3.1.1
Release:        %autorelease
Summary:        Streaming, source-agnostic EventSource/Server-Sent Events parser
License:        MIT
URL:            ssh://git@github.com/rexxars/eventsource-parser
VCS:            git:ssh://git@github.com/rexxars/eventsource-parser.git
#!RemoteAsset:  sha256:b9cebda9170d167db7bcd42feb14f58d9faa28f71a24846c356639584ac0d0ba
Source0:        https://registry.npmjs.org/eventsource-parser/-/eventsource-parser-3.1.1.tgz
Provides:       npm(eventsource-parser) = 3.1.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Streaming, source-agnostic EventSource/Server-Sent Events parser

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/eventsource-parser/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/eventsource-parser/package.json

%files
%{_prefix}/lib/node_modules/eventsource-parser

%changelog
%autochangelog
