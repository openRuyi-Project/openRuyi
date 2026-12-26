# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-ws
Version:        8.21.3
Release:        %autorelease
Summary:        Simple to use, blazing fast and thoroughly tested websocket client and server for Node.js
License:        MIT
URL:            https://github.com/websockets/ws
VCS:            git:https://github.com/websockets/ws.git
#!RemoteAsset:  sha256:de90225195acffd995518dc40e8f15deff78b15590eff5fc6a9d27d2959a8ec3
Source0:        https://registry.npmjs.org/ws/-/ws-8.21.3.tgz
Provides:       npm(ws) = 8.21.3
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Simple to use, blazing fast and thoroughly tested websocket client and server for Node.js

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/ws/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/ws/package.json

%files
%{_prefix}/lib/node_modules/ws

%changelog
%autochangelog
