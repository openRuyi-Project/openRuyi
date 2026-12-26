# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-eventsource
Version:        3.0.7
Release:        %autorelease
Summary:        WhatWG/W3C compliant EventSource client for Node.js and browsers
License:        MIT
URL:            https://git@github.com/EventSource/eventsource
VCS:            git:https://git@github.com/EventSource/eventsource.git
#!RemoteAsset:  sha256:8af9eaf6ecd53a8022366080f02ec212a2ea2e73c7eed3aa39a0f23f176e8762
Source0:        https://registry.npmjs.org/eventsource/-/eventsource-3.0.7.tgz
Provides:       npm(eventsource) = 3.0.7
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(eventsource-parser) = 3.1.1
Requires:       npm(eventsource-parser) = 3.1.1

%description
WhatWG/W3C compliant EventSource client for Node.js and browsers

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/eventsource/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/eventsource/package.json

%files
%{_prefix}/lib/node_modules/eventsource

%changelog
%autochangelog
