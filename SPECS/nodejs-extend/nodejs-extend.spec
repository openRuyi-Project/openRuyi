# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-extend
Version:        3.0.2
Release:        %autorelease
Summary:        Port of jQuery.extend for node.js and the browser
License:        MIT
URL:            https://github.com/justmoon/node-extend
VCS:            git:https://github.com/justmoon/node-extend.git
#!RemoteAsset:  sha256:1c3f08020cc2edef9cbf564a869574ee2193721eb9d8b7323ca107d98c3c3a9c
Source0:        https://registry.npmjs.org/extend/-/extend-3.0.2.tgz
Provides:       npm(extend) = 3.0.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Port of jQuery.extend for node.js and the browser

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/extend/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/extend/package.json

%files
%{_prefix}/lib/node_modules/extend

%changelog
%autochangelog
