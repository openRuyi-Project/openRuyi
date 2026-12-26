# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-ipaddr.js
Version:        2.5.0
Release:        %autorelease
Summary:        A library for manipulating IPv4 and IPv6 addresses in JavaScript.
License:        MIT
URL:            https://github.com/whitequark/ipaddr.js
VCS:            git:https://github.com/whitequark/ipaddr.js.git
#!RemoteAsset:  sha256:b2efb05f8778456efd9d89addec4ee9a1c52b03f25e21c61687fcdd53fc7f720
Source0:        https://registry.npmjs.org/ipaddr.js/-/ipaddr.js-2.5.0.tgz
Provides:       npm(ipaddr.js) = 2.5.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A library for manipulating IPv4 and IPv6 addresses in JavaScript.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/ipaddr.js/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/ipaddr.js/package.json

%files
%{_prefix}/lib/node_modules/ipaddr.js

%changelog
%autochangelog
