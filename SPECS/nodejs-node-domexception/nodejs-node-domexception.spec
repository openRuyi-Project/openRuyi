# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-node-domexception
Version:        1.0.0
Release:        %autorelease
Summary:        An implementation of the DOMException class from NodeJS
License:        MIT
URL:            https://github.com/jimmywarting/node-domexception
VCS:            git:https://github.com/jimmywarting/node-domexception.git
#!RemoteAsset:  sha256:0ba1f030f0dc937a34301fc3c0a7406fb8edcc140c0f51ec7d998da1f8d5adeb
Source0:        https://registry.npmjs.org/node-domexception/-/node-domexception-1.0.0.tgz
Provides:       npm(node-domexception) = 1.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
An implementation of the DOMException class from NodeJS

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/node-domexception/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/node-domexception/package.json

%files
%{_prefix}/lib/node_modules/node-domexception

%changelog
%autochangelog
